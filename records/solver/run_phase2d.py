#!/usr/bin/env python3
import concurrent.futures
import glob
import json
import re
import subprocess
import time
from pathlib import Path

WORK = Path("/workspace/r011_e012_work")
OUT = WORK / "out_p2d"
OUT.mkdir(exist_ok=True)

with open(WORK / "targets_60_200.json") as f:
    by_n = {int(k): v for k, v in json.load(f)["by_n"].items()}

jobs = [
    ("n108_from109", 108, str(WORK / "out_p2a/p2a_n109_n109_k199.rle"), 40, 20801),
    ("n108_from107", 108, str(WORK / "out_p2c/p2c_n107_d1_n107_k195.rle"), 40, 20802),
    ("n143_from142", 143, str(WORK / "out_p2c/p2c_n142_s2_n142_k256.rle"), 40, 24301),
    ("n187_from186", 187, str(WORK / "out_p2a/p2a_n186_n186_k334.rle"), 30, 28701),
    ("n196_from195", 196, str(WORK / "out_p2a/p2a_n195_n195_k350.rle"), 30, 29601),
    ("n184_from181", 184, str(WORK / "out_p2a/p2a_n181_n181_k326.rle"), 30, 28401),
    ("n155_from154", 155, str(WORK / "out_p2c/p2c_n154_d1_n154_k274.rle"), 30, 25501),
    ("n152_from151", 152, str(WORK / "out_p1/p1_n151_asym_n151_k269.rle"), 30, 25201),
    ("n140_from139", 140, str(WORK / "out_p2b/p2b_n139_n139_k249.rle"), 30, 24001),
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
    prefix = str(OUT / f"p2d_{label}")
    t0 = time.time()
    cmd = [str(WORK / "asym_tabu"), seed_file, str(n), str(k_cat + 1), str(time_s), prefix, str(rng_seed)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    s = parse_summary(r.stdout) or {"best_clean_k": 0, "cur_k": 0, "best_T": 999}
    best_k = s["best_clean_k"]
    dt = time.time() - t0
    delta = best_k - k_cat
    tag = f"*** RECORD +{delta} ***" if delta > 0 else f"({delta:+d})"
    print(f"[{label:12s} n={n:3d}] k_cat={k_cat} -> best={best_k} {tag:15s} | cur_k={s['cur_k']} T={s['best_T']} | {dt:.1f}s", flush=True)
    return {"label": label, "n": n, "k_cat": k_cat, "best_clean_k": best_k, "delta": delta, "cur_k": s["cur_k"], "best_T": s["best_T"]}

t_all = time.time()
results = []
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as ex:
    futs = [ex.submit(run_job, j) for j in jobs]
    for fut in concurrent.futures.as_completed(futs):
        results.append(fut.result())

with open(WORK / "phase2d_results.json", "w") as f:
    json.dump(results, f, indent=2)
print(f"=== PHASE 2D COMPLETE in {time.time()-t_all:.1f}s ===")
