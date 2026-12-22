#!/usr/bin/env python3
import concurrent.futures
import glob
import json
import os
import re
import subprocess
import time
from pathlib import Path

WORK = Path("/workspace/r011_e012_work")
OUT = WORK / "out_p1"
OUT.mkdir(exist_ok=True)

with open(WORK / "targets_60_200.json") as f:
    tdata = json.load(f)

by_n = {int(k): v for k, v in tdata["by_n"].items()}

# Build top-50 target list: all priority targets + highest vulnerability scores
priority = [
    108, 142, 107, 106, 154, 158, 162, 166, 170, 174, 178, 182, 186, 190, 194, 198,
    146, 150, 138, 134, 124, 86, 100, 105, 109, 139, 141, 151, 153, 175, 183, 185,
    85, 87, 84, 114, 115, 119, 120, 126, 133, 135, 143, 155, 177, 189, 191, 193, 104, 92
]
seen = set()
targets = []
for n in priority:
    if n not in seen and n in by_n:
        seen.add(n)
        targets.append(n)
for row in tdata["ranked"]:
    if len(targets) >= 50:
        break
    n = row["n"]
    if n not in seen:
        seen.add(n)
        targets.append(n)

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

def run_target(n):
    t0 = time.time()
    k_cat = by_n[n]["k_cat"]
    save_min = max(1, k_cat - 4)
    prefix = str(OUT / f"p1_n{n}")

    # Stage 1a: C4-Tabu (10s)
    cmd_c4 = [str(WORK / "sym_tabu"), str(n), "4", str(save_min), str(k_cat), "10", f"{prefix}_c4", str(1000 + n)]
    r_c4 = subprocess.run(cmd_c4, capture_output=True, text=True)
    s_c4 = parse_summary(r_c4.stdout) or {"best_clean_k": 0, "cur_k": 0, "best_T": 999}

    best_clean_k = s_c4["best_clean_k"]
    best_clean_file = None
    best_sym = "rot4"
    for fp in sorted(glob.glob(f"{prefix}_c4_clean_n{n}_k*.rle")):
        km = re.search(r"_k(\d+)\.rle$", fp)
        if km and int(km.group(1)) == best_clean_k:
            best_clean_file = fp

    # If C4 didn't get within 2 of k_cat, also try C2-Tabu (8s)
    s_c2 = None
    if best_clean_k < k_cat - 2:
        cmd_c2 = [str(WORK / "sym_tabu"), str(n), "2", str(save_min), str(k_cat), "8", f"{prefix}_c2", str(2000 + n)]
        r_c2 = subprocess.run(cmd_c2, capture_output=True, text=True)
        s_c2 = parse_summary(r_c2.stdout) or {"best_clean_k": 0, "cur_k": 0, "best_T": 999}
        if s_c2["best_clean_k"] > best_clean_k:
            best_clean_k = s_c2["best_clean_k"]
            best_sym = "rot2"
            for fp in sorted(glob.glob(f"{prefix}_c2_clean_n{n}_k*.rle")):
                km = re.search(r"_k(\d+)\.rle$", fp)
                if km and int(km.group(1)) == best_clean_k:
                    best_clean_file = fp

    # Stage 2: Asym-Tabu from best clean seed (10s)
    s_asym = {"best_clean_k": best_clean_k, "cur_k": 0, "best_T": 999}
    if best_clean_file:
        cmd_a = [str(WORK / "asym_tabu"), best_clean_file, str(n), str(k_cat + 1), "10", f"{prefix}_asym", str(3000 + n)]
        r_a = subprocess.run(cmd_a, capture_output=True, text=True)
        sa = parse_summary(r_a.stdout)
        if sa:
            s_asym = sa
            if sa["best_clean_k"] > best_clean_k:
                best_clean_k = sa["best_clean_k"]
                best_sym = "none"
                for fp in sorted(glob.glob(f"{prefix}_asym_n{n}_k*.rle")):
                    km = re.search(r"_k(\d+)\.rle$", fp)
                    if km and int(km.group(1)) == best_clean_k:
                        best_clean_file = fp

    # Stage 2b: If C4 or C2 produced a near-miss with cur_k > max(k_cat, best_clean_k) and T <= 8, try 5s repair
    near_files = sorted(glob.glob(f"{prefix}_c*_near_n{n}_k*_T*.rle"))
    for nf in near_files[:1]:
        nm = re.search(r"_k(\d+)_T(\d+)\.rle$", nf)
        if nm and int(nm.group(1)) > max(k_cat, best_clean_k) and int(nm.group(2)) <= 8:
            cmd_r = [str(WORK / "asym_tabu"), nf, str(n), str(k_cat + 1), "5", f"{prefix}_rep", str(4000 + n)]
            r_r = subprocess.run(cmd_r, capture_output=True, text=True)
            sr = parse_summary(r_r.stdout)
            if sr and sr["best_clean_k"] > best_clean_k:
                best_clean_k = sr["best_clean_k"]
                best_sym = "none"
                for fp in sorted(glob.glob(f"{prefix}_rep_n{n}_k*.rle")):
                    km = re.search(r"_k(\d+)\.rle$", fp)
                    if km and int(km.group(1)) == best_clean_k:
                        best_clean_file = fp
            if sr and (sr["cur_k"] > s_asym["cur_k"] or (sr["cur_k"] == s_asym["cur_k"] and sr["best_T"] < s_asym["best_T"])):
                s_asym = sr

    dt = time.time() - t0
    delta = best_clean_k - k_cat
    tag = f"*** RECORD +{delta} ***" if delta > 0 else ("TIE" if delta == 0 else f"gap {delta}")
    print(f"[n={n:3d}] k_cat={k_cat:3d} -> best={best_clean_k:3d} ({tag:15s}) | asym cur_k={s_asym['cur_k']} T={s_asym['best_T']} | c4={s_c4['best_clean_k']} | {dt:.1f}s", flush=True)
    return {
        "n": n,
        "k_cat": k_cat,
        "best_clean_k": best_clean_k,
        "delta": delta,
        "best_sym": best_sym,
        "best_clean_file": best_clean_file,
        "c4": s_c4,
        "c2": s_c2,
        "asym": s_asym,
        "elapsed": round(dt, 2),
    }

print(f"Starting Phase 1 sweep over {len(targets)} targets with max_workers=3...", flush=True)
t_all = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(run_target, n) for n in targets]
    for fut in concurrent.futures.as_completed(futs):
        results.append(fut.result())

results.sort(key=lambda r: (-r["delta"], r["n"]))
with open(WORK / "phase1_results.json", "w") as f:
    json.dump(results, f, indent=2)

records = [r for r in results if r["delta"] > 0]
hot = [r for r in results if r["delta"] <= 0 and r["asym"]["cur_k"] > r["k_cat"] and r["asym"]["best_T"] <= 4]
print(f"\n=== PHASE 1 COMPLETE in {time.time()-t_all:.1f}s ===")
print(f"RECORDS BEATEN: {len(records)}")
for r in sorted(records, key=lambda x: x["n"]):
    print(f"  n={r['n']:3d}: k_cat={r['k_cat']} -> k_new={r['best_clean_k']} (+{r['delta']}) sym={r['best_sym']} file={r['best_clean_file']}")
print(f"HOT NEAR-MISSES (T<=4 above k_cat): {len(hot)}")
for r in sorted(hot, key=lambda x: (x["asym"]["best_T"], x["n"])):
    print(f"  n={r['n']:3d}: k_cat={r['k_cat']} | cur_k={r['asym']['cur_k']} T={r['asym']['best_T']} (clean={r['best_clean_k']})")
