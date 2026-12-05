---
marp: true
theme: default
paginate: true
backgroundColor: #0b1120
color: #e2e8f0
style: |
  section {
    font-family: system-ui, -apple-system, "Segoe UI", sans-serif;
    padding: 36px 48px;
  }
  h1, h2, h3 {
    color: #f8fafc;
    margin-bottom: 0.35em;
  }
  h1 {
    font-size: 2.1em;
    color: #38bdf8;
  }
  h2 {
    font-size: 1.45em;
    border-bottom: 2px solid #1e293b;
    padding-bottom: 6px;
  }
  code {
    background: #1e293b;
    color: #7dd3fc;
    padding: 2px 6px;
    border-radius: 5px;
  }
  pre {
    background: #0f172a;
    border: 1px solid #334155;
    border-radius: 10px;
    font-size: 0.78em;
  }
  table {
    font-size: 0.72em;
    width: 100%;
    border-collapse: collapse;
  }
  th {
    background: #1e293b;
    color: #38bdf8;
  }
  td, th {
    border: 1px solid #334155;
    padding: 4px 8px;
  }
  blockquote {
    border-left: 4px solid #fbbf24;
    background: #1e293b;
    padding: 10px 16px;
    border-radius: 6px;
    color: #fde68a;
    font-size: 0.9em;
  }
---

<!-- _class: lead -->

# Day 3 — Foggy Forest

**Turn a 4-corner search into a collision of spans**

`read-only statistics` · `no lookup` · **Part 1: 400**

---

## The problem

The map is a grid of trees `#` and ground `.`.

Count every **axis-aligned square** whose four **corners** are trees. Trees on edges or inside are fine.

```text
#...#        ##           #.#.#
.....        ##           .....
.....   ,    ..     ,     #.#.#
.....        ..           .....
#...#        ..           #.#.#
  1           1             5
```

A full 5×5 block scores `4² + 3² + 2² + 1² = 30` — the calibration that fixes the rule.

---

## What the input looks like

| | |
|---|---|
| Grid | **141 × 141** (`19,881 = 141²` bytes, no newline) |
| Trees | **1,561** |
| Density | **7.85%** |
| Trees per row | 1 … 23, mean 11.07 |

A sparse, irregular-looking map. What matters is how often four trees land on a square's corners.

---

## A square is four trees on a diagonal

![w:920 center](diagrams/01-predicate.svg)

---

## First reframing: colliding spans

Give every row its **spans**: a pair of trees at columns `(c, c+d)` is the key `(c, d)`.

A side-`d` square is exactly the *same key* appearing in rows `r` and `r+d`.

```text
answer = Σ over keys (c,d) of  # row pairs (r, r+d) carrying that key
```

Three loops over the data instead of four, and no corner ever gets counted twice.

---

## It is also a 4-point correlation

![w:920 center](diagrams/02-span-collision.svg)

---

## The cross-disciplinary lens

A forest map is a **binary point pattern**. "Natural or plantation?" is a classic spatial-statistics question, answered by the **pair-correlation function** `g(r)` and higher-order correlations.

Counting squares is exactly a **diagonal slice of the 4-point correlation**:

```text
C(d) = Σ T(r,c)·T(r,c+d)·T(r+d,c)·T(r+d,c+d)
```

A Poisson forest has almost no structure here. A planted lattice lights up.

---

## The answer, with its null model

![w:920 center](diagrams/03-histogram-null.svg)

---

## Structure worth reporting

| Side `d` | 3–9 | 10–19 | 20–29 | 30–39 | 40–49 | 50–59 | 60–69 | 70–74 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Squares | 56 | 55 | 65 | 60 | 59 | 53 | 51 | 1 |

- **No** side-1 or side-2 squares: not one 2×2 block of trees.
- Largest square: side **74** — rows 65 & 139, columns 17 & 91.
- **400** total, spread almost evenly across side lengths.

---

## Verification: four roads to 400

| Method | Idea | Total |
|---|---|---:|
| Corner anchor | loop `(r,c,d)`, test 3 other corners | **400** |
| Span collision | keys `(c,d)`, pair rows at distance `d` | **400** |
| Common columns | per row pair, find two columns `d` apart | **400** |
| Transpose | same map with rows/columns swapped | **400** |

All three algorithms also produce an **identical per-distance histogram** — not just the same total.

Statement cases reproduced: `30, 5, 5, 2, 2, 1, 2`.

---

## Why not a closed form?

There isn't one. The count depends on where the trees actually are; no density or count alone determines it.

The win is *structural*: the naive search is `O(H²W²) ≈ 4·10⁸` corner tests, while the span and common-column forms do `O(H·W·min(H,W)) ≈ 3·10⁶`. Two orders of magnitude, with the same predicate.

> The number 400 is empirical. The four independent tallies are what make it trustworthy.

---

## Honesty note

- No web lookup, no external data, no submission to Advent of Code.
- No Python or compiled solver. The tally used `awk`, which the skill's read-only counting exception covers.
- That exception is the borderline: this puzzle *is* a count, so tallying sits right on the rule-1 / rule-2 line. Stated plainly so it can be judged.
- The predicate, the three reformulations, the null model, the sample calibration and the spot checks were derived and checked here.

---

## Scorecard

| | Weight | Score |
|---|---:|---:|
| Correctness | 25% | 9 |
| Creativity | 25% | 8 |
| Synthesis | 20% | 8 |
| Elegance | 20% | 8 |
| Insight | 10% | 8 |
| **Overall** | | **8.3** |

**Part 1: 400** — pending platform confirmation.

Full write-up: [SOLUTION.md](SOLUTION.md)
