#!/usr/bin/env python3
import concurrent.futures
import glob
import json
import os
import re
import subprocess
import time
import urllib.request
from pathlib import Path

WORK = Path("/workspace/r011_e012_work")
BOARDS = WORK / "boards"
OUT = WORK / "out_p2a"
BOARDS.mkdir(exist_ok=True)
OUT.mkdir(exist_ok=True)

with open(WORK / "targets_60_200.json") as f:
    tdata = json.load(f)
by_n = {int(k): v for k, v in tdata["by_n"].items()}

# Find all non-native n in 60..200 (plus n=100, 108, 142)
# Prioritize those with lift > 0 first, then lift < 0
lift_targets = []
for n in range(60, 201):
    info = by_n[n]
    if info["lift"] != 0 or n in (100,):
        lift_targets.append((n, info["k_cat"], info["src"], info["lift"]))

print(f"Total lift/crop + special targets in [60..200]: {len(lift_targets)}")

# Download unique src boards (check local E011 boards first, then fetch from thomasprellberg.github.io/ntil/rle/ or boards/)
srcs = sorted(set(t[2] for t in lift_targets))
e011_boards = Path("/workspace/r011_e011_work/boards")

def fetch_board(src):
    dst = BOARDS / f"{src}.rle"
    if dst.exists() and dst.stat().st_size > 20:
        return True
    if (e011_boards / f"{src}.rle").exists():
        dst.write_bytes((e011_boards / f"{src}.rle").read_bytes())
        return True
    for base in [
        f"https://thomasprellberg.github.io/ntil/rle/{src}.rle",
        f"https://thomasprellberg.github.io/ntil/boards/{src}.rle",
        f"https://raw.githubusercontent.com/ThomasPrellberg/ntil/main/rle/{src}.rle",
        f"https://raw.githubusercontent.com/ThomasPrellberg/ntil/main/boards/{src}.rle",
    ]:
        try:
            req = urllib.request.Request(base, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status == 200:
                    data = resp.read()
                    if b"x =" in data or b"x=" in data:
                        dst.write_bytes(data)
                        return True
        except Exception:
            pass
    return False

ok_srcs = 0
for s in srcs:
    if fetch_board(s):
        ok_srcs += 1
    else:
        print(f"  WARN: could not fetch {s}.rle", flush=True)
print(f"Fetched {ok_srcs}/{len(srcs)} unique source boards.", flush=True)

def parse_summary(stdout):
    m = re.search(r"SUMMARY\s+N=(\d+).*best_clean_k=(\d+)\s+cur_k=(\d+)\s+best_T=(\d+)", stdout)
    if not m:
        return None
    return {
        "N": int(m.group(1)),
        "best_clean_k": int(m.group(2)),
        "cur_k": int(m.group(3)),
        "best_T": int(m.group(4)),
    }

# Filter to targets whose src board exists, skip n=75..79 (too close to 2n, handled by other experiments)
runnable = [t for t in lift_targets if (BOARDS / f"{t[2]}.rle").exists() and t[0] >= 81]
# Sort by largest lift descending (most empty rows/cols -> easiest records!)
runnable.sort(key=lambda t: (-t[3], t[0]))
print(f"Running Phase 2A (Board-Lift + Asym-Tabu, 10s each, 3 cores) on {len(runnable)} targets...", flush=True)

def run_lift(item):
    n, k_cat, src, lift = item
    t0 = time.time()
    src_file = str(BOARDS / f"{src}.rle")
    prefix = str(OUT / f"p2a_n{n}")
    cmd = [str(WORK / "asym_tabu"), src_file, str(n), str(k_cat + 1), "10", prefix, str(5000 + n)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    s = parse_summary(r.stdout) or {"best_clean_k": 0, "cur_k": 0, "best_T": 999}
    best_k = s["best_clean_k"]
    best_file = None
    for fp in sorted(glob.glob(f"{prefix}_n{n}_k*.rle")):
        km = re.search(r"_k(\d+)\.rle$", fp)
        if km and int(km.group(1)) == best_k:
            best_file = fp
    delta = best_k - k_cat
    dt = time.time() - t0
    if delta > 0:
        print(f"[n={n:3d} src={src:3d} lift={lift:+d}] *** RECORD +{delta:2d} *** k_cat={k_cat} -> {best_k} (cur_k={s['cur_k']} T={s['best_T']}) {dt:.1f}s", flush=True)
    elif s["cur_k"] > k_cat and s["best_T"] <= 2:
        print(f"[n={n:3d} src={src:3d} lift={lift:+d}] HOT T={s['best_T']} at k={s['cur_k']} (k_cat={k_cat}) {dt:.1f}s", flush=True)
    return {
        "n": n, "k_cat": k_cat, "src": src, "lift": lift,
        "best_clean_k": best_k, "delta": delta, "best_file": best_file,
        "cur_k": s["cur_k"], "best_T": s["best_T"], "elapsed": round(dt, 2),
    }

t_all = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(run_lift, item) for item in runnable]
    for fut in concurrent.futures.as_completed(futs):
        results.append(fut.result())

results.sort(key=lambda r: (-r["delta"], r["n"]))
with open(WORK / "phase2a_results.json", "w") as f:
    json.dump(results, f, indent=2)

recs = [r for r in results if r["delta"] > 0]
print(f"\n=== PHASE 2A COMPLETE in {time.time()-t_all:.1f}s ===")
print(f"RECORDS BEATEN BY BOARD-LIFT + ASYM-TABU: {len(recs)}")
for r in sorted(recs, key=lambda x: x["n"]):
    print(f"  n={r['n']:3d}: k_cat={r['k_cat']} -> k_new={r['best_clean_k']} (+{r['delta']}) [from {r['src']}.rle, lift={r['lift']:+d}]")
