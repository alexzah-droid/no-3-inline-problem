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

## Build

```bash
g++ -O3 -std=c++17 -o asym_tabu asym_tabu.cpp
g++ -O3 -std=c++17 -o sym_tabu sym_tabu.cpp
```

## Verify All 36 Witnesses

From `records/solver/`:

```bash
# Reduced-direction O(k^2) verifier
python3 verify_rle.py ../*.rle

# Exhaustive O(k^3) triple enumerator + symmetry & RLE round-trip check
# (pass explicit file paths; without arguments it looks for a local witnesses/ directory)
python3 ../verify_rle.py ../*.rle
```

Cross-check with Thomas Prellberg's official `tools/verify.cpp` (`https://github.com/ThomasPrellberg/ntil/blob/5537561d6a5e891808a0e0b4fa58a826c81aff73/tools/verify.cpp`):
all 36 RLE files (35 closed records + `n108_k196_c4.rle`) pass with `T = 0`.

## Target Selection & Historical Phase Logs

The driver scripts below are archived as historical records of the campaign (they reference local workspace paths and wall-clock limits). For reconstructing Phase 2C inputs, the earlier 253-point witness `n142_k253_asym.rle` (alongside the two `n = 108` witnesses) is archived in commit [`052bb33`](https://github.com/alexzah-droid/no-3-inline-problem/tree/052bb33937f3e4773de5161c07588fd9753f7be1/records).

- `targets_60_200.json`: deficit ranking across all 141 grid sizes `n ∈ [60, 200]` relative to the `2026-12-22T19:46:12Z` snapshot (18 grids already attain `2n`).
- `run_phase1.py` (`50` targets, `phase1_results.json`): from-scratch symmetric `C4`/`C2` + conditional asymmetric refinement and repair.
- `run_phase2a.py` (`84` targets, `phase2a_results.json`): catalogue-seeded `asym_tabu` across derived targets (`lift != 0` plus `n = 100`).
- `run_phase2b.py` (`39` targets, `phase2b_results.json`): 32 Phase 2A targets with `Δ ≤ 0`, `cur_k > k_cat`, and `best_T = 1`, plus `138, 139, 141, 146` and transfers `175 -> 176`, `181 -> 182, 183`.
- `run_phase2c.py` (`15` jobs / `12` sizes, `phase2c_results.json`): deep 45–90 s runs on top candidates (including padded 319-point Phase 2B configuration from `n = 176` for `n = 177`).
- `run_phase2d.py` (`9` jobs / `8` sizes, `phase2d_results.json`): final lift-chain follow-ups.
