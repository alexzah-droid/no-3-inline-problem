# Reproduction Package

- **Catalogue snapshot**: `2026-12-22T19:46:12Z` (`2026-12-22 22:46:12 MSK`)
  - Archived as `catalogue_2026-12-22T194612Z.json.gz`
  - Uncompressed SHA-256: `2784f1fdb98c0ec3adee9c79ea83a54acef03009046489f064502c75a41cb47c`
- **Hardware**: `8x Intel Xeon CPU`
- **Compiler**: `g++ 14.2.0 (-O3 -std=c++17)`
- **Search window**: `2026-12-22 22:50–23:18 MSK (28 min search; 32 min end-to-end from snapshot)`

## Build

```bash
g++ -O3 -std=c++17 -o asym_tabu asym_tabu.cpp
g++ -O3 -std=c++17 -o sym_tabu sym_tabu.cpp
```

## Verify All 36 Witnesses

```bash
python3 verify_rle.py ../*.rle
```

Cross-check with Thomas Prellberg's official `tools/verify.cpp` (`https://github.com/ThomasPrellberg/ntil/blob/main/tools/verify.cpp`):
all 36 RLE files (35 closed records + `n108_k196_c4.rle`) pass with `T = 0`.

## Target Selection & Phase Logs

- `targets_60_200.json`: deficit ranking across all 141 grid sizes `n ∈ [60, 200]` relative to the `2026-12-22T19:46:12Z` snapshot (18 grids already attain `2n`).
- `run_phase1.py` (`50` targets, `phase1_results.json`): from-scratch symmetric `C4`/`C2` + asymmetric refinement.
- `run_phase2a.py` (`84` targets, `phase2a_results.json`): catalogue-seeded `asym_tabu` across derived targets (`lift != 0` plus `n = 100`).
- `run_phase2b.py` (`39` targets, `phase2b_results.json`): chained seeding from Phase 2A improvements + high-deficit targets.
- `run_phase2c.py` (`15` targets, `phase2c_results.json`): deep 45–90 s runs on top candidates.
- `run_phase2d.py` (`9` targets, `phase2d_results.json`): final lift-chain follow-ups.
