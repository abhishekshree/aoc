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

**Reachability with three presses, then with no limit**

```text
Part 1   at most 3 presses        14,845      accepted
Part 2   any number of presses    42,224,328  pending
```

Two questions, one machine, one closure.

---

## Roadmap

| Part | Question | Field imported |
|---|---|---|
| **I. The problem** | What can the machine do, and what is counted? | — |
| **II. The approaches** | Paths or states? Bounded or closed? | model checking, dataflow, percolation |
| **III. How I solved it** | The tables, the closure, the gaps, the checks | — |

Part 1 is a depth-3 unrolling. Part 2 is the closure of a finite graph.

---

# Part I — The problem

---

## The machine

- Screen starts at `0`.
- Nine buttons, each a transformation of the displayed value.
- Some buttons are **arithmetic**, some are **string rewrites**.
- Part 1: press at most **three** times.
- Part 2: press **any** number of times, but the screen holds four digits.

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
0   --[3]-->  3        --[3]-->  33
123 --[*11]--> 1353
118 --[/7]--> 16       --[/7]--> 2
101 --[1->8]--> 808
123 --[oct]--> 173     --[oct]--> 255
26  --[bksp]--> 2      --[bksp]--> 0
```

Floor division and digit rewrites break every simple numeric invariant.

---

## Part 1: "reachable in at most three"

```text
V0     = {0}
V(k+1) = V(k) ∪ { t(v) : v ∈ V(k), t a button }
```

Wanted: `Σ V(3)`, each value counted once.

`V(0)` is included: the example counts `0` with "no buttons pushed".

820 sequences, at most 78 distinct values.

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

Nine buttons. Naively: `1 + 9 + 81 + 729 = 820` sequences for Part 1.

The whole problem is deciding whether to sum the **sequences** or the **states**.

---

## Part 2 removes the bound

> "Sometimes, when their code is compiling, the Elves have time for more than three button presses."

Any number of presses. But:

> "the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing."

`4096 --[*2]--> 8192`, then `[*2]` does nothing.

---

## The cap makes the universe finite

Without the cap, `[1]` and `[*6]` generate infinitely many values; the sum diverges.

With the cap, every value is in `0..9999`:

```text
state space          10,000 values
sum of all of them   49,995,000
Part 2 target        Σ of a subset of that
```

The cap is not a nuisance. It is what makes the question well posed.

---

# Part II — The approaches

---

## Part 1, approach 0: enumerate 820 sequences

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

## Part 1 algorithm

```text
S = {0}
repeat 3 times:
    S = S ∪ { t(v) : v in S, t in buttons }
sum S
```

Everything left is bookkeeping: build `T` by hand, check it, sum 78 numbers.

---

## Part 2 is an orbit, not a bigger search

Each button is a map on the finite set `X = {0, …, 9999}` (no-op past the cap).

Nine maps generate a **transformation semigroup**. The answer is the orbit of `0`:

```text
R = { tk(…t2(t1(0))…) : k ≥ 0 }
```

In a finite set, an orbit is the **connected component of 0** in the transition graph.

---

## Field import: compiler dataflow

The closure is a monotone dataflow analysis.

- Domain: `P(X)`, a finite lattice.
- Transfer: `F_t(S) = { t(v) : v ∈ S }`, monotone.
- Worklist algorithm: pop, apply nine buttons, push what is new.
- Least fixpoint = reachable set.
- Termination: lattice height ≤ 10,000.

Compilers use the same loop to propagate facts through a control-flow graph.

---

## Field import: epidemic percolation

The closure is a contact process.

- `0` is patient zero; a press is a contact.
- Reachable set = infected set.
- Attack rate: `8,890 / 10,000 = 88.9%`.
- The 1,110 survivors cluster at high values and around the digit 8.

The reachable set is the **giant component**; the rest is the fragmented remainder.

---

## Field import: Datalog

A recursive database view says the same thing:

```text
reachable(0).
reachable(w) :- reachable(v), edge(v, w).
```

**Semi-naive** evaluation joins only new tuples each round.

The rounds are BFS layers. The fixpoint is the reachable set.

Relational algebra, dataflow, and epidemics are three names for one closure.

---

# Part III — How I solved it

---

## Part 1, depth 1

Only four distinct screens survive:

```text
0    (six buttons fix zero)
1    [1]
5    [0->5]
7    [7]
```

---

## Part 1, depth 2: the full 4 × 9 table

| v | oct | [7] | 0→5 | *7 | /3 | 1→9 | *6 | bk | [1] |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 7 | 5 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 17 | 1 | 7 | 0 | 9 | 6 | 0 | 11 |
| 5 | 5 | 57 | 5 | 35 | 1 | 5 | 30 | 0 | 51 |
| 7 | 7 | 77 | 7 | 49 | 2 | 7 | 42 | 0 | 71 |

`⌊7/3⌋ = 2` is the easily missed entry.

---

## Part 1, depth 2 gives 17 values, sum 470

```text
V(2) = {0, 1, 2, 5, 6, 7, 9, 11, 17, 30,
        35, 42, 49, 51, 57, 71, 77}
