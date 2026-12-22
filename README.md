**English** | [Русский](README.ru.md)

# No-Three-in-Line Problem (Henry Dudeney's Puzzle) — Pure Crystals

> **Play online (no install, works offline):** [**Open Pure Crystals — Interactive Game & Flammenkamp Map**](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html) · [**Flammenkamp's Map (#map)**](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html#map)

An open repository for Henry Dudeney's classic 1917 **No-Three-in-Line Problem**: placing as many points as possible (up to $2n$ for $n \ge 2$) on an $n \times n$ integer grid so that no three points lie on the same straight line — horizontally, vertically, diagonally, or along any slanted line.

---

## Interactive Game & Atlas

- **[Launch Pure Crystals online](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html)** (standalone zero-dependency single-file app: [`pure-crystals.html`](pure-crystals.html), English & Russian):
  1. **Play: Build a Crystal** — place points on an $n \times n$ grid ($n = 3 \dots 10$) with instant highlighting of all blocked lines (horizontal, vertical, $45^\circ$, and arbitrary slanted lines like $1:2$ or $2:3$), spoiler-free gameplay, undo, $90^\circ$ rotation, PNG/SVG/TXT export, and an optional *Find all solutions* mode.
  2. **[Flammenkamp's Map](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html#map)** — interactive atlas of all $307$ unique full pure crystals ($2{,}110$ total solutions across $n = 3 \dots 10$) grouped by the symmetry group of the square $D_4$, with a school-friendly glossary and live $D_4$ inspector.

---

## Terminology

- **Crystal** *(project metaphor)* — any point configuration on an $n \times n$ grid (possibly containing collinear triples, $T \ge 0$).
- **Pure crystal** *(project metaphor)* — a configuration with zero collinear triples ($T = 0$).
- **Full (maximum) pure crystal** — a pure crystal of maximum size $2n$ ($n \ge 2$, with exactly two points in every row and every column; e.g., $150$ points on $75 \times 75$).

---

## Current Frontier (as of December 22, 2026)

According to [Achim Flammenkamp's No-Three-in-Line Archive](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html) ($431{,}028$ recorded solutions):
- Full $2n$-point pure crystals are known for all $2 \le n \le 74$, as well as for $n \in \{76, 78, 80\}$.
- **The smallest open case is $n = 75$** (target: $2n = 150$ points with $T = 0$).

In our computational experiments on the $75 \times 75$ grid, we found and independently certified an irreducible pure crystal **$C_{148}$** of size $2n - 2 = 148$ ($T = 0$). Unlike a trivial embedding of a known $74 \times 74$ solution, $C_{148}$ uses all $75$ rows and all $75$ columns, is completely asymmetric ($|\operatorname{Aut}_{D_4}| = 1$), and has maximum overlap of at most $11$ and $10$ points (under $D_4$ symmetries and integer translations) with the two known $74 \times 74$ solutions.

---

## Related Preprints & Articles

- **Popular-science introduction:** [English (`articles/popular-intro.md`)](articles/popular-intro.md) · [Русский (`articles/popular-intro.ru.md`)](articles/popular-intro.ru.md)
- **Companion papers & verification repository:** [`alexzah-droid/no-three-in-line-problem-papers`](https://github.com/alexzah-droid/no-three-in-line-problem-papers)
  - **C148 ($75 \times 75$, $148$ points, $T = 0$):** [Preprint folder (`v6`)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/tree/v6/papers/crystal-75-c148) · [PDF (EN)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/crystal-75-c148/c148_en.pdf) · [PDF (RU)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/crystal-75-c148/c148_ru.pdf)
  - **Order-Preserving Local Grid Refinement (mod-17 lower bounds):** [Preprint folder (`opgr-v5.1`)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/tree/opgr-v5.1/papers/order-preserving-grid-refinement) · [PDF (EN)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/order-preserving-grid-refinement/mod17.pdf)

---

## Repository Structure

```text
.
├── pure-crystals.html            # Standalone EN/RU interactive game & Flammenkamp atlas (GitHub Pages)
├── README.md                     # Project overview (English)
├── README.ru.md                  # Project overview (Russian)
├── articles/
│   ├── popular-intro.md          # Popular-science article & open challenge (English)
│   └── popular-intro.ru.md       # Popular-science article & open challenge (Russian)
├── tests/
│   └── test_pure_crystals.py     # Playwright end-to-end test suite for pure-crystals.html
├── .gitignore
└── LICENSE                       # MIT License
```

---

## Running Tests

The end-to-end browser test suite checks gameplay mechanics, collinearity blocking, undo/rotation, EN/RU switching without state loss, Flammenkamp's Map filters, inspector, and desktop/mobile layout:

```bash
python3 tests/test_pure_crystals.py
```

---

## How to Contribute

This repository is open to students, teachers, puzzle enthusiasts, researchers, and **owners of autonomous solvers and AI agents**:
- Try the [online game](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html) with kids, students, or friends.
- Fork the repo, open an Issue, or submit a Pull Request with new pure crystals, exact verifiers, SAT/CP-SAT encodings, local-search heuristics, or ideas for $n = 75$ and larger odd grids.
- If your solver finds a notable configuration (such as $m = 149$ or a full $m = 150$ pure crystal on $75 \times 75$, or new independent pure crystals for other open $n$), please include the exact integer coordinates and a verification script.

---

## License

Released under the [MIT License](LICENSE).
