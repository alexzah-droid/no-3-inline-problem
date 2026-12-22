#!/usr/bin/env python3
import concurrent.futures
import glob
import json
import re
import subprocess
import time
from pathlib import Path

WORK = Path("/workspace/r011_e012_work")
OUT = WORK / "out_p2c"
OUT.mkdir(exist_ok=True)
E011_W = Path("/workspace/r011_e011_work/math-research/03_RESEARCH/R011_no3inline_constructions/experiments/E011_ntil_catalogue_record_hunt/witnesses")

with open(WORK / "targets_60_200.json") as f:
    by_n = {int(k): v for k, v in json.load(f)["by_n"].items()}

jobs = [
    # (label, n, seed_file, time_s, rng_seed)
    ("n108_s1", 108, str(E011_W / "n108_k197_asym.rle"), 90, 10801),
    ("n108_s2", 108, str(E011_W / "n108_k197_asym.rle"), 90, 10802),
    ("n142_s1", 142, str(E011_W / "n142_k253_asym.rle"), 90, 14201),
    ("n142_s2", 142, str(E011_W / "n142_k253_asym.rle"), 90, 14202),
    ("n100_s1", 100, str(WORK / "boards/100.rle"), 90, 10001),
    ("n100_s2", 100, str(WORK / "boards/100.rle"), 90, 10002),
    ("n107_d1", 107, str(WORK / "out_p2a/p2a_n107_n107_k194.rle"), 60, 10701),
    ("n175_d1", 175, str(WORK / "out_p2a/p2a_n175_n175_k318.rle"), 60, 17501),
    ("n176_d1", 176, str(WORK / "out_p2b/p2b_n176_n176_k319.rle"), 60, 17601),
    ("n186_d1", 186, str(WORK / "out_p2a/p2a_n186_n186_k334.rle"), 60, 18601),
    ("n154_d1", 154, str(WORK / "out_p1/p1_n154_asym_n154_k273.rle"), 60, 15401),
    ("n177_d1", 177, str(WORK / "out_p2b/p2b_n176_n176_k319.rle"), 45, 17701),
    ("n181_d1", 181, str(WORK / "out_p2a/p2a_n181_n181_k326.rle"), 45, 18101),
    ("n185_d1", 185, str(WORK / "out_p2a/p2a_n185_n185_k330.rle"), 45, 18501),
    ("n195_d1", 195, str(WORK / "out_p2a/p2a_n195_n195_k350.rle"), 45, 19501),
]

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

def run_job(job):
    label, n, seed_file, time_s, rng_seed = job
    k_cat = by_n[n]["k_cat"]
    prefix = str(OUT / f"p2c_{label}")
    t0 = time.time()
    cmd = [str(WORK / "asym_tabu"), seed_file, str(n), str(k_cat + 1), str(time_s), prefix, str(rng_seed)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    s = parse_summary(r.stdout) or {"best_clean_k": 0, "cur_k": 0, "best_T": 999}
    best_k = s["best_clean_k"]
    best_file = None
    for fp in sorted(glob.glob(f"{prefix}_n{n}_k*.rle")):
        km = re.search(r"_k(\d+)\.rle$", fp)
        if km and int(km.group(1)) == best_k:
            best_file = fp
    dt = time.time() - t0
    delta = best_k - k_cat
    print(f"[{label:8s} n={n:3d}] k_cat={k_cat} -> best={best_k} ({delta:+d}) | cur_k={s['cur_k']} T={s['best_T']} | {dt:.1f}s", flush=True)
    return {
        "label": label, "n": n, "k_cat": k_cat, "best_clean_k": best_k,
        "delta": delta, "best_file": best_file,
        "cur_k": s["cur_k"], "best_T": s["best_T"], "elapsed": round(dt, 2),
    }

print(f"Starting Phase 2C deep pushes ({len(jobs)} jobs, max_workers=3)...", flush=True)
t_all = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(run_job, j) for j in jobs]
    for fut in concurrent.futures.as_completed(futs):
        results.append(fut.result())

with open(WORK / "phase2c_results.json", "w") as f:
    json.dump(results, f, indent=2)

print(f"\n=== PHASE 2C COMPLETE in {time.time()-t_all:.1f}s ===")
for r in sorted(results, key=lambda x: (x["n"], -x["best_clean_k"])):
    print(f"  {r['label']:8s} n={r['n']:3d}: k_cat={r['k_cat']} -> {r['best_clean_k']} ({r['delta']:+d}) | cur_k={r['cur_k']} T={r['best_T']}")
