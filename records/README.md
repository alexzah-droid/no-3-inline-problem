# Verified No-Three-In-Line Configurations (RLE)

**Author:** Aleksandr Zakharov

**35 feasible configurations** (`T = 0`, no three collinear points) improving the lower bounds in the [`ntil` catalogue](https://thomasprellberg.github.io/ntil/) maintained by Thomas Prellberg (snapshot `2026-12-22T19:46:12Z`, source revision `5537561d6a5e891808a0e0b4fa58a826c81aff73`, SHA-256 `2784f1fdb98c0ec3adee9c79ea83a54acef03009046489f064502c75a41cb47c`) at 35 sizes from 106 through 198, with gains summing to **63 points**. The search targeted sizes in 81–200. The snapshot and the closure check cover all 141 sizes in 60–200.

For intermediate sizes, the catalogue pads smaller configurations with empty rows and columns or counts points in the best of four corner crops of larger configurations. The general inequalities (1) in the paper are `D(n+1) ≥ D(n)` and `D(n−1) ≥ D(n) − 4`. At `n = 178, 179, 186, 187` the corner counts exceed the bounds inferred from (1) alone by two points. The catalogue skips non-corner windows. The asymmetric solver checks all windows of the specified source.

### Mutually Exclusive Classification of the 35 Improved Bounds
Applying the following criteria in order separates numerical implications from search results:
- **Implied by lifting another updated row** (`D(n+1) ≥ D(n)`): **7 sizes** (`+11` pts) — `n ∈ {134, 151, 162, 170, 177, 182, 183}`. (For `134, 151, 162, 170` the archived files are distinct point sets obtained by search; for `177, 182, 183` they are exact shifted lifts.)
- **Implied by cropping another updated row** (`D(n-1) ≥ D(n) - 4`): **4 sizes** (`+7` pts) — `n ∈ {166, 174, 185, 194}`. (For `166, 174, 194` the files are exact `(0,0)` windows; `n = 185` was found independently in Phase 2A.)
- **Direct catalogue crop**: **1 size** (`+2` pts) — `n = 178` (`318 → 320`, `C4`, centred crop of `180.rle` by kiro_conic (rStation), no tabu moves).
- **Crop plus greedy insertions**: **1 size** (`+2` pts) — `n = 195` (`348 → 350`, upper-left `195×195` window of `196.rle` by kiro_conic (rStation) plus the two compatible points `(17,177)` and `(177,178)`, no tabu moves).
- **Earlier witness retained in Phase 2C**: **1 size** (`+3` pts) — `n = 108` (`194 → 197`, predates the five-phase campaign).
- **Remaining search bounds**: **21 sizes** (`+38` pts) — `n ∈ {106, 107, 109, 133, 139, 142, 143, 150, 154, 158, 161, 167, 169, 173, 175, 176, 181, 186, 190, 197, 198}`.

### Attribution of Source Boards in the `ntil` Snapshot
- `100.rle`, `200.rle`: Xuanyi Liu, Shixu Liu et al. (with Dewei Li, Chongqing).
- `112.rle`: Xuanyi Liu, Shixu Liu, Xiaochen Liao, Jingsong Zhou, Dewei Li.
- `131.rle`: JackYBT.
- `136.rle`, `140.rle`, `144.rle`, `148.rle`, `152.rle`, `156.rle`, `160.rle`, `164.rle`, `168.rle`, `172.rle`, `176.rle`, `180.rle`, `184.rle`, `188.rle`, `192.rle`, `196.rle`: kiro_conic (rStation).
- Other Phase 2A sources include `80` by Harrison Green, `89`, `91`, `96`, `121` and `122` by JackYBT, and `117` by Xuanyi Liu, Shixu Liu, Xiaochen Liao, Jingsong Zhou and Dewei Li.

## Complete Table of 35 Verified Configurations

| Grid `n × n` | `k_cat` | `k_new` | Gain | Sym | Source of `k_cat` | Actual input | How file was obtained | Also follows from (1) | File | SHA-256 (12) |
|---:|---:|---:|---:|---|---|---|---|---|---|---|
| `106 × 106` | 192 | **193** | `+1` | none | 100.rle | 100.rle -> 192 | Tabu search (Phase 2B) | — | [`n106_k193_asym.rle`](n106_k193_asym.rle) | `d025d083341a` |
| `107 × 107` | 192 | **195** | `+3` | none | 100.rle | Phase 2A -> 194 | Tabu search (Phase 2C) | — | [`n107_k195_asym.rle`](n107_k195_asym.rle) | `d3c56a48ce5c` |
| `108 × 108` | 194 | **197** | `+3` | none | 112.rle | Earlier witness -> 197 | Earlier witness, retained in Phase 2C | — | [`n108_k197_asym.rle`](n108_k197_asym.rle) | `67a1748065ad` |
| `109 × 109` | 198 | **199** | `+1` | none | 112.rle | 112.rle -> 198 | Tabu search (Phase 2A) | — | [`n109_k199_asym.rle`](n109_k199_asym.rle) | `f36b91049038` |
| `133 × 133` | 242 | **243** | `+1` | none | 131.rle | 131.rle -> 242 | Tabu search (Phase 2A) | — | [`n133_k243_asym.rle`](n133_k243_asym.rle) | `0cbf609362dd` |
| `134 × 134` | 242 | **243** | `+1` | none | 131.rle | 131.rle -> 242 | Tabu search (Phase 2A) | lift of 133 (distinct point set) | [`n134_k243_asym.rle`](n134_k243_asym.rle) | `b562e81fa909` |
| `139 × 139` | 248 | **249** | `+1` | none | 136.rle | 136.rle -> 248 | Tabu search (Phase 2B) | — | [`n139_k249_asym.rle`](n139_k249_asym.rle) | `444bf978e57b` |
| `142 × 142` | 252 | **256** | `+4` | none | 140.rle | Earlier witness -> 253 | Tabu search (Phase 2C, 253 -> 256) | — | [`n142_k256_asym.rle`](n142_k256_asym.rle) | `c95a5792ab3b` |
| `143 × 143` | 256 | **257** | `+1` | none | 144.rle | From 142 -> 256 | Tabu search (Phase 2D) | — | [`n143_k257_asym.rle`](n143_k257_asym.rle) | `72e50f4f1326` |
| `150 × 150` | 268 | **269** | `+1` | none | 148.rle | 148.rle -> 268 | Tabu search (Phase 2A) | — | [`n150_k269_asym.rle`](n150_k269_asym.rle) | `003b51f04a54` |
| `151 × 151` | 268 | **269** | `+1` | none | 148.rle | Phase 1 from scratch | Phase 1 (symmetric start + asymmetric refinement) | lift of 150 (distinct point set) | [`n151_k269_asym.rle`](n151_k269_asym.rle) | `195188419b37` |
| `154 × 154` | 272 | **274** | `+2` | none | 152.rle | Phase 1 -> 273 | Tabu search (Phase 2C) | — | [`n154_k274_asym.rle`](n154_k274_asym.rle) | `5fae98e5004b` |
| `158 × 158` | 280 | **281** | `+1` | none | 156.rle | 156.rle -> 280 | Tabu search (Phase 2B) | — | [`n158_k281_asym.rle`](n158_k281_asym.rle) | `eca662837a31` |
| `161 × 161` | 288 | **289** | `+1` | none | 160.rle | 160.rle -> 288 | Tabu search (Phase 2A) | — | [`n161_k289_asym.rle`](n161_k289_asym.rle) | `9b9504861488` |
| `162 × 162` | 288 | **289** | `+1` | none | 160.rle | 160.rle -> 288 | Tabu search (Phase 2A) | lift of 161 (distinct point set) | [`n162_k289_asym.rle`](n162_k289_asym.rle) | `b082a6cd00e2` |
| `166 × 166` | 296 | **297** | `+1` | none | 164.rle | Window of 167 -> 297 | Boundary-crop closure from 167 | crop of 167 (exact window (0,0)) | [`n166_k297_asym.rle`](n166_k297_asym.rle) | `6320d6a6d121` |
| `167 × 167` | 300 | **301** | `+1` | none | 168.rle | 168.rle -> 300 | Tabu search (Phase 2A) | — | [`n167_k301_asym.rle`](n167_k301_asym.rle) | `4ae9d67c3cd9` |
| `169 × 169` | 304 | **305** | `+1` | none | 168.rle | 168.rle -> 304 | Tabu search (Phase 2B) | — | [`n169_k305_asym.rle`](n169_k305_asym.rle) | `688bbb50ba80` |
| `170 × 170` | 304 | **305** | `+1` | none | 168.rle | 168.rle -> 304 | Tabu search (Phase 2B) | lift of 169 (distinct point set) | [`n170_k305_asym.rle`](n170_k305_asym.rle) | `291eff77b70d` |
| `173 × 173` | 312 | **313** | `+1` | none | 172.rle | 172.rle -> 312 | Tabu search (Phase 2B) | — | [`n173_k313_asym.rle`](n173_k313_asym.rle) | `4d26612e1d77` |
| `174 × 174` | 312 | **314** | `+2` | none | 172.rle | Window of 175 -> 314 | Boundary-crop closure from 175 | crop of 175 (exact window (0,0)) | [`n174_k314_asym.rle`](n174_k314_asym.rle) | `5b261167107f` |
| `175 × 175` | 312 | **318** | `+6` | none | 172.rle | 172.rle -> 312 | Tabu search (Phase 2A) | — | [`n175_k318_asym.rle`](n175_k318_asym.rle) | `9793e27d8f71` |
| `176 × 176` | 316 | **319** | `+3` | none | 176.rle | From 175 -> 318 | Tabu search (Phase 2B) | — | [`n176_k319_asym.rle`](n176_k319_asym.rle) | `8a2a131aa48c` |
| `177 × 177` | 316 | **319** | `+3` | none | 176.rle | From 176 -> 319 | Lift from 176 (Phase 2C, no gain) | lift of 176 (exact shift (0,0)) | [`n177_k319_asym.rle`](n177_k319_asym.rle) | `3a282064e3f8` |
| `178 × 178` | 318 | **320** | `+2` | rot4 | 180.rle | 180.rle -> 320 (centred crop) | Direct centred crop of 180.rle (no tabu moves) | — | [`n178_k320_c4.rle`](n178_k320_c4.rle) | `fbfec777a7c4` |
| `181 × 181` | 324 | **326** | `+2` | none | 180.rle | 180.rle -> 324 | Tabu search (Phase 2A) | — | [`n181_k326_asym.rle`](n181_k326_asym.rle) | `8f5694694743` |
| `182 × 182` | 324 | **326** | `+2` | none | 180.rle | From 181 -> 326 | Lift from 181 (Phase 2B, no gain) | lift of 181 (exact shift (0,0)) | [`n182_k326_asym.rle`](n182_k326_asym.rle) | `bf56dfea60c4` |
| `183 × 183` | 324 | **326** | `+2` | none | 180.rle | From 181 -> 326 | Lift from 181 (Phase 2B, no gain) | lift of 181 (exact shift (1,1)) | [`n183_k326_asym.rle`](n183_k326_asym.rle) | `738a8ce46779` |
| `185 × 185` | 328 | **330** | `+2` | none | 184.rle | 184.rle -> 328 | Tabu search (Phase 2A, independent of 186) | crop of 186 (distinct point set) | [`n185_k330_asym.rle`](n185_k330_asym.rle) | `0cc0eaad7c33` |
| `186 × 186` | 330 | **334** | `+4` | rot2 | 188.rle | 188.rle -> 332 (centred crop) | Centred crop (+2) + Tabu search (+2, Phase 2A) | — | [`n186_k334_c2.rle`](n186_k334_c2.rle) | `9ce3e2c4f45f` |
| `190 × 190` | 336 | **337** | `+1` | none | 188.rle | 188.rle -> 336 | Tabu search (Phase 2A) | — | [`n190_k337_asym.rle`](n190_k337_asym.rle) | `814079ac5f87` |
| `194 × 194` | 344 | **346** | `+2` | none | 192.rle | Window of 195 -> 346 | Boundary-crop closure from 195 | crop of 195 (exact window (0,0)) | [`n194_k346_asym.rle`](n194_k346_asym.rle) | `f96a310be540` |
| `195 × 195` | 348 | **350** | `+2` | none | 196.rle | 196.rle -> 348 -> 350 (greedy) | Crop + two compatible greedy insertions (no tabu moves) | — | [`n195_k350_asym.rle`](n195_k350_asym.rle) | `4b7a3a9295f4` |
| `197 × 197` | 352 | **353** | `+1` | none | 196.rle | 196.rle -> 352 | Tabu search (Phase 2A) | — | [`n197_k353_asym.rle`](n197_k353_asym.rle) | `b575ce9086c9` |
| `198 × 198` | 354 | **355** | `+1` | none | 200.rle | 200.rle -> 354 | Tabu search (Phase 2A) | — | [`n198_k355_asym.rle`](n198_k355_asym.rle) | `b8f18f8b2181` |

### Additional Symmetric Configuration

- `108 × 108`, `k = 196` (`T = 0`, `rot4` / `C4`): [`n108_k196_c4.rle`](n108_k196_c4.rle) (SHA-256: `ec9a96e7433967de7382dc8773a0b3f3b9809d3ce7ded3387effcc1b563b882c`). Predates the five-phase campaign; one point below the unrestricted 197-point configuration.

## Verification and reproducibility

Three programs implement two algorithms for checking all **36 final witnesses**. All three found `T = 0`.

1. [`solver/verify_rle.py`](solver/verify_rle.py) checks grid bounds, distinctness and uniqueness of reduced directions. It examines `O(k²)` pairs in `O(k² log n)` expected word operations with `math.gcd` and expected constant-time dictionary access.
2. [`tools/verify.cpp`](https://github.com/ThomasPrellberg/ntil/blob/5537561d6a5e891808a0e0b4fa58a826c81aff73/tools/verify.cpp) implements the direction test using modular hashing and exact signed 64-bit cross-products.
3. [`verify_rle.py`](verify_rle.py) enumerates all 154,399,605 triples and checks rotational symmetries and RLE re-encoding. All 36 point sets and 33 byte sequences are preserved. Only RLE formatting differs for `n = 166, 174, 194`.

[`verified_records.json`](verified_records.json) contains the metadata and full SHA-256 hashes for the 36 witnesses. Two **intermediate Phase 2C inputs** are stored separately and excluded from this count and manifest. They are the [194-point Phase 2A configuration for 107](solver/inputs/p2a_n107_n107_k194.rle) and the [273-point Phase 1 configuration for 154](solver/inputs/p1_n154_asym_n154_k273.rle). Both pass the reduced-direction check. The earlier 253-point configuration for 142 is in [`052bb33`](https://github.com/alexzah-droid/no-3-inline-problem/blob/052bb33937f3e4773de5161c07588fd9753f7be1/records/n142_k253_asym.rle).

See [`solver/REPRODUCE.md`](solver/REPRODUCE.md) for all three verification commands, input hashes, catalogue reconstruction, solver builds and phase summaries. `targets_60_200.json` ranks sizes by decreasing `score`. Phase 2A used the 84 sizes in 81–200 with `lift != 0` or `n == 100`, from 27 source boards. Exact search trajectories depend on input configurations and point order, random seeds, the implementation of randomised operations and the number of steps completed within the time limit.
