# Reproduction Package

- **Catalogue snapshot**: `2026-12-22T19:46:12Z` (`2026-12-22 22:46:12 MSK`)
  - Source revision: `ThomasPrellberg/ntil` at `5537561d6a5e891808a0e0b4fa58a826c81aff73`
  - Archived as `catalogue_2026-12-22T194612Z.json.gz`
  - Uncompressed SHA-256: `2784f1fdb98c0ec3adee9c79ea83a54acef03009046489f064502c75a41cb47c`
- **Rebuilding the catalogue export**:
  In a fresh checkout of `ntil` at `5537561`, run `python3 tools/catalogue.py build` from the repository root and use the regenerated `docs/boards` and `docs/catalogue.json`. The checked-in export at `5537561` predates this snapshot (131 primary entries vs 186 primary and 21 archived entries in the rebuilt JSON, which matches `catalogue_2026-12-22T194612Z.json.gz` byte-for-byte).
- **Hardware**: `8x Intel Xeon CPU`
- **Compiler**: `g++ 14.2.0 (-O3 -std=c++17)`
- **Search window**: `2026-12-22 22:50–23:18 MSK (28 min search; 32 min 13 s from snapshot to 23:18:25 MSK)`

## Build and verify

Run the following commands in `records/solver/` with `NTIL` set to the absolute path of the rebuilt `ThomasPrellberg/ntil` checkout at `5537561`. The two solvers are needed only to rerun searches.

```bash
g++ -O3 -std=c++17 -o asym_tabu asym_tabu.cpp
g++ -O3 -std=c++17 -o sym_tabu sym_tabu.cpp
```

Three programs check the 36 final witnesses (35 improved bounds and `n108_k196_c4.rle`). The first two test direction uniqueness at each pivot. The third enumerates triples and also checks rotational symmetry and RLE re-encoding. Use explicit paths to select only the final witnesses.

```bash
# Reduced directions: O(k^2) pairs, O(k^2 log n) expected word operations
# with Euclidean gcd (math.gcd) and expected constant-time dictionary access.
python3 verify_rle.py ../*.rle

# Thomas Prellberg's verifier at 5537561 reads n k x1 y1 ... xk yk.
g++ -O3 -std=c++17 -pthread "$NTIL/tools/verify.cpp" -o verify
python3 -c '
import sys
from pathlib import Path
from verify_rle import parse_rle
for name in sys.argv[1:]:
    n, points = parse_rle(Path(name).read_text())
    print(n, len(points), *(c for point in points for c in point))
' ../*.rle | ./verify

# Cubic enumeration, symmetry and RLE round trip.
python3 ../verify_rle.py ../*.rle
```

All three checks give `T = 0`. [`verify.cpp`](https://github.com/ThomasPrellberg/ntil/blob/5537561d6a5e891808a0e0b4fa58a826c81aff73/tools/verify.cpp) hashes slopes modulo a prime and resolves collisions by exact cross-products. Expect 36 lines of `OK n k` and exit status 0. Exhaustive enumeration checks 154,399,605 triples. Re-encoding preserves 36/36 point sets and 33/36 byte sequences. Only the formatting at `n = 166, 174, 194` changes.

## Phase 2C inputs

Two intermediate configurations are archived separately in [`inputs/`](inputs/). Both have `T = 0` and are excluded from the count of 36 final witnesses and their manifest.

| Source phase | n | k | File | SHA-256 |
|---|---:|---:|---|---|
| 2A | 107 | 194 | [`inputs/p2a_n107_n107_k194.rle`](inputs/p2a_n107_n107_k194.rle) | `a009b52ca11daf3b8388de54076cbf879a70ecc12f6e276f93154562a6dce00b` |
| 1 | 154 | 273 | [`inputs/p1_n154_asym_n154_k273.rle`](inputs/p1_n154_asym_n154_k273.rle) | `5b7cd4eee44b7410b5e820e8ab1efd956939355d1422ab53a311dd245cbe1927` |

```bash
python3 verify_rle.py inputs/*.rle
sha256sum inputs/*.rle
```

To reconstruct the 15 jobs in `run_phase2c.py`, map `out_p2a/` and `out_p1/` for the two files above to `inputs/`. The other six prior-phase outputs, at `n = 175, 176, 181, 185, 186, 195`, are byte-identical to the corresponding final files in `../`. The job for 177 also starts from the 319-point configuration for 176. Use the rebuilt `docs/boards/100.rle` for 100 and `../n108_k197_asym.rle` for 108. The earlier `n142_k253_asym.rle` is preserved alongside both 108 witnesses in [`052bb33`](https://github.com/alexzah-droid/no-3-inline-problem/tree/052bb33937f3e4773de5161c07588fd9753f7be1/records). Retrieve it from this repository's history with `git show 052bb33:records/n142_k253_asym.rle`.

The archived drivers use historical local paths. Adjust these paths in a working copy and use the rebuilt catalogue boards. Verification is deterministic. A search trajectory depends on the input configuration and its point order, the random seed, the implementation of randomised operations and the number of steps completed within the wall-clock budget. The asymmetric solver reads points in RLE scan order. The lexicographic sort in the verification snippet is for checking only. Both solvers process the initial feasible state before the first time check and test the time limit every 256 steps.

## Target selection and historical phase logs

- `targets_60_200.json` contains catalogue bounds and search priorities for all 141 sizes from 60 through 200. Eighteen already attain `2n`. The `ranked` array is sorted by decreasing `score`, equal to `deficit` plus a bonus of 0, 1.5 or 2 when `abs(lift)` is 0, 1 or at least 2, respectively.
- `run_phase1.py` (`50` targets, `phase1_results.json`): from-scratch symmetric `C4`/`C2` + conditional asymmetric refinement and repair.
- `run_phase2a.py` (`84` targets, `phase2a_results.json`): catalogue-seeded `asym_tabu`. Of the 87 candidates with `lift != 0` or `n == 100`, the driver keeps those with `n >= 81` and an available source file. This removes 75, 77 and 79, leaving 84 targets through 200 from 27 distinct boards. Jobs are ordered by decreasing signed `lift` and then increasing `n`.
- `run_phase2b.py` (`39` targets, `phase2b_results.json`): 32 Phase 2A targets with `Δ ≤ 0`, `cur_k > k_cat`, and `best_T = 1`, plus `138, 139, 141, 146` and transfers `175 -> 176`, `181 -> 182, 183`.
- `run_phase2c.py` (`15` jobs / `12` sizes, `phase2c_results.json`): deep 45–90 s runs on top candidates (including padded 319-point Phase 2B configuration from `n = 176` for `n = 177`).
- `run_phase2d.py` (`9` jobs / `8` sizes, `phase2d_results.json`): final lift-chain follow-ups.

Across Phases 2A–2D, 98 job summaries (46, 36, 11 and 5, respectively) have `best_T == 1` and `cur_k` equal to `k_cat(n) + 1` or `L(n) + 1`, counting repeated jobs separately. Here `L` uses the 35 improved bounds and the original snapshot elsewhere. Of these summaries, 84 span 54 sizes at `L(n) + 1`. The other 14 concern cardinalities already reached or exceeded by the final configurations. The summaries do not preserve coordinates for these states.
