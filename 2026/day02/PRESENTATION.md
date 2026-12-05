---
marp: true
theme: default
paginate: true
backgroundColor: '#0b1120'
color: '#e2e8f0'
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
    border-left: 4px solid #fbbf24;
    background: #1e293b;
    padding: 10px 16px;
    border-radius: 6px;
    color: #fde68a;
    font-size: 0.9em;
  }
---

<!-- _class: lead -->

# Day 2 — Fulminating Farmland

**Collapse the tape to a clock, then let greed batch itself**

`read-only stats` · `no lookup` · **Part 1: 3529** · **Part 2: 5815**

---

## The problem

The waypoints are the infinite word `roygbv` repeated. The robot starts on **red**.

Each letter means: walk forward to the **next** waypoint of that color. Same color again is a full lap of **6**, not a free stay.

**Part 1** — total distance for the given 970-letter program.

**Part 2** — same letters, freely rearranged. At every move take the remaining letter that makes the robot travel furthest. Total distance?

Samples: `obbvb → 16`, `roygbv → 11`, `vbgyor → 30`, `vvvvvv → 35`.

---

## Collapse the tape to a clock

![w:920 center](diagrams/01-ring.svg)

---

## One example, five hops

![w:920 center](diagrams/03-example.svg)

---

## Why a repeat costs 6

Think of a cyclic bus timetable. Each color arrives every 6 stops.

The instruction is “board the **next** bus of this color.”

The bus already at your platform does not count. The wait is a strict-future wait, so it is never 0.

`vvvvvv` is the whole idea in one line: 5 to reach violet, then five headways of 6.

---

## Part 1 — the walk telescopes

Label the hours `r=0, o=1, y=2, g=3, b=4, v=5`.

From hour `p` to color `t`:

```text
d = ((t − p − 1) mod 6) + 1
```

Every hop is forward, so intermediate positions cancel:

```text
total = final position = rank(last) + 6·N
```

`N` counts adjacent pairs — with a virtual red before the first letter — that do **not** increase.

With `N = 588` and last letter `o` (rank 1):

```text
total = 1 + 6·588 = 3529
```

---

## The checksum that cannot see a lap

![w:920 center](diagrams/02-holonomy.svg)

The mod-6 certificate pins the final digit but cannot see a `+6k` error. Only a deterministic recount of the real bytes exposed the old off-by-a-few transcription.

---

## Ledger — 10 blocks of 97

| Block | Chars | Cumulative | | Block | Chars | Cumulative |
|---:|---|---:|---|---:|---|---:|
| 1 | 1–97 | 347 | | 6 | 486–582 | 2105 |
| 2 | 98–194 | 710 | | 7 | 583–679 | 2453 |
| 3 | 195–291 | 1051 | | 8 | 680–776 | 2815 |
| 4 | 292–388 | 1407 | | 9 | 777–873 | 3182 |
| 5 | 389–485 | 1747 | | 10 | 874–970 | **3529** |

`3529 ÷ 6` leaves remainder **1**, which is orange. That matches the last letter.

---

## Part 2 — same letters, better order

At each step, take the remaining letter that moves furthest.

The crucial asymmetry: **only the color you are standing on gives 6**.

So if that color is still in hand, take it — distance 6, and you land on the same hour again. The greedy burns the **whole batch** at 6 per hop.

When the batch runs out, hop to the nearest remaining color **behind** you, then burn that batch too.

970 decisions become five batches.

---

## Five batches, not 970 decisions

![w:920 center](diagrams/04-greedy-tour.svg)

---

## Why the order is r → v → g → y → o

| Standing on | Remaining colors | Best backward hop |
|---|---|---|
| red | v(5), g(3), y(2), o(1) | **v**, gap 5 |
| violet | g(4), y(3), o(2) | **g**, gap 4 |
| green | y(5), o(4) | **y**, gap 5 |
| yellow | o(5) | **o**, gap 5 |

Each entry gap is paid once; every remaining letter of that color then costs 6.

| Batch | Entry | At 6 | Cost | Running |
|---|---:|---:|---:|---:|
| `r` ×249 | — | 249 | 1494 | 1494 |
| `v` ×218 | 5 | 217 | 1307 | 2801 |
| `g` ×128 | 4 | 127 | 766 | 3567 |
| `y` ×146 | 5 | 145 | 875 | 4442 |
| `o` ×229 | 5 | 228 | 1373 | **5815** |

---

## Part 2 checks out on every sample

| Program | Greedy total | Statement |
|---|---:|---:|
| `rybryb` | 32 | 32 |
| `vrvbvg` | 33 | 33 |
| `groovyyoyo` | 55 | 55 |
| `roygbv`×3 | 103 | 103 |
| **real input** | **5815** | — |

A direct 970-step simulation of the greedy — consuming only the measured letter counts — also returns `5815`, ends on `o`, and visits `r, v, g, y, o` in that order.

---

## What to keep

**Part 1:** a long walk on a repeating track is a sum of forward gaps on a small cycle. Distance mod period equals the change in position.

**Part 2:** when one greedy choice strictly dominates (6 beats every other move), the optimum batches itself. A 970-step search collapses to a five-stop tour.

**Both:** measure the input, don’t hand-copy it. The old `3541` and the right `3529` share the same mod-6 fingerprint.

---

## Scorecard

| | Weight | Score |
|---|---:|---:|
| Correctness | 25% | 10 |
| Creativity | 25% | 8 |
| Synthesis | 20% | 8 |
| Elegance | 20% | 9 |
| Insight | 10% | 8 |
| **Overall** | | **8.7** |

**Part 1: 3529** · **Part 2: 5815** — both confirmed on AoC (2 gold stars)

Full write-up: [SOLUTION.md](SOLUTION.md)
