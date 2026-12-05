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

# Day 5 — Rhythmic Factory

**Reachability in three presses**

```text
Part 1   sum of distinct values   14,845
Part 2   locked until Part 1 is submitted
```

Part 1 derived and double-checked; awaiting submission.

---

## Roadmap

| Part | Question |
|---|---|
| **I. The problem** | What can the machine do, and what is counted? |
| **II. The approaches** | Paths or states? Why dedupe? |
| **III. How I solved it** | The tables, 78 values, the sum, the errors |

Two fields supply the method: **bounded model checking** and **reaction networks**.

---

# Part I — The problem

---

## The machine

- Screen starts at `0`.
- Nine buttons, each a transformation of the displayed value.
- Some buttons are **arithmetic**, some are **string rewrites**.
- Press at most **three** times.
- Count every **distinct** number reachable.

The story is a microwave; the object is a graph of screen values.

---

## Six button types

| Button | Effect on the displayed value |
|---|---|
| `[A]` | replace `0` with `A`, else append digit `A` |
| `[*A]` | multiply by `A` |
| `[/A]` | divide by `A`, round down |
| `[A->B]` | replace every digit `A` with digit `B` |
| `[oct]` | replace by the digits of its octal spelling |
| `[bksp]` | delete the rightmost digit; one digit becomes `0` |

Two are string operations, so the state is the **string**, not an arithmetic summary.

---

## What the buttons actually do

```text
0  --[3]-->  3        --[3]-->  33
123 --[*11]--> 1353
118 --[/7]--> 16      --[/7]--> 2
101 --[1->8]--> 808
123 --[oct]--> 173    --[oct]--> 255
26  --[bksp]--> 2     --[bksp]--> 0
```

Floor division and digit rewrites break every simple numeric invariant.

---

## "Reachable in at most three"

```text
V0     = {0}
V(k+1) = V(k) ∪ { t(v) : v ∈ V(k), t a button }
```

Wanted: `Σ V(3)`, each value counted once.

`V(0)` is included: the example counts `0` with "no buttons pushed".

---

## The worked example is the calibration

Buttons `[9] [*9] [/2] [1->9] [oct] [bksp]`, 22 numbers listed.

```text
0+1+2+4+5+8+9+11+13+36+40+49
+81+89+99+119+121+143
+729+819+891+999
= 4268
```

The stated total matches exactly, so **values once, and zero included**.

---

## The actual input

```text
[oct] [7] [0->5] [*7] [/3] [1->9] [*6] [bksp] [1]
```

Nine buttons. Naively: `1 + 9 + 81 + 729 = 820` sequences.

The whole problem is deciding whether to sum the **sequences** or the **states**.

---

# Part II — The approaches

---

## Approach 0: enumerate 820 sequences

- Apply every word of length ≤ 3 to `0`.
- Insert results into a set.
- Sum the set.

Correct, but by hand it is 820 evaluations, and most land on values already seen.

Keep it as the **specification**: any faster method must return the same set.

---

## Fact 1: five buttons fix zero

From `0`, the results are:

```text
[oct] -> 0    [*7] -> 0    [/3] -> 0
[1->9] -> 0   [*6] -> 0    [bksp] -> 0
[0->5] -> 5   [7] -> 7     [1] -> 1
```

So `V1 = {0, 1, 5, 7}`: **4** states, not 9.

The first press is nearly free.

---

## Fact 2: the screen value is a sufficient state

If two words end on the same value `v`, every continuation is identical.

```text
V(k+1) = V(k) ∪ T(V(k)),   T(S) = { t(v) : v ∈ S }
```

Dedupe after each press. This is not an optimisation; it is what makes 820 paths a 78-state object.

---

## Field import: bounded model checking

Hardware and software verification ask exactly this question.

- The microwave is a finite-state machine with one register.
- The buttons are the transition relation.
- Three presses is the **bound** `k = 3`.
- BMC **unrolls** the relation `k` times.
- Dedup after each unroll is **hash-consing**.

The field's rule: *unroll, then dedupe*. Never enumerate traces.

---

## Second field: reaction networks

A metabolic network asks which **compounds** are reachable from a starting metabolite in `k` reactions.

Different pathways, same compound: the compound is counted once.

![w:720](diagrams/03-convergence.svg)

`[1][*6][*6]` and `[5][*6][oct]` both give 36.

---

## Information accounting

![w:760](diagrams/02-funnel.svg)

`820/78 = 10.51` paths per value. Path labels carry 9.68 bits; the state set needs 6.29.

---

## Order matters

```text
[*7] then [/3] :  100 -> 700 -> 233
[/3] then [*7] :  100 ->  33 -> 231
```

Floor division does not commute. The three-press words are genuinely ordered.

Dedup is still safe: it acts on **states**, not on the order of future presses.

---

## The algorithm

```text
S = {0}
repeat 3 times:
    S = S ∪ { t(v) : v in S, t in buttons }
sum S
```

Everything left is bookkeeping: build `T` by hand, check it, sum 78 numbers.

---

# Part III — How I solved it

