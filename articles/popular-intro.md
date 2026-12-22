**English** | [Русский](popular-intro.ru.md)

# The No-Three-in-Line Problem (Henry Dudeney's Puzzle): A Game for Kids, Pure Crystals, and an Open Challenge

> **Try it right now:** [Open the Pure Crystals online game & interactive atlas](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html)

Picture an ordinary $n \times n$ square grid — a sheet of graph paper or a chessboard. The puzzle is simple enough for a child to grasp in a minute:

> **Place as many points as possible on an $n \times n$ grid so that no three points lie on the same straight line.**

It sounds almost like tic-tac-toe or the eight queens puzzle — until you notice the catch. Forbidden lines are **not only** rows, columns, and familiar $45^\circ$ diagonals. **Every** straight line of any slope is forbidden: for example, stepping "two right, one up" (like a chess knight) also defines a straight line, and three points along that ray immediately break the solution!

Because each of the $n$ rows can hold at most two points (a third would put three on one horizontal line), the absolute ceiling for an $n \times n$ grid ($n \ge 2$) is **$2n$ points**. English mathematician and puzzle creator Henry Ernest Dudeney introduced this problem in 1917 (Puzzle #317 in *Amusements in Mathematics*). More than a century later, mathematicians still do not know whether the $2n$ ceiling is achievable for all sufficiently large $n$!

---

## Crystals and Pure Crystals

When you spend a lot of time with this problem, dry phrases like "integer lattice subsets in general position" quickly wear thin. In this project we use a visual metaphor — a **crystal**:

- **Crystal** — any arrangement of points on an $n \times n$ grid. It may still contain "defects" — collinear triples (for example, a crystal with $T = 2$ or $T = 10$ triples).
- **Pure crystal** — a configuration with **zero** collinear triples ($T = 0$). No defects, no accidental straight line through three points.
- **Full (maximum) pure crystal** — a pure crystal of maximum size **$2n$** (for $n \ge 2$: exactly two points in every row and every column). For $n = 4$ that means $8$ points, for $n = 5$ it is $10$ points, and for $n = 75$ it is the elusive $150$ points.

Looking at completed pure crystals, they really do resemble cross-sections of real crystals — sometimes symmetric, sometimes deceptively chaotic, yet remarkably tense: nudge a single point by one cell, and an invisible straight line shoots straight across the board.

---

## How It Started at Home: From $n = 4$ to a Single-File HTML Game

What makes this puzzle special is that it lives in two worlds at once: serious combinatorics and the kitchen table.

At home we have been tackling small values of $n$ with the kids — my daughter already built a full pure crystal for **$n = 4$** (all $8$ points on a $4 \times 4$ grid) on her own and is eagerly attacking **$n = 5$** and **$n = 6$**. On paper, though, it quickly gets hard to check tricky slanted lines like $1:2$ or $2:3$ by eye: a child celebrates placing the last point, only to discover three points quietly lined up across the board.

That led to **[Pure Crystals](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html)** — a standalone, zero-dependency single HTML file (playable online on GitHub Pages or offline by downloading [`pure-crystals.html`](../pure-crystals.html)) with English and Russian interfaces and two modes:
1. **Play: Build a Crystal** — a clean $n \times n$ grid ($n = 3 \dots 10$) where you place points by clicking. As soon as two points are on the board, every remaining cell on their line is blocked automatically (rows, columns, $45^\circ$ diagonals, and all slanted lines). Kids *see* the geometry right away without manual checking — and without spoilers.
2. **[Flammenkamp's Map](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html#map)** ($n = 3 \dots 10$) — all $307$ unique full pure crystals ($2{,}110$ total solutions) grouped by the symmetry group of the square $D_4$, complete with a school-friendly math glossary and interactive $D_4$ rotation/reflection inspector.

---

## Where the Research Frontier Stands (as of December 22, 2026)

While a full pure crystal on $4 \times 4$ or $5 \times 5$ can be found over a cup of tea, combinatorial explosion rapidly overwhelms modern servers and SAT solvers as $n$ grows.

According to Achim Flammenkamp's open archive ([wwwhomes.uni-bielefeld.de/achim/no3in/readme.html](https://wwwhomes.uni-bielefeld.de/achim/no3in/readme.html), $431{,}028$ recorded solutions), as of December 22, 2026:
- Full **$2n$-point pure crystals** are known for all **$2 \le n \le 74$**, as well as for even **$n \in \{76, 78, 80\}$**.
- **The smallest open case is $n = 75$** (target: $150$ points on a $75 \times 75$ grid with $T = 0$).

Why has odd $n = 75$ proved so stubborn? Even grids are much friendlier to symmetry ($D_4$, $90^\circ$, and $180^\circ$ rotations dramatically shrink the search space for SAT solvers), whereas on odd $75$ symmetry constraints break much more harshly.

In our own computational experiments on the $75 \times 75$ grid we have not reached $150$ yet, but we found and independently certified an irreducible **pure crystal $C_{148}$ of size $2n - 2 = 148$** ($T = 0$). Of course, $148$ points on $75 \times 75$ can be obtained trivially by embedding a known $74 \times 74$ solution and leaving one row and one column empty. $C_{148}$ is genuinely different:
- it uses **all $75$ rows and all $75$ columns** (removing any one row and one column leaves at most $146$ points);
- it is completely asymmetric ($|\operatorname{Aut}_{D_4}| = 1$);
- under all $D_4$ symmetries and arbitrary integer translations, its maximum overlap with the two known $74 \times 74$ solutions is only **$11$ and $10$ points out of $148$** ($8$ and $9$ points for the four corner embeddings).

We view this result modestly: it is still two points shy of $150$. Yet in problems like this, every independent certified object is a useful piece of the puzzle. The full preprint, exact integer coordinates of $C_{148}$, and an independent exact-integer verifier are published in the companion preprints repository:
- **[$C_{148}$ Preprint (EN PDF)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/crystal-75-c148/c148_en.pdf)** · **[RU PDF](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/crystal-75-c148/c148_ru.pdf)** · **[data & code (`v6`)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/tree/v6/papers/crystal-75-c148)**
- The same repository also hosts a theoretical preprint on order-preserving local grid refinement for two-pass lower bounds (the mod-17 construction): **[PDF (EN)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/blob/main/papers/order-preserving-grid-refinement/mod17.pdf)** · **[materials (`opgr-v5.1`)](https://github.com/alexzah-droid/no-three-in-line-problem-papers/tree/opgr-v5.1/papers/order-preserving-grid-refinement)**.

---

## An Open Challenge: From Students to Solver & AI-Agent Builders

This repository ([github.com/alexzah-droid/no-3-inline-problem](https://github.com/alexzah-droid/no-3-inline-problem)) is open to two audiences at once:

### 1. Parents, teachers, and puzzle lovers
Open the **[Pure Crystals online game](https://alexzah-droid.github.io/no-3-inline-problem/pure-crystals.html)** and try building a full pure crystal for $n = 4, 5, 6, 7$ with kids, students, or friends. It is a great way to feel discrete geometry without a single formula.

### 2. Mathematicians, programmers, and owners of autonomous solvers & AI agents
Many people today run their own AI agents, home servers, GPUs, SAT/CP-SAT solvers (Kissat, CaDiCaL, OR-Tools), and heuristic search scripts. The No-Three-in-Line problem for **$n = 75$** is an ideal open testbed:
- **Goal #1:** find the first full pure crystal of **$150$ points** on the **$75 \times 75$** grid (or, as a stepping stone, an independent $149$-point pure crystal).
- **Goal #2:** explore new geometric invariants, soft seeds for SAT solvers, hybrid local-search + SAT methods, and the next open odd grids ($n = 77, 79, 81, \dots$).
- **How to participate:** fork the repository, open an Issue, or submit a Pull Request with your pure crystals, code, verifiers, or findings. Every honest, reproducibly verified result — including negative ones that save others time — is welcome.

Let's see how far an open community can push Dudeney's century-old puzzle.

---

*December 22, 2026*
