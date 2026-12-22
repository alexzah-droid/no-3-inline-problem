#!/usr/bin/env python3
import concurrent.futures
import glob
import json
import re
import subprocess
import time
from pathlib import Path

WORK = Path("/workspace/r011_e012_work")
BOARDS = WORK / "boards"
OUT = WORK / "out_p2b"
OUT.mkdir(exist_ok=True)

with open(WORK / "targets_60_200.json") as f:
    by_n = {int(k): v for k, v in json.load(f)["by_n"].items()}

with open(WORK / "phase2a_results.json") as f:
    p2a = json.load(f)

# Collect all T=1 hot targets from Phase 2A that haven't beaten k_cat yet
hot_t1 = [r["n"] for r in p2a if r["delta"] <= 0 and r["cur_k"] > r["k_cat"] and r["best_T"] == 1]
# Add key neighbor-lift & T=1 targets
extra = [176, 182, 183, 141, 138, 139, 146]
targets = []
seen = set()
for n in extra + sorted(hot_t1):
    if n not in seen:
        seen.add(n)
        targets.append(n)

# Special better seeds from Phase 2A records (lifting a beaten n-1 to n!)
special_seeds = {
    176: str(WORK / "out_p2a/p2a_n175_n175_k318.rle"),
    182: str(WORK / "out_p2a/p2a_n181_n181_k326.rle"),
    183: str(WORK / "out_p2a/p2a_n181_n181_k326.rle"),
}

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

def run_one(n):
    t0 = time.time()
    info = by_n[n]
    k_cat = info["k_cat"]
    src = info["src"]
    seed_file = special_seeds.get(n)
    if not seed_file or not Path(seed_file).exists():
        seed_file = str(BOARDS / f"{src}.rle")
    prefix = str(OUT / f"p2b_n{n}")
    # Run 25s with a different RNG seed than Phase 2A
    cmd = [str(WORK / "asym_tabu"), seed_file, str(n), str(k_cat + 1), "25", prefix, str(7777 + n * 13)]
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
        print(f"[n={n:3d}] *** RECORD +{delta:2d} *** k_cat={k_cat} -> {best_k} (cur_k={s['cur_k']} T={s['best_T']}) {dt:.1f}s", flush=True)
    else:
        print(f"[n={n:3d}] near k_cat={k_cat} cur_k={s['cur_k']} T={s['best_T']} {dt:.1f}s", flush=True)
    return {
        "n": n, "k_cat": k_cat, "seed_file": seed_file,
        "best_clean_k": best_k, "delta": delta, "best_file": best_file,
        "cur_k": s["cur_k"], "best_T": s["best_T"], "elapsed": round(dt, 2),
    }

print(f"Starting Phase 2B on {len(targets)} hot targets (25s each, 3 cores)...", flush=True)
t_all = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(run_one, n) for n in targets]
    for fut in concurrent.futures.as_completed(futs):
        results.append(fut.result())

results.sort(key=lambda r: (-r["delta"], r["n"]))
with open(WORK / "phase2b_results.json", "w") as f:
    json.dump(results, f, indent=2)

recs = [r for r in results if r["delta"] > 0]
print(f"\n=== PHASE 2B COMPLETE in {time.time()-t_all:.1f}s ===")
print(f"RECORDS BEATEN IN PHASE 2B: {len(recs)}")
for r in sorted(recs, key=lambda x: x["n"]):
    print(f"  n={r['n']:3d}: k_cat={r['k_cat']} -> k_new={r['best_clean_k']} (+{r['delta']})")
