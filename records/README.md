# Verified No-Three-In-Line Records (RLE)

Pure crystals (`T = 0`, zero collinear triples) improving the live [Thomas Prellberg `ntil` catalogue](https://thomasprellberg.github.io/ntil/) as of 2026-12-22.

| Grid `n × n` | Previous `ntil` record | New record `k` | Gain | Symmetry | File | SHA-256 |
|---:|---:|---:|---:|---|---|---|
| `108 × 108` | 194 | **197** | `+3` | `none` | [`n108_k197_asym.rle`](n108_k197_asym.rle) | `67a1748065adfee015ed03131e09c1e5400cee28fba1a1b3794c4c77360d827e` |
| `108 × 108` | 194 | **196** | `+2` | `rot4` (`C4`) | [`n108_k196_c4.rle`](n108_k196_c4.rle) | `ec9a96e7433967de7382dc8773a0b3f3b9809d3ce7ded3387effcc1b563b882c` |
| `142 × 142` | 252 | **253** | `+1` | `none` | [`n142_k253_asym.rle`](n142_k253_asym.rle) | `d745ef1c531b2585990823c9ca345d2b0b38799574c441df5f177dc96c81c348` |

## Verification

Each `.rle` file uses the standard RLE format compatible with `https://thomasprellberg.github.io/ntil/` and passes exact integer $O(k^3)$ collinearity verification (`T = 0`) and byte-for-byte RLE round-trip:

```bash
python3 records/verify_rle.py records/n108_k197_asym.rle records/n108_k196_c4.rle records/n142_k253_asym.rle
```
