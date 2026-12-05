---
marp: true
theme: default
paginate: true
backgroundColor: '#0b1120'
color: '#e2e8f0'
style: |
  section {
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    padding: 26px 40px;
    font-size: 22px;
    justify-content: flex-start;
    box-sizing: border-box;
  }
  h1, h2, h3 { color: #f8fafc; margin: 0 0 0.3em 0; line-height: 1.2; }
  h1 { font-size: 1.9em; color: #38bdf8; }
  h2 { font-size: 1.25em; border-bottom: 2px solid #1e293b; padding-bottom: 4px; }
  h3 { font-size: 1em; color: #7dd3fc; }
  p { margin: 0.35em 0; }
  ul, ol { margin: 0.25em 0; padding-left: 1.1em; }
  li { margin: 0.18em 0; }
  code {
    background: #1e293b; color: #7dd3fc;
    padding: 1px 5px; border-radius: 4px; font-size: 0.9em;
  }
  pre {
    background: #0f172a; border: 1px solid #334155;
    border-radius: 9px; font-size: 0.62em; line-height: 1.4;
    padding: 10px 14px; margin: 0.4em 0;
  }
  pre code { background: none; padding: 0; font-size: 1em; }
  table {
    font-size: 0.62em; width: 100%;
    border-collapse: collapse; margin: 0.4em 0;
  }
  th { background: #1e293b; color: #38bdf8; }
  td, th { border: 1px solid #334155; padding: 3px 8px; }
  /* Marp's default theme paints table rows white and stripes even rows. */
  section table tr { background-color: #0f172a !important; }
  section table th {
    background-color: #1e293b !important;
    color: #38bdf8 !important;
  }
  section table td {
    background-color: #0f172a !important;
    color: #e2e8f0 !important;
  }
  blockquote {
    border-left: 4px solid #fbbf24; background: #1e293b;
    padding: 8px 14px; border-radius: 6px;
    color: #fde68a; font-size: 0.85em; margin: 0.5em 0;
  }
  img { display: block; margin: 0.3em auto 0 auto; }
  strong { color: #f8fafc; }
  em { color: #fbbf24; font-style: normal; }
  section.lead h1 { color: #38bdf8; }
---

<!-- _class: lead -->

# Day 3 — Foggy Forest

**Functional detection by counting squares**

```text
Part 1   axis-aligned squares    400
Part 2   squares any rotation  2,228
```

Both confirmed on Advent of Code.

---

## Roadmap

| Part | Question |
|---|---|
| **I. The problem** | What exactly is counted? |
| **II. The approaches** | Every method, why it works, what it costs |
| **III. How I solved it** | The real sequence, the numbers, the errors |

Plus: evaluation, and how the work was produced.

---

<!-- _class: lead -->

# Part I — The problem

---

## What the Elves actually ask

- The map is a grid of trees `#` and ground `.`.
- Count the sets of four trees on the corners of a square.
- **Part 1:** the square must be axis-aligned.
- **Part 2:** the square may be rotated.

The petrichor story is decoration. The task is exact combinatorics.

---

## The map is a binary matrix

```text
T(r, c) = 1   if there is a tree at row r, column c
T(r, c) = 0   otherwise
```

Rows and columns are numbered from 1.

Two rules for every count:

- Only the **four corners** must be trees.
- Trees on edges or inside are irrelevant.

---

## Part 1: the predicate

A square is a triple `(r, c, d)` with `d ≥ 1`:

```text
T(r, c) = T(r, c+d) = T(r+d, c) = T(r+d, c+d) = 1
```

The count is the number of such triples.

One triple, four distinct cells, one square.

---

![w:780 center](diagrams/01-predicate.svg)

---

## Why triples cannot double-count

- Every square has exactly **one** top-left corner `(r, c)`.
- Every square has exactly **one** side `d` at that corner.
- Conversely, every triple yields four distinct cells.

So `(r, c, d) ↔ square` is a bijection.

The rest of Part 1 is bookkeeping and verification.

---

## Corners only: the 30 calibration

The full 5×5 block scores **30**, not 1:

```text
side 1:  4 × 4 = 16
side 2:  3 × 3 =  9
side 3:  2 × 2 =  4
side 4:  1 × 1 =  1
total            30
```

If boundary trees mattered, the count would be 1.

---

## Part 1: all ten examples

| Map | Squares |
|---|---:|
| `#...#` corners, side 4 | 1 |
| 2×2 block | 1 |
| highlighted corners, dense 5×5 | 1 |
| two 2×2 blocks | 2 |
| staggered 5×7 | 2 |
| 3×3 grid of corners | 2 |
| sparse 5×5 | 2 |
| `#.#.#` cross | 5 |
| dense 5×5 | 5 |
| full 5×5 block | **30** |

Density is not the point; alignment is.

---

## Part 2: rotations

A rotated square is a pair of lattice vectors:

```text
u = (a, b)        v = (−b, a)      v is u turned 90°
```

```text
vertices:  P,  P+u,  P+v,  P+u+v
side    = √(a² + b²)
box     = (a+b) × (a+b)
```

`b = 0` is the Part 1 case. Same formula.

---

![w:780 center](diagrams/04-rotated-square.svg)

---

## Part 2: all eight examples

| Map | Squares |
|---|---:|
| `#...#` corners | 1 |
| vector `(1,3)` | 1 |
| 45° diamond | 1 |
| vector `(4,2)` | 1 |
| 3×3 lattice, spacing 3 | 6 |
| 7×7 diagonal pattern | 6 |
| dense 5×5 | 5 |
| full 7×7 block | **196** |

---

## Part 2: the 7×7 calibration

For a full `N × N` grid every placement works:

```text
S(N) = Σ_a Σ_b (N − a − b)²  =  Σ_k k (N − k)²
```

For `N = 7`:

```text
1·36 + 2·25 + 3·16 + 4·9 + 5·4 + 6·1
= 36 + 50 + 48 + 36 + 20 + 6 = 196  ✓
```

---

## Two closed forms, two questions

| Full grid | Aligned only | All rotations |
|---|---:|---:|
| `N = 5` | 30 | 50 |
| `N = 7` | 91 | 196 |
| `N = 141` | 924,490 | 32,936,190 |

```text
aligned:  Σ (N − d)²
rotated:  Σ k (N − k)²
```

The statement's 30 is aligned; its 196 is all-rotation.

---

## The real input

| Quantity | Value |
|---|---|
| Grid | **141 × 141** |
| Characters | 19,881 = 141², no newline |
| Trees | **1,561** |
| Density | **7.85%** |
| Trees per row | 1 … 23, mean 11.07 |
| Shift correlation | flat, 105–151 pairs |

The one-dimensional statistics show no period. The structure is higher-order.

---

## The two answers

```text
Part 1    axis-aligned squares      400
Part 2    squares any rotation    2,228
```

Of the 2,228:

```text
aligned    400
rotated  1,828
```

---

<!-- _class: lead -->

# Part II — The approaches

---

## Why more than one

Every approach computes the same predicate.

- **Speed:** naive `4·10⁸` tests; span form `3·10⁶`.
- **Trust:** independent enumerations share only the predicate.

Three approaches per part, plus a bridge between the parts.

---

## Part 1 — Approach A: quadruple loop

```text
for r1 < r2 in rows:
  for c1 < c2 in columns:
    if T(r1,c1) and T(r1,c2)
    and T(r2,c1) and T(r2,c2)
    and r2-r1 == c2-c1:
      count++
```

Correct, and easy to trust.

Cost: `O(H²W²)` — about `4·10⁸` cell tests.

---

## Part 1 — Approach B: colliding spans

A span is a pair of trees at columns `(c, c+d)`, keyed `(c, d)`.

> A side-`d` square at rows `(r, r+d)` exists iff both rows carry key `(c, d)`.

```text
for each key (c,d):
  rows = rows carrying key (c,d)
  for i < j in rows with rows[j]-rows[i] == d:
    count++
```

Cost: about `3·10⁶`.

---

## Approach B is a 4-point correlation

```text
C(d) = Σ_r Σ_c T(r,c) T(r,c+d) T(r+d,c) T(r+d,c+d)

count = Σ_{d ≥ 1} C(d)
```

This is the 4-point correlation at displacement `(d, d)` — a diagonal slice.

The count is a *statistic* of the pattern, not an accident of one corner.

---

![w:780 center](diagrams/02-span-collision.svg)

---

## Part 1 — Approach C: common columns

For a row pair `r1 < r2`, let `d = r2 − r1`:

```text
for r1 < r2:
  d = r2 - r1
  M = columns where both rows have trees
  count += #{ c in M : c + d in M }
```

No span dictionary at all.

Cost: `O(H²W)`, about `3·10⁶`.

---

## What each approach enumerates

| Approach | Enumerates | Work |
|---|---|---:|
| A | row pair × column pair | `4·10⁸` |
| B | span key × row list | `3·10⁶` |
| C | row pair × common columns | `3·10⁶` |

B groups by column; C groups by row pair.

They are not rearrangements of each other.

---

## The ecological lens

A forest map is a **binary point pattern**.

Spatial statistics asks "natural or planted?" with:

- `g(r)` / Ripley's `K` — second-order structure
- higher-order correlations — what pairs cannot see

Counting squares is a diagonal slice of the 4-point correlation.

> A natural forest is near-Poisson. A lattice lights up.

---

## The null model

Under independent cells at density `p`, four cells are trees with probability `p⁴`:

```text
expected = p⁴ × number of placements
```

| Null | Expected | Observed | Excess |
|---|---:|---:|---:|
| Aligned, global `p` | 35.1 | 400 | **11.4×** |
| Aligned, row densities | 51.9 | 400 | **7.7×** |
| Rotated, global `p` | 1,251.8 | 2,228 | **1.8×** |

---

![w:780 center](diagrams/03-histogram-null.svg)

---

## A second diagnostic: corner trees

| | Observed | Poisson |
|---|---:|---:|
| Aligned | **677 / 1,561 = 43.4%** | ≈ 8.6% |
| Any rotation | **1,549 / 1,561 = 99.2%** | ≈ 96.0% |

- Aligned: 43% versus 9% — extraordinary.
- Rotated: almost every tree is a corner by chance too — saturated.

The diagnostic dies when rotations are allowed.

---

## Part 2: the geometry

- `u = (a,b)`, `v = (−b,a)`: a quarter turn.
- Vertices: `P, P+u, P+v, P+u+v`.
- Bounding box: `(a+b) × (a+b)`.
- Fits only if `a + b ≤ 140`.

A tilted square uses the diagonal, so it can be longer than any aligned one.

---

## Part 2: the counting formula

```text
count = Σ_{a≥1} Σ_{b≥0}
        #{ P : T(P)=T(P+u)=T(P+v)=T(P+u+v)=1 }
```

Closed form for a full `N × N` grid:

```text
S(N) = Σ_k k (N − k)²
S(7)   = 196
S(141) = 32,936,190
```

---

## The trap: four edges per square

Walking tree-to-tree vectors and testing a perpendicular corner counts each square **four times** — once per edge.

Keeping only "positive" directions still counts it **twice** — once per parallel side.

Two fixes:

1. canonical direction;
2. divide by four.

---

![w:780 center](diagrams/05-normalisation.svg)

---

## The canonical-edge proof

With `u = (a,b)`, `a ≥ 1`, `b ≥ 0`:

| Edge | Vector | `Δrow ≥ 1` | `Δcol ≥ 0` | Kept |
|---|---|---|---|---|
| `u` | `(a,b)` | ✓ | ✓ | **yes** |
| `v` | `(−b,a)` | ✗ | ✓ | no |
| `−u` | `(−a,−b)` | ✗ | ✗ | no |
| `−v` | `(b,−a)` | ✓ | ✗ | no |

Exactly one edge passes, so the count is a bijection.

---

## Part 2 — Approach D: tree-pair vectors

```text
for P, Q in trees, Q after P:
  dr = Q.r - P.r;  dc = Q.c - P.c
  if dr >= 1 and dc >= 0:
    if T(P.r-dc, P.c+dr)          # P+v
    and T(Q.r-dc, Q.c+dr):        # Q+v
      count++
```

Only real trees start a search.

Cost: `O(n²)` with `n = 1,561` — about `2.4·10⁶`.

---

## Part 2 — Approach E: box placements

```text
for each tree P = (r,c):
  for a = 1 .. H-r:
    for b = 0 .. min(r-1, W-c-a):
      if T(r+a, c+b)             # P+u
      and T(r-b, c+a)            # P+v
      and T(r+a-b, c+a+b):       # P+u+v
        count++
```

Same predicate, different invariant: an error in the anchor shows up.

---

## Part 2 — Approach F: four sides ÷ 4

```text
for P, Q in trees, P != Q:
  if T(P.r-dc, P.c+dr) and T(Q.r-dc, Q.c+dr):
    count4++
count = count4 / 4
```

No sign filter, just the divide-by-four.

This is the falsifier for the canonical edge:

```text
8,912 / 4 = 2,228       784 / 4 = 196
```

---

## The bridge: `b = 0` is Part 1

Setting `b = 0` leaves only axis-aligned squares.

```text
b = 0 restricted count  =  400  =  Part 1
```

Part 1's count is a sub-sum of Part 2's, from the same code path.

An error would have to preserve this coincidence to survive.

---

![w:780 center](diagrams/06-detection-power.svg)

---

## What rotation costs

```text
shape classes    140  →    9,870     (70×)
placements     924,490 → 32,936,190  (35.6×)
excess           11.4× →      1.8×
```

The aligned probe is sharp because the axes agree.

The invariant probe searches every direction and pays in trials.

> Less variance, less signal.

---

<!-- _class: lead -->

# Part III — How I solved it

---

## The sequence

```text
1  read Part 1, extract predicate and examples
2  measure the input
3  derive A, then B, then C
4  count with B and C, check A and transpose
5  calibrate on seven examples
6  report 400                  → confirmed
7  read Part 2, extract geometry and examples
8  derive canonical edge and closed forms
9  calibrate on eight examples
10 count three ways, check b = 0 → 400
11 report 2,228                → confirmed
```

---

## Measurement (read-only)

| Quantity | Value |
|---|---|
| Bytes | 19,881 = 141², no newline |
| Grid | 141 × 141 |
| Trees | 1,561 |
| Row counts | 1 … 23, mean 11.07 |
| Density | 0.078517 |
| Shift correlation | flat, 105–151 |

The flat correlation rules out a one-dimensional planted period.

---

## Part 1 — the result

```text
boxes  3–9  10–19 20–29 30–39 40–49 50–59 60–69 70–74
n       56    55     65    60    59    53    51     1
total                                            400
```

- Sides run 3 … 74.
- **No** side-1 or side-2 squares at all.
- Largest: side 74, rows 65/139, columns 17/91.

---

## Part 1 — verification

| Check | Result |
|---|---:|
| A quadruple loop | 400 |
| B span collisions | 400 |
| C common columns | 400 |
| Transposed map | 400 |
| Per-side histograms | identical |
| Seven statement examples | exact |

Agreement is on the whole histogram, not just the total.

---

## Part 2 — calibration first

| Case | Expected | Got |
|---|---:|---:|
| corners | 1 | 1 |
| `(1,3)` | 1 | 1 |
| diamond | 1 | 1 |
| `(4,2)` | 1 | 1 |
| 3×3 lattice | 6 | 6 |
| 7×7 diagonal | 6 | 6 |
| dense 5×5 | 5 | 5 |
| full 7×7 | **196** | **196** |

---

## Part 2 — the result

```text
box  0–9  10–19 20–29 30–39 40–49 50–59 60–69 70–79
n     91    213   289   341   327   311   262   148

box 80–89 90–99 100–109 110–119 120–129 130–139
n    124    56     38      19       6       3

total 2,228 = 400 aligned + 1,828 rotated
```

---

## Part 2 — verification

| Check | Result |
|---|---:|
| D tree-pair vectors | 2,228 |
| E box placements | 2,228 |
| F four sides ÷ 4 | 8,912 / 4 |
| Transposed map | 2,228 |
| Box histograms | identical |
| `b = 0` slice | 400 |
| 7×7 calibration | 196 |

---

## The longest squares

| | Aligned | Rotated |
|---|---|---|
| Side | 74 | √13,396 = 115.741 |
| Shape | `d = 74` | `a = 114`, `b = 20` |
| Corners | `(65,17) (65,91) (139,17) (139,91)` | `(24,4) (138,24) (4,118) (118,138)` |

Both sets read directly from the map: all `#`.

---

## Mistakes caught

- **Phantom ÷2.** I assumed double counting; the 7×7 calibration returned 196, not 392.
- **Precedence bug.** `int(a + b/10)*10` produced impossible buckets; fixed to `int((a+b)/10)*10`.
- **Stale statistic.** "1,360 corner trees" did not reproduce: it is 677 aligned and 1,549 rotated.

---

## Where the numbers come from

| Kind | Items |
|---|---|
| Measured | 141×141 · 19,881 · 1,561 · 7.85% · row counts |
| Derived | 924,490 · 35.1 · 51.9 · 9,870 · 32,936,190 |
| Computed 4 ways | 400 · 2,228 · both histograms |
| Spot-read | side 74 · side 115.741 |
| Modelled | 8.6% · 96.0% · the three excess ratios |

---

## Evaluation

| Parameter | Weight | Score | Rationale |
|---|---:|---:|---|
| Correctness | 25% | **10** | Confirmed; four agreeing counts per part |
| Creativity | 25% | **8** | Spans; quarter-turn vectors |
| Synthesis | 20% | **9** | Null models quantify the rotation cost |
| Elegance | 20% | **8** | Uniqueness proved, `b = 0` bridge |
| Insight | 10% | **9** | Trap shown, cost made numeric |
| **Overall** | | **8.8** | `2.50 + 2.00 + 1.80 + 1.60 + 0.90` |

---

## How this was produced

- No web search, no lookup, no submission.
- No Python or compiled solver: counts came from `awk`.
- That read-only counting exception is the borderline; stated plainly.
- No subagents for Day 3.
- Null models and Poisson percentages are approximations, labelled.
- The deck was not rendered to images.

---

## Takeaways

- A local predicate summed over a grid is often a correlation-function slice.
- A rotated square is two quarter-turn vectors; `b = 0` recovers Part 1.
- Invariance costs multiplicity: 11.4× becomes 1.8×.

```text
Part 1  400        Part 2  2,228        both confirmed
```

Full derivation: [SOLUTION.md](SOLUTION.md)