---

## Depth 1

Only four distinct screens survive:

```text
0    (six buttons fix zero)
1    [1]
5    [0->5]
7    [7]
```

---

## Depth 2: the full 4 × 9 table

| v | oct | [7] | 0→5 | *7 | /3 | 1→9 | *6 | bk | [1] |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 7 | 5 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 17 | 1 | 7 | 0 | 9 | 6 | 0 | 11 |
| 5 | 5 | 57 | 5 | 35 | 1 | 5 | 30 | 0 | 51 |
| 7 | 7 | 77 | 7 | 49 | 2 | 7 | 42 | 0 | 71 |

`⌊7/3⌋ = 2` is the easily missed entry.

---

## Depth 2 gives 17 values, sum 470

```text
V(2) = {0, 1, 2, 5, 6, 7, 9, 11, 17, 30,
        35, 42, 49, 51, 57, 71, 77}
```

```text
sum V(2) = 470
```

---

## Depth 3: apply all nine buttons to all 17

153 evaluations. Record only values **new** at depth 3.

| Base | New values |
|---:|---|
| 2 | 27, 14, 12, 21 |
| 6 | 67, 36, 61 |
| 9 | 97, 63, 3, 54, 91 |
| 11 | 13, 117, 99, 66, 111 |
| 17 | 177, 119, 102, 171 |
| 30 | 307, 210, 10, 180, 301 |
| 35 | 43, 357, 245, 351 |
| 42 | 52, 427, 294, 252, 4, 421 |

---

## Depth 3, continued

| Base | New values |
|---:|---|
| 49 | 497, 343, 16, 491 |
| 51 | 517, 59, 306, 511 |
| 57 | 577, 399, 19, 342, 571 |
| 71 | 107, 717, 23, 79, 426, 711 |
| 77 | 115, 777, 539, 25, 462, 771 |
| **4 roots** | `0, 1, 5, 7` add nothing |

**61 new values.** The depth-1 states are already closed.

---

## The reachable set: 78 values

![w:780](diagrams/01-wavefront.svg)

`17 + 61 = 78`. Largest value `777 = [7][7][7]`.

---

## The sum

```text
sum V(2)              470
sum of 61 new      14,375
--------------------------
Part 1             14,845
```

The 61 new values contribute ten times as much as the 17 shallow ones.

---

## Group-sum cross-check

| Base | Sum | Base | Sum |
|---:|---:|---:|---:|
| 2 | 74 | 6 | 164 |
| 9 | 308 | 11 | 406 |
| 17 | 569 | 30 | 1,008 |
| 35 | 996 | 42 | 1,450 |
| 49 | 1,347 | 51 | 1,393 |
| 57 | 1,908 | 71 | 2,063 |
| 77 | 2,689 | **total** | **14,375** |

---

## Two more checks

- **Ascending sum** of all 78 values: same 14,375. The grouping is independent, so a missed value or a transposed digit breaks it.
- **Count identity**: 4 + 3 + 5 + 5 + 4 + 5 + 4 + 6 + 4 + 4 + 5 + 6 + 6 = 61, and `17 + 61 = 78`.
- **Example**: the statement's 22 numbers sum to exactly 4,268.

---

## Mistake 1: dropped `2`

The first union pass wrote `⌊7/3⌋ = 2` in the table but omitted `2` from the union.

`2` is real: `[7][/3]`. It is one of the 17 depth-2 values and the parent of `27, 14, 12, 21`.

Caught by re-reading the table against the union.

---

## Mistake 2: dropped `3`

First ascending sum: `14,372`. Group sum: `14,375`. Exactly **3** apart.

```text
3 = ⌊9/3⌋ = [9][/3]
```

The only new floor-division value of that size. The cross-check found it.

Same failure mode twice: small results of `/3` look boring while copying.

---

## Part 1

# 14,845

78 distinct values, summed once.

Submit it and Part 2 unlocks.

---

## Part 2

The downloaded statement contains **only Part 1**.

So there is no Part 2 claim to make yet: the second half unlocks on submission.

---

## Self-evaluation

| Parameter | Weight | Score |
|---|---:|---:|
| Correctness & verification | 25% | 8 |
| Creativity & reframing | 25% | 8 |
| Cross-disciplinary synthesis | 20% | 8 |
| Elegance & cleanliness | 20% | 9 |
| Insight & pedagogical value | 10% | 8 |
| **Overall** | | **8.2** |

---

## Disclosure

- No solver program, no BFS code, no re-run of a prior solution.
- `awk` used once, read-only, to sum and count the already-derived 78-value list.
- No web search, no answer lookup, no submission, no subagents.
- Part 1 is platform-pending; Part 2 does not exist in the downloaded statement.

---

## Takeaways

- **Paths are not states.** 820 words, 78 values, 10.5 paths per value.
- **Dedupe is a theorem**, not a trick: the screen value is the whole state.
- **BMC gives the shape**: unroll, then hash-cons.
- **Chemistry gives the intuition**: count compounds, not syntheses.
- Small floor-division results are exactly what a hand check drops.