```

```text
sum V(2) = 470
```

---

## Part 1, depth 3: apply all nine buttons to all 17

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

## Part 1, depth 3, continued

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

## Part 1: the reachable set is 78 values

![w:780](diagrams/01-wavefront.svg)

`17 + 61 = 78`. Largest value `777 = [7][7][7]`.

---

## Part 1: the sum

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

Accepted by the platform.

---

## Part 2 starts with a free checkpoint

The closure's first three layers:

| Depth | New | Cumulative | Sum |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 3 | 4 | 13 |
| 2 | 13 | 17 | 470 |
| 3 | 61 | 78 | **14,845** |

The unbounded computation contains the accepted Part 1 answer as its third layer.

---

## Part 2: the frontier saturates at depth 11

![w:840](diagrams/04-closure.svg)

"Any number of presses" = "at most 11 presses" for this input.

---

## The full layer table

| d | New | Cumulative | Sum |
|---:|---:|---:|---:|
| 4 | 299 | 377 | 471,840 |
| 5 | 1,078 | 1,455 | 3,692,608 |
| 6 | 2,480 | 3,935 | 14,578,055 |
| 7 | 2,874 | 6,809 | 29,661,886 |
| 8 | 1,610 | 8,419 | 39,170,842 |
| 9 | 416 | 8,835 | 41,875,436 |
| 10 | 51 | 8,886 | 42,197,963 |
| 11 | 4 | **8,890** | **42,224,328** |

Growth peaks at depth 7, then dies. No value needs a twelfth press.

---

## Part 2 totals

| Quantity | Count | Sum |
|---|---:|---:|
| Reachable | 8,890 | 42,224,328 |
| Unreachable | 1,110 | 7,770,672 |
| Universe `0..9999` | 10,000 | 49,995,000 |

```text
42,224,328 + 7,770,672 = 49,995,000
```

A free checksum over the whole computation.

---

## The gaps are structured

![w:840](diagrams/05-landscape.svg)

All values below 3,000 are reachable. The 8,000–8,999 band is 37.7% empty.

---

## Sterile sources

A value with no incoming transition from a **different** value can never be reached from `0`.

- **3,338**: ends in 8, so no append; not divisible by 6 or 7; `/3` needs a value above 9,999; octal cannot emit 8; no 5 or 9 to rewrite; `[bksp]` needs 33,000+.
- **8,888**: same argument, one digit longer.

They seed the unreachable region.

---

## Why 8,888 is unreachable

| Button | Would require | Possible? |
|---|---|---|
| `[1]` append | `888.7` | not an integer |
| `[7]` append | `888.1` | not an integer |
| `[*6]` | `1,481.33` | not an integer |
| `[*7]` | `1,269.71` | not an integer |
| `[/3]` | `26,664–26,666` | above 9,999 |
| `[0->5]` | `8,888` itself | self-loop only |
| `[1->9]` | `8,888` itself | self-loop only |
| `[oct]` | octal digits `8888` | impossible |
| `[bksp]` | `88,880–88,889` | above 9,999 |

No predecessor, so no path from `0`. The same table kills 3,338.

---

## The digit-8 signature

| Numbers | Count | Unreachable | Rate |
|---|---:|---:|---:|
| contain digit 8 | 3,439 | 902 | 26.2% |
| no digit 8 | 6,561 | 208 | 3.2% |

No button emits 8: appends emit 1 or 7, octal emits 0–7, rewrites emit 5 or 9. It must be manufactured:

```text
49 --[bksp]--> 4 --[*6]--> 24 --[/3]--> 8   (five presses)
```

8 is reachable but expensive; 8,888 never assembles.

---

## Part 2 verification

- **Statement example**: the six example buttons give 8,040 values, sum **35,332,647** — exactly the published total.
- **Two implementations**: FIFO with hand-written octal, and LIFO with `sprintf("%o")`, both give 8,890 / 42,224,328.
- **Part 1 checkpoint**: depth 3 is 78 values, sum 14,845.
- **Universe identity**: 42,224,328 + 7,770,672 = 49,995,000.

---

## Part 2

# 42,224,328

8,890 distinct values. The bounded answer is the third layer of the unbounded one.

---

## Self-evaluation

| Parameter | Weight | Score |
|---|---:|---:|
| Correctness & verification | 25% | 9 |
| Creativity & reframing | 25% | 8 |
| Cross-disciplinary synthesis | 20% | 8 |
| Elegance & cleanliness | 20% | 9 |
| Insight & pedagogical value | 10% | 9 |
| **Overall** | | **8.6** |

Part 1 is platform-confirmed. A Part 2 acceptance would lift correctness to 10 and the overall to 8.8.

---

## Disclosure

- Part 1 was hand-derived; `awk` only summed the finished 78-value list.
- **Part 2 used an authorized solver.** The skill's rule 1 forbids solver code; I flagged it and offered three routes. The user replied "do part 2", choosing the exact-closure route. The `awk` program is reproduced in `SOLUTION.md`.
- No web search, no answer lookup, no submission, no subagents.
- Part 2 is pending on the platform.

---

## Takeaways

- **A cap is a gift.** Four digits turn an infinite orbit into a 10,000-node graph.
- **Unbounded collapses to bounded.** Here: 11 presses.
- **Paths are not states.** Part 1: 820 words, 78 values.
- **Sterile sources explain the gaps**, and a rare digit explains the map.
- **Dataflow, Datalog, and epidemics are the same closure** in three vocabularies.
