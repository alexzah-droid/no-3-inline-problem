# Verified No-Three-In-Line Records (RLE)

**35 pure crystals** (`T = 0`, zero collinear triples) improving the [Thomas Prellberg `ntil` catalogue](https://thomasprellberg.github.io/ntil/) (snapshot `2026-12-22T19:46:12Z`, SHA-256 `2784f1fdb98c0ec3adee9c79ea83a54acef03009046489f064502c75a41cb47c`) across `n ∈ [60, 200]`, for a cumulative gain of **+63 points**.

The table is **closed under exact single-step lifts (`D(n+1) ≥ D(n)`) and border crops (`D(n-1) ≥ D(n) - 4`)** over `n ∈ [60, 200]`:
- **24 non-trivial Tabu search records** (`+45` pts), including `n = 176` (`+3`, beating a native catalogue record) and `n = 186` (`+4`, `C2`, seeded from a centered crop `k = 332` of Prellberg's `188.rle` and improved `+2` by `asym_tabu`). Note: `n = 185` (`k = 330`, `+2`) was found independently by Phase 2A from `184.rle` and is also implied by a 1-step crop of `n = 186` (`k = 334`).
- **1 pure catalogue crop** (`+2` pts): `n = 178` (`318 → 320`, `C4`), direct centered 2-step crop `(dx=1, dy=1)` of Prellberg's `180.rle` (`k = 324`).
- **7 trivial lifts** `D(n+1) ≥ D(n)` (`+11` pts): `n = 134, 151, 162, 170, 177, 182, 183`.
- **3 trivial border crops** `D(n-1) ≥ D(n) - 4` (`+5` pts): `n = 166` (from `167`), `n = 174` (from `175`), `n = 194` (from `195`).

## Complete Closed Table of 35 Verified Records

| Grid `n × n` | `ntil` snapshot `k_cat` | New `k` | Gain | Symmetry | Provenance | File | SHA-256 |
|---:|---:|---:|---:|---|---|---|---|
| `106 × 106` | 192 | **193** | `+1` | none | Tabu search | [`n106_k193_asym.rle`](n106_k193_asym.rle) | `d025d083341a300bc2dd097354d8c310384d10de2a5a161e1a53ec4ffdcdd8af` |
| `107 × 107` | 192 | **195** | `+3` | none | Tabu search | [`n107_k195_asym.rle`](n107_k195_asym.rle) | `d3c56a48ce5cd0c9a4b742999f94cde2026fda3123896d9de7b971ade16618a3` |
| `108 × 108` | 194 | **197** | `+3` | none | Tabu search | [`n108_k197_asym.rle`](n108_k197_asym.rle) | `67a1748065adfee015ed03131e09c1e5400cee28fba1a1b3794c4c77360d827e` |
| `109 × 109` | 198 | **199** | `+1` | none | Tabu search | [`n109_k199_asym.rle`](n109_k199_asym.rle) | `f36b91049038168cb02c290feed76f9b451fd46b4a8d1b372f7da45c4d281d19` |
| `133 × 133` | 242 | **243** | `+1` | none | Tabu search | [`n133_k243_asym.rle`](n133_k243_asym.rle) | `0cbf609362dd3082665adfe9dc50b380a38016cdc903cca51bc5db6ce0ff4768` |
| `134 × 134` | 242 | **243** | `+1` | none | Trivial lift `D(n+1) >= D(n)` | [`n134_k243_asym.rle`](n134_k243_asym.rle) | `b562e81fa909b215a49960abcd9bef3079497684d8ef02d70fe06acca631d08c` |
| `139 × 139` | 248 | **249** | `+1` | none | Tabu search | [`n139_k249_asym.rle`](n139_k249_asym.rle) | `444bf978e57b8ff2bb97090a6113d7b592af4708390efb840c4f50133bee1ee1` |
| `142 × 142` | 252 | **256** | `+4` | none | Tabu search | [`n142_k256_asym.rle`](n142_k256_asym.rle) | `c95a5792ab3beb6268c98bdbde493725f868f1b368ebf620c2c38ca47a15d239` |
| `143 × 143` | 256 | **257** | `+1` | none | Tabu search | [`n143_k257_asym.rle`](n143_k257_asym.rle) | `72e50f4f13264dbb9585164558503b7e4530b89fae02933df61f4115e1909c88` |
| `150 × 150` | 268 | **269** | `+1` | none | Tabu search | [`n150_k269_asym.rle`](n150_k269_asym.rle) | `003b51f04a5410d9914f6f06c3c9d4bb78f03b887dcb89c082d603b29b5c0acd` |
| `151 × 151` | 268 | **269** | `+1` | none | Trivial lift `D(n+1) >= D(n)` | [`n151_k269_asym.rle`](n151_k269_asym.rle) | `195188419b37c38fedaa8d0ae63181997f5c04eb80eb7792b2236a9797939f33` |
| `154 × 154` | 272 | **274** | `+2` | none | Tabu search | [`n154_k274_asym.rle`](n154_k274_asym.rle) | `5fae98e5004bd9b4b21a381e13a4099b00f3781bdff687064dd4acd1fd9ea008` |
| `158 × 158` | 280 | **281** | `+1` | none | Tabu search | [`n158_k281_asym.rle`](n158_k281_asym.rle) | `eca662837a316ea80a33e0d2d77db61366909d5db5cc75670f7dcf15fabbee3e` |
| `161 × 161` | 288 | **289** | `+1` | none | Tabu search | [`n161_k289_asym.rle`](n161_k289_asym.rle) | `9b950486148804800d7a1484a610e594788917cb932c9f0b0aa84a8dc0d49ab4` |
| `162 × 162` | 288 | **289** | `+1` | none | Trivial lift `D(n+1) >= D(n)` | [`n162_k289_asym.rle`](n162_k289_asym.rle) | `b082a6cd00e2d50bde791fd2253f509283e7271e9a0271f7848bc8af2ca04f73` |
| `166 × 166` | 296 | **297** | `+1` | none | Border crop `D(n-1) >= D(n) - 4` | [`n166_k297_asym.rle`](n166_k297_asym.rle) | `6320d6a6d1218daeaf5ceebc8b9ee4f3286dcb797f188c936c5701f5f39301f8` |
| `167 × 167` | 300 | **301** | `+1` | none | Tabu search | [`n167_k301_asym.rle`](n167_k301_asym.rle) | `4ae9d67c3cd904e3f23c3bce3452ffd90eb4a601a032492c40f679b28ca2b818` |
| `169 × 169` | 304 | **305** | `+1` | none | Tabu search | [`n169_k305_asym.rle`](n169_k305_asym.rle) | `688bbb50ba8035341e075b4526c414940434609c3331f2d22e72cbd979c18414` |
| `170 × 170` | 304 | **305** | `+1` | none | Trivial lift `D(n+1) >= D(n)` | [`n170_k305_asym.rle`](n170_k305_asym.rle) | `291eff77b70d3b31324681e172290b204b8d2885a20ce30921cede2b152fb439` |
| `173 × 173` | 312 | **313** | `+1` | none | Tabu search | [`n173_k313_asym.rle`](n173_k313_asym.rle) | `4d26612e1d77565c879fc2632ee35d9dd326cfb4e10065e6d971b60de343421e` |
| `174 × 174` | 312 | **314** | `+2` | none | Border crop `D(n-1) >= D(n) - 4` | [`n174_k314_asym.rle`](n174_k314_asym.rle) | `5b261167107fc0e6f5b2284dc55ca9d4b23fa4d8d575c1a063c348377f3fce92` |
| `175 × 175` | 312 | **318** | `+6` | none | Tabu search | [`n175_k318_asym.rle`](n175_k318_asym.rle) | `9793e27d8f71ad582ae19d46a43e9495ebdd4dd8d208b069a851217b710bbb85` |
| `176 × 176` | 316 | **319** | `+3` | none | Tabu search | [`n176_k319_asym.rle`](n176_k319_asym.rle) | `8a2a131aa48c4dbf12d79fa00d49f72dafd9c6c83fc48f90bf3136bee9413866` |
| `177 × 177` | 316 | **319** | `+3` | none | Trivial lift `D(n+1) >= D(n)` | [`n177_k319_asym.rle`](n177_k319_asym.rle) | `3a282064e3f81a726c5a349186ddc8d7708e29fc2c6afe2f82be558b93c4be1d` |
| `178 × 178` | 318 | **320** | `+2` | `rot4` (`C4`) | Direct catalogue crop | [`n178_k320_c4.rle`](n178_k320_c4.rle) | `fbfec777a7c4ff9b5c11ac72ceec12a4d85ecb4d67d47d4f830fbd73da1b7988` |
| `181 × 181` | 324 | **326** | `+2` | none | Tabu search | [`n181_k326_asym.rle`](n181_k326_asym.rle) | `8f56946947437e72d761b961792bc6fd910cb48cf147e33d8038add93e4c6cf9` |
| `182 × 182` | 324 | **326** | `+2` | none | Trivial lift `D(n+1) >= D(n)` | [`n182_k326_asym.rle`](n182_k326_asym.rle) | `bf56dfea60c4726be7e62d6b68eb0c50e99aa938ac9b82717d103e0a4a237228` |
| `183 × 183` | 324 | **326** | `+2` | none | Trivial lift `D(n+1) >= D(n)` | [`n183_k326_asym.rle`](n183_k326_asym.rle) | `738a8ce46779d3b29c6589d622e6a84566088671894ad4af31e3446555cb52ac` |
| `185 × 185` | 328 | **330** | `+2` | none | Tabu search | [`n185_k330_asym.rle`](n185_k330_asym.rle) | `0cc0eaad7c33315a3c51d3037983cfb001e80c8723a6db5c819fd587b414195a` |
| `186 × 186` | 330 | **334** | `+4` | `rot2` (`C2`) | Tabu search | [`n186_k334_c2.rle`](n186_k334_c2.rle) | `9ce3e2c4f45f7945cd8df1498dad6e0b9713d676fe31359cc50bd8cdc6001700` |
| `190 × 190` | 336 | **337** | `+1` | none | Tabu search | [`n190_k337_asym.rle`](n190_k337_asym.rle) | `814079ac5f8722c9a782fccf43a0ebf7864f727bbf84dfb9c5c0bf255d43ee36` |
| `194 × 194` | 344 | **346** | `+2` | none | Border crop `D(n-1) >= D(n) - 4` | [`n194_k346_asym.rle`](n194_k346_asym.rle) | `f96a310be540f9ecb3b5b2dde6e6c5dfcd5aadca04f0f5bc3d50503f01ba8459` |
| `195 × 195` | 348 | **350** | `+2` | none | Tabu search | [`n195_k350_asym.rle`](n195_k350_asym.rle) | `4b7a3a9295f41d8966a012e1f89a34133916d0b372231f6e1d9bede0a561cace` |
| `197 × 197` | 352 | **353** | `+1` | none | Tabu search | [`n197_k353_asym.rle`](n197_k353_asym.rle) | `b575ce9086c90d58e7249625f20f262cde815bd66521d52c8efdb26428bc87f3` |
| `198 × 198` | 354 | **355** | `+1` | none | Tabu search | [`n198_k355_asym.rle`](n198_k355_asym.rle) | `b8f18f8b21813c0bf33af34b4e2c2af61dd75db920f5677a162d1aa40e59b040` |

### Additional Symmetric Witness

- `108 × 108`, `k = 196` (`+2` over snapshot `194`, `T = 0`, `rot4` / `C4`): [`n108_k196_c4.rle`](n108_k196_c4.rle) (SHA-256: `ec9a96e7433967de7382dc8773a0b3f3b9809d3ce7ded3387effcc1b563b882c`). Retained as the highest verified 4-fold rotationally symmetric witness for `n = 108`.

## Dual Independent Verification

All **36 RLE files** (35 closed records + `n108_k196_c4.rle`) have been verified `T = 0` by **both**:
1. Exact arbitrary-precision Python verifier [`solver/verify_rle.py`](solver/verify_rle.py) (`O(k²)` reduced-direction hashing).
2. Thomas Prellberg's official C++ verifier [`tools/verify.cpp`](https://github.com/ThomasPrellberg/ntil/blob/main/tools/verify.cpp) (`g++ -O3 -std=c++17`, exact 64-bit signed integer cross-products).

Full machine-readable metadata is in [`verified_records.json`](verified_records.json), and solver source code, phase scripts, run logs, and the hashed catalogue snapshot are in [`solver/`](solver/).
