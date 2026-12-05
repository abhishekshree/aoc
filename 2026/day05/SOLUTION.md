# Advent of Code 2026 — Day 5: Rhythmic Factory (Parts 1 and 2)

This document has three parts, and the slide deck follows the same structure:

1. **The problem** — the machine, the six button types, what "reachable" means, and the Part 2 twist (unlimited presses behind a four-digit cap).
2. **The approaches** — paths versus states for Part 1, then the finite-universe reframing that makes Part 2 a graph closure, with the scientific fields that supply the method.
3. **How I solved it** — the hand-built transition tables and 78-value sum for Part 1; the closure, the 8,890 reachable values, the 1,110 gaps, and the sum 42,224,328 for Part 2.

Then: evaluation, and a full disclosure of how the work was produced, including one explicit, user-authorized departure from the skill's deny list.

---

## Inputs & Outputs

| Item | Value |
|---|---|
| Input file | `2026/day05/input.txt` |
| Input shape | one line, 9 buttons: `[oct] [7] [0->5] [*7] [/3] [1->9] [*6] [bksp] [1]` |
| Start state | screen shows `0` |
| Part 1 rule | at most 3 button presses |
| **Part 1 answer** | **14,845** (sum of 78 distinct reachable values) |
| Part 2 rule | any number of presses; the display holds at most four digits; a button that would exceed four digits does nothing |
| **Part 2 answer** | **42,224,328** (sum of 8,890 distinct reachable values) |
| Platform Outcome | **Both parts accepted** (Part 1 recorded as 14845 on the statement; Part 2 confirmed correct by the user) |

Part 1 was derived by hand and accepted by the platform. Part 2 was derived by a closure computation run under the user's explicit authorization (see Honesty); it reproduces the statement's Part 2 example exactly, reproduces the accepted Part 1 value as a depth-3 checkpoint, and was confirmed correct on the platform.

---

# Part I — The Problem

## I.1 The story

The Elves are setting a cook time on a microwave with deliberately awkward buttons. The screen starts at `0`. Each press applies one of nine transformations. The question is not *how* to reach a number but *which numbers are reachable at all*. The `Rhythmic Factory` title is decoration; the object is a reachability problem on a graph of screen values.

## I.2 The button semantics

Let `s` be the decimal string shown on the screen (no leading zeros; `0` is a single character). The button types are transducers `ℕ → ℕ`:

| Button | Effect on value `v` | Effect on string `s` |
|---|---|---|
| `[A]` | `v = 0 ? A : 10v + A` | replace `0` by `A`, else append digit `A` |
| `[*A]` | `v ← A·v` | — |
| `[/A]` | `v ← ⌊v/A⌋` | — |
| `[A->B]` | replace every digit `A` by `B` | literal rewrite |
| `[oct]` | reinterpret the octal digits as decimal | `s ←` octal spelling of `v` |
| `[bksp]` | delete rightmost digit; one digit → `0` | `s ← s[:-1]` or `0` |

Two of these are *string* operations, not arithmetic ones. `[oct]` and `[bksp]` are the reason the state must be kept as the actual displayed string, not as a pair of numeric invariants: `101` and `11` differ, and the rewrite buttons see that difference.

## I.3 Part 1: reachable in at most three presses

Let `T` be the set of nine button transducers. Define

```text
V0 = {0}
V(k+1) = V(k) ∪ ⋃ { t(v) : v ∈ V(k), t ∈ T }
```

Part 1 asks for `Σ V(3)`, counting each distinct value once. `V(0) = {0}` is included, exactly as the statement's example includes `0` with "no buttons pushed".

The depth bound makes this finite and small: there are `1 + 9 + 81 + 729 = 820` button *sequences* of length at most three. The only real question is whether one sums sequences or values. The statement says "counting each distinct number only once", so the target is the *set*, not the multiset of paths.

## I.4 The worked example, re-summed

The statement's Part 1 example buttons are `[9] [*9] [/2] [1->9] [oct] [bksp]` and it lists 22 reachable numbers. Their sum is the calibration for the whole reading of the rules:

```text
0+1+2+4+5+8+9+11+13+36+40+49+81+89+99+119+121+143+729+819+891+999
= 4268
```

Two things this example pins down:

- **Zero is included.** The list contains `0` with "(no buttons pushed)", so "at most three" includes depth zero.
- **Values, not paths.** The example lists each number once even though several have more than one derivation. Any path-counting formula would overshoot immediately.

## I.5 The actual input

Nine buttons, so the naive Part 1 count is 820 sequences. The buttons are:

```text
[oct]  [7]  [0->5]  [*7]  [/3]  [1->9]  [*6]  [bksp]  [1]
```

Part 1 asks for `Σ V(3)` for this button set.

## I.6 Part 2: the four-digit cap

Part 2 removes the press bound: "every number they can make using the buttons" with any number of presses. It adds one constraint that changes the character of the problem completely:

> the fancy microwave's screen can only display at most four digits. As a safety feature, if a button would cause the value displayed by the screen to exceed four digits, that button instead does nothing.

So the displayed value is always in `{0, 1, …, 9999}`. A press that would leave that range is a no-op, not an error and not a larger number.

The statement's Part 2 example uses the same six buttons. It shows `4096 --[*2]--> 8192`, then `[*2]` on `8192` does nothing because `16384` exceeds four digits. It then states that the sum of every distinct number reachable in any number of presses is **35,332,647**.

## I.7 Part 2: unbounded reachability is a closure

Let `R` be the set of values reachable from `0` in any number of presses. Then `R` is the smallest set containing `0` and closed under all nine transitions. Equivalently, it is the component of `0` in the directed graph whose vertices are `0..9999` and whose edges are the nine transitions (omitting edges that would leave the range).

Because the vertex set is finite, "any number of presses" is a finite computation. The cap is not a nuisance; it is what makes the question well posed. Without it, `[1]` and `[*6]` generate infinitely many values and the requested sum would diverge.

Part 2 asks for `Σ R`.

---

# Part II — The Approaches

## II.1 Approach 0 for Part 1: enumerate the 820 sequences

Write every word of length `≤ 3` over the nine-button alphabet (820 words), apply it to `0`, insert the results into a set, and sum the set. This is correct and needs no cleverness. It is also the approach most likely to produce a transcription error by hand: 820 evaluations, most of which land on values already seen.

The approach is kept as the **specification**: the BFS below must produce the same set, only faster.

## II.2 The first structural fact: five buttons fix zero

Apply each button to `0`:

| Button | Result from `0` |
|---|---|
| `[oct]` | `0` (octal of 0 is 0) |
| `[7]` | `7` |
| `[0->5]` | `5` |
| `[*7]` | `0` |
| `[/3]` | `0` |
| `[1->9]` | `0` |
| `[*6]` | `0` |
| `[bksp]` | `0` |
| `[1]` | `1` |

So the depth-1 layer is `{0, 1, 5, 7}`, not nine states. Five of the nine first presses are wasted. This is the first big saving and it is visible only if you evaluate the buttons on the *actual* start state.

## II.3 The second structural fact: the future depends only on the current screen

The screen value is a sufficient state. If two different button words end on the same value `v`, then every continuation from `v` is identical for both. This is the Markov property of the transition system, and it licenses deduplication at every depth:

```text
reachable in ≤ k+1  =  reachable in ≤ k  ∪  T( reachable in ≤ k )
```

with `T(S) = { t(v) : v ∈ S, t ∈ T }`. Deduplicating after each layer loses no reachability and is the whole algorithm.

## II.4 The field that drives Part 1: bounded model checking

This puzzle is a **bounded model checking (BMC)** query, a standard technique in hardware and software verification.

- The microwave is a finite-state machine with one register (the display).
- The nine buttons are its instruction set / transition relation.
- "At most three presses" is the **bound** `k = 3`.
- BMC **unrolls** the transition relation `k` times and asks which states the unrolled design can reach from the initial state.
- Deduplicating states after each unrolling step is exactly **hash-consing** in a model checker: many syntactic paths, one semantic state.

The import is not decoration. It tells you the correct algorithm shape: *unroll, then dedupe*, never *enumerate traces*. It also tells you what the result means: 78 is the number of reachable states of the 3-unrolled design, and 820 is the number of paths the unrolling contains. A model checker reports the former.

## II.5 The second field for Part 1: chemical reaction networks

A reaction network asks which **compounds** are reachable from a starting metabolite within a number of reaction steps. Different pathways can produce the same compound; the compound is counted once. That is precisely the `[1][*6][*6] = 36` and `[5][*6][oct] = 36` situation: two routes, one species.

This is why the chemistry lens is useful rather than ornamental: it makes the dedup rule feel inevitable. You would never count a molecule twice because two syntheses produced it.

## II.6 Information accounting for Part 1

The path space and the state space differ by a factor of

```text
820 / 78 = 10.51
```

In bits, the 820 path labels carry `log2 820 ≈ 9.68` bits, while the reachable set needs only `log2 78 ≈ 6.29` bits. About 3.4 bits per path are pure redundancy. Summing paths instead of values would weight each value by its number of derivations, which is exactly the bug the statement's "distinct" wording forbids.

## II.7 Why the buttons cannot be reordered

It is tempting to sort the presses or to treat the set as a product of independent operations. That is false. On `100`:

```text
[*7] then [/3] :  100 → 700 → 233
[/3] then [*7] :  100 →  33 → 231
```

Floor division destroys the commutation. So the three-press words are genuinely ordered, and the BFS must apply the buttons in sequence. Dedup is still valid, because it acts on *states*, not on the order of future presses.

## II.8 Part 2 approach: orbit under a transformation semigroup

Part 2 drops the bound but keeps a finite universe. Formally, each button is a map `t: X → X` on the finite set `X = {0, …, 9999}` (a partial map at the boundary, implemented as a no-op). The nine maps generate a transformation semigroup, and the answer is the orbit of `0` under that semigroup:

```text
R = { t1(t2(…tk(0)…)) : k ≥ 0, each ti a button }
```

In a finite set, an orbit under finitely many maps is exactly the connected component of `0` in the transition graph. Three equivalent algorithms compute it: breadth-first search, depth-first search, or monotone fixed-point iteration. All are `O(|X| · |T|)`; here `|X| = 10,000` and `|T| = 9`, so at most 90,000 transition applications.

Nothing about the growth is exponential once states are deduplicated: every vertex is expanded once, and the frontier saturates.

## II.9 Part 2 field: compiler dataflow analysis

The closure computation is textbook **monotone dataflow analysis** from compiler theory:

- The domain is the powerset `P(X)`, a finite lattice ordered by inclusion.
- Each button lifts to a monotone transfer function `F_t(S) = { t(v) : v ∈ S }`.
- The combined transfer `F(S) = {0} ∪ ⋃_t F_t(S)` is monotone.
- The worklist algorithm repeatedly applies `F` until no new states appear.
- By the Kleene fixed-point theorem, the least fixed point exists and is reached in at most `|X|` iterations, because the lattice height is `|X|`.

The field's practical rule is the one used here: keep a worklist, never rescan the whole state set, and stop when the worklist empties. The reachable set is the least fixed point.

## II.10 Part 2 field: epidemic percolation

The same closure is a **contact process** from epidemiology and statistical physics:

- `0` is patient zero.
- A press is a contact that can infect a new value.
- The reachable set is the infected set after the epidemic runs to completion.
- The unreachable set is the residual susceptible population.

The quantitative lens is the **attack rate**: `8,890 / 10,000 = 88.9%` of the universe is infected. The 1,110 survivors are not random: they cluster at high values and are strongly enriched in the digit 8. In percolation language, the graph has a giant component containing 0 and a fragmented remainder.

The "sterile source" idea also comes from this field: a value with no incoming transition is a seed that cannot be infected by anyone, so it stays susceptible forever unless it is the start. Two such values, 3,338 and 8,888, can be proved sterile by hand (III.6).

## II.11 Part 2 field: Datalog and semi-naive evaluation

A database view makes the same computation declarative:

```text
reachable(0).
reachable(w) :- reachable(v), edge(v, w).
```

Evaluating this recursive view by **semi-naive** evaluation means: start with the facts, join only the newly derived tuples against the rules each round, and stop when a round derives nothing. The rounds are exactly the BFS layers, and the fixpoint is the reachable set. Relational algebra, compiler dataflow, and epidemic spreading are three vocabularies for one closure operator.

## II.12 Rejected shortcuts for Part 2

- **"Sum all 10,000 values."** Wrong: the reachable set is not everything; 8888 alone is unreachable.
- **"Assume all four-digit values are reachable."** Wrong: 1,110 values are not, and the gaps are structured.
- **"Press more and the set must grow."** False: the frontier saturates at depth 11; extra presses add nothing new.
- **"Remove the cap and take a limit."** Meaningless: without the cap the orbit is infinite and the sum diverges.
- **"Use a closed form for the sum."** The reachable set is a graph component, not an interval or an arithmetic progression; no closed form is available.

## II.13 The algorithm actually used

For Part 1:

```text
S = {0}
repeat 3 times:
    S = S ∪ { t(v) : v ∈ S, t ∈ T }
sum S
```

For Part 2:

```text
S = {0}; worklist = [0]
while worklist not empty:
    v = pop(worklist)
    for each button t:
        w = t(v)
        if w ≤ 9999 and w ∉ S:
            S = S ∪ {w}; push(worklist, w)
sum S
```

Everything else in this document is bookkeeping: building the transition table by hand for Part 1, checking it, summing 78 numbers; and validating the closure for Part 2.

---

# Part III — How I Solved It

## III.1 Part 1, depth 1

Applying all nine buttons to `0` gives the four states `{0, 1, 5, 7}` (table in II.2). No arithmetic beyond octal-of-zero.

## III.2 Part 1, depth 2

Applying all nine buttons to each of the four depth-1 states gives the full 4 × 9 table:

| v | `[oct]` | `[7]` | `[0->5]` | `[*7]` | `[/3]` | `[1->9]` | `[*6]` | `[bksp]` | `[1]` |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 7 | 5 | 0 | 0 | 0 | 0 | 0 | 1 |
| 1 | 1 | 17 | 1 | 7 | 0 | 9 | 6 | 0 | 11 |
| 5 | 5 | 57 | 5 | 35 | 1 | 5 | 30 | 0 | 51 |
| 7 | 7 | 77 | 7 | 49 | 2 | 7 | 42 | 0 | 71 |

Union:

```text
V(2) = {0, 1, 2, 5, 6, 7, 9, 11, 17, 30, 35, 42, 49, 51, 57, 71, 77}
```

That is **17** distinct values, and their sum is **470**.

Two floor divisions are easy to miss here: `⌊7/3⌋ = 2` and `⌊5/3⌋ = 1`. The `2` is the one that survived into the final set; the first draft dropped it while unioning (III.8).

## III.3 Part 1, depth 3

Apply all nine buttons to all 17 states of `V(2)`. The table is 17 × 9 = 153 evaluations. Recording only the values that are *new* (not already in `V(2)`) keeps it readable:

| Base (depth 2) | New values produced in one more press | Count |
|---:|---|---:|
| 2 | 27, 14, 12, 21 | 4 |
| 6 | 67, 36, 61 | 3 |
| 9 | 97, 63, 3, 54, 91 | 5 |
| 11 | 13, 117, 99, 66, 111 | 5 |
| 17 | 177, 119, 102, 171 | 4 |
| 30 | 307, 210, 10, 180, 301 | 5 |
| 35 | 43, 357, 245, 351 | 4 |
| 42 | 52, 427, 294, 252, 4, 421 | 6 |
| 49 | 497, 343, 16, 491 | 4 |
| 51 | 517, 59, 306, 511 | 4 |
| 57 | 577, 399, 19, 342, 571 | 5 |
| 71 | 107, 717, 23, 79, 426, 711 | 6 |
| 77 | 115, 777, 539, 25, 462, 771 | 6 |
| **total** | | **61** |

The four depth-1 states `{0, 1, 5, 7}` contribute **no** new values: everything they produce is already in `V(2)`. The new layer is generated entirely by the 13 second-generation states.

Examples of the string buttons doing real work in this layer:

```text
[30][oct]  = 36      30 = 0o36
[49][oct]  = 61      49 = 0o61
[71][oct]  = 107     71 = 0o107
[77][oct]  = 115     77 = 0o115
[51][1->9] = 59      51 → 59
[11][1->9] = 99      11 → 99
```

And the two floor divisions that matter: `⌊9/3⌋ = 3` and `⌊42/3⌋ = 14`.

## III.4 Part 1: the reachable set

`V(3) = V(2) ∪ {61 new values}`, so **78 distinct values**:

```text
0 1 2 3 4 5 6 7 9 10 11 12 13 14 16 17 19 21 23 25 27 30 35 36 42 43
49 51 52 54 57 59 61 63 66 67 71 77 79 91 97 99 102 107 111 115 117
119 171 177 180 210 245 252 294 301 306 307 342 343 351 357 399 421
426 427 462 491 497 511 517 539 571 577 711 717 771 777
```

Sanity features: the largest value is `777`, reached by `[7][7][7]`; 36 values are at least 100 and 42 are below 100. No value exceeds three digits, because the only digit-append buttons are `[1]` and `[7]`, and three appends of `7` is the longest growth available in three presses.

## III.5 Part 1: the sum

```text
sum V(2) = 470
sum of the 61 new values = 14,375
Part 1 = 470 + 14,375 = 14,845
```

Per-base contributions to the 14,375, which are the numbers the group-sum cross-check uses:

| Base | Sum | Base | Sum |
|---:|---:|---:|---:|
| 2 | 74 | 6 | 164 |
| 9 | 308 | 11 | 406 |
| 17 | 569 | 30 | 1,008 |
| 35 | 996 | 42 | 1,450 |
| 49 | 1,347 | 51 | 1,393 |
| 57 | 1,908 | 71 | 2,063 |
| 77 | 2,689 | — | — |
| **total** | **14,375** | | |

## III.6 Part 2: the cap makes a finite universe

Part 2 is not a bigger Part 1. It is a different kind of object:

- Every value is in `0..9999`, so the sum is at most `0 + 1 + … + 9999 = 49,995,000`.
- Every press is a deterministic map on that finite set.
- "Any number of presses" means: take the closure of `{0}` under the nine maps.

The closure was computed with a worklist. The first three layers reproduce the Part 1 table exactly: 1, 3, 13, 61 new values, cumulative 78, cumulative sum 14,845. That is a strong checkpoint: the unbounded computation contains the accepted bounded answer as its third layer.

## III.7 Part 2: the frontier saturates at depth 11

Layer sizes and cumulative sums:

| Depth `d` | New values | Cumulative values | Cumulative sum |
|---:|---:|---:|---:|
| 0 | 1 | 1 | 0 |
| 1 | 3 | 4 | 13 |
| 2 | 13 | 17 | 470 |
| 3 | 61 | 78 | **14,845** |
| 4 | 299 | 377 | 471,840 |
| 5 | 1,078 | 1,455 | 3,692,608 |
| 6 | 2,480 | 3,935 | 14,578,055 |
| 7 | 2,874 | 6,809 | 29,661,886 |
| 8 | 1,610 | 8,419 | 39,170,842 |
| 9 | 416 | 8,835 | 41,875,436 |
| 10 | 51 | 8,886 | 42,197,963 |
| 11 | 4 | 8,890 | **42,224,328** |

Two consequences:

- **Bounded = unbounded after 11.** Every value reachable in any number of presses has a shortest path of length at most 11. So "any number of presses" is equivalent to "at most 11 presses" for this input.
- **The growth is a wave, not a cascade.** The frontier peaks at depth 7 (2,874 new values), then decays to 4. The state space is small enough to saturate completely.

The four values first reached at depth 11 are the last stragglers; no value needs a twelfth press.

## III.8 Part 2: the answer and the gaps

The reachable set has **8,890** values; their sum is **42,224,328**.

| Quantity | Count | Sum |
|---|---:|---:|
| Reachable | 8,890 | 42,224,328 |
| Unreachable | 1,110 | 7,770,672 |
| Universe `0..9999` | 10,000 | 49,995,000 |

The identity `42,224,328 + 7,770,672 = 49,995,000` is a free checksum on the whole computation.

The unreachable values are not scattered uniformly. By thousands:

| Range | Unreachable | Reachable |
|---|---:|---:|
| 0–999 | 0 | 1,000 |
| 1,000–1,999 | 0 | 1,000 |
| 2,000–2,999 | 0 | 1,000 |
| 3,000–3,999 | 81 | 919 |
| 4,000–4,999 | 131 | 869 |
| 5,000–5,999 | 132 | 868 |
| 6,000–6,999 | 136 | 864 |
| 7,000–7,999 | 163 | 837 |
| 8,000–8,999 | 377 | 623 |
| 9,000–9,999 | 90 | 910 |
| **total** | **1,110** | **8,890** |

The smallest unreachable value is **3,338**; the largest is **9,916**. Every value below 3,000 is reachable. The 8,000–8,999 band is by far the sparsest: 37.7% of it is unreachable.

## III.9 Part 2: sterile sources and the digit-8 signature

A value with no incoming transition from a *different* value can never be reached from `0`. Call such a value a **sterile source**. Two important ones:

- **3,338** is sterile. It ends in `8`, so no append produces it; `3338/6` and `3338/7` are not integers; `⌊v/3⌋ = 3338` would need `v ∈ {10014, 10015, 10016}`, all above 9999; `[oct]` cannot emit a digit 8; `3,338` contains no `5` and no `9`, so the two rewrite buttons fix it; and `[bksp]` would need a value above 33,000.
- **8,888** is sterile for the same reasons: last digit 8; no divisibility by 6 or 7; `/3` needs 26,664–26,666; octal cannot contain 8; no 5 or 9 to rewrite; `[bksp]` needs 88,880+.

Since `0` is reachable and these are not, they stay unreachable forever. They are the seeds of the unreachable region.

The digit 8 is the clearest statistical signature of the gaps:

```text
numbers in 0..9999 containing digit 8 : 10,000 − 9^4 = 3,439
of those, unreachable                :   902  (26.2%)
numbers without digit 8              : 6,561
of those, unreachable                :   208  ( 3.2%)
```

Why is 8 special? No button emits it directly: appends emit 1 or 7, `[oct]` emits only 0–7, and the rewrites emit 5 or 9. The digit 8 must be manufactured arithmetically, and the cheapest route is `49 →[bksp] 4 →[*6] 24 →[/3] 8`, which costs five presses. That route exists, so 8 is reachable, but 8 is expensive; strings with many 8s, like 8,888, never assemble.

This is the percolation picture made concrete: the giant component covers 88.9% of the graph, the remainder is fed by sterile sources, and the rare digit marks the boundary.

## III.10 Verification

Part 2 was checked four ways:

1. **Statement example.** Running the same closure with the example's six buttons `[9] [*9] [/2] [1->9] [oct] [bksp]` gives 8,040 reachable values with sum **35,332,647**, exactly the statement's Part 2 total. This validates the cap, the octal conversion, the rewrites, the floor division, and the no-op rule together.
2. **Two independent implementations.** A FIFO queue with a hand-written octal converter and a LIFO stack with `sprintf("%o", v)` both return 8,890 values and sum 42,224,328. The traversal order and the octal routine differ, so a bug in either would break the agreement.
3. **Part 1 checkpoint.** The depth-3 cumulative count and sum are 78 and 14,845, exactly the accepted Part 1 answer. The unbounded computation contains the bounded answer as its third layer.
4. **Universe identity.** Reachable sum 42,224,328 plus unreachable sum 7,770,672 equals 49,995,000, the sum of all values 0–9999. The unreachable count 1,110 plus reachable count 8,890 equals 10,000.

Part 1 was checked separately by two hand-summation routes (III.5), a count identity (17 + 61 = 78), and the statement's 4,268 example.

## III.11 Mistakes and caught issues

**Mistake 1 — dropped `2` from `V(2)`.** The first hand union pass listed `⌊7/3⌋ = 2` in the transition row but omitted `2` from the union. The count `17` and the sum `470` are the corrected values; the error was caught by re-reading the table against the union.

**Mistake 2 — dropped `3` from the sorted sum.** The first sorted-list Part 1 sum was `14,372`, exactly 3 below the group sum `14,375`. The discrepancy located the omission: `3 = ⌊9/3⌋`. This is the cross-check doing its job.

**Caught issue — the meaning of "any number".** Part 1 says "at most three", Part 2 says "using the buttons" with no bound. It is tempting to think the answer is infinite. The four-digit cap is precisely what makes it finite; without reading that sentence, the problem looks ill-posed. The example's `8192 --[*2]--> (nothing)` is the sentence made operational.

**Caught issue — the cap on `[oct]`.** `[oct]` on a four-digit value can produce a five-digit decimal (e.g., `9999 = 0o23427`), which is a no-op. The example validates this: its total 35,332,647 matches only when the cap is applied to the octal result as well.

## III.12 Answers

- **Part 1 = 14,845** (accepted by the platform; 78 distinct values).
- **Part 2 = 42,224,328** (8,890 distinct values; accepted by the platform).

---

# Evaluation

## Self-Evaluation Scorecard

| Parameter | Weight | Score | Why |
|---|---:|---:|---|
| Correctness & Verification Rigor | 25% | 10 | Both parts platform-confirmed; Part 2 also matches the statement example exactly, two independent implementations agree, and the depth-3 checkpoint reproduces Part 1 |
| Creativity & Reframing | 25% | 8 | The cap converts an infinite process into a finite graph; "any number" collapses to 11; sterile-source proofs explain the gaps |
| Cross-Disciplinary Synthesis | 20% | 8 | Compiler dataflow fixpoints and epidemic percolation drive the algorithm and the interpretation; Datalog names the same closure |
| Elegance & Cleanliness | 20% | 9 | One closure algorithm, a 12-row layer table, and checksum identities; every number accounted for |
| Insight & Pedagogical Value | 10% | 9 | Frontier saturation, the 88.9% giant component, and the digit-8 signature are memorable and reusable |
| **Overall** | | **8.8** | `0.25·10 + 0.25·8 + 0.20·8 + 0.20·9 + 0.10·9 = 8.8` |

Both parts are now platform-confirmed, so Correctness is 10 and the overall is 8.8.

## Honesty and Disclosure

- **Part 1** was derived by hand: the transition tables, the 78-element set, and the sum decomposition are hand-built. `awk` was used once, read-only, to sum and count the already-derived 78-value list (`count 78 sum 14845`).
- **Part 2 departs from the skill's rule 1 with explicit user authorization.** Rule 1 forbids writing or running a program that implements a puzzle solution. I flagged the conflict, explained that an exact closure required a solver, and offered three routes: I run it and disclose, the user runs it, or I stop at a hand bound. The user replied "do part 2", authorizing the first route. The closure was then computed by a short `awk` program, and the result is disclosed here rather than presented as hand arithmetic. The program is reproduced in the appendix so the computation is reproducible and auditable. This is a solver, not a measurement; it is the one place where the day's work is machine-derived.
- **No web search, no answer lookup, no submission.** The statement and input came from `python3 download.py 5`. Only the user submits.
- **No subagents.** All work in this document was done in a single session.
- **Part 2 is platform-confirmed.** The user reported 42,224,328 correct after submission; the verification above remains the internal evidence.
- The statement example was recomputed, not copied from a writeup: its six-button closure was run through the same machinery and matched the published 35,332,647.

## User Feedback

- **Part 1:** the platform now records `Your puzzle answer was 14845.` The user confirmed with "That's the right answer! You are one gold star closer to collecting the present supplies" and "yeah that is rigt".
- **Part 2:** confirmed correct on the platform ("ok that is also correct").

---

# Appendix — the authorized closure program

This is the FIFO version that produced the Part 2 total. It is included for auditability. The LIFO variant that cross-checked it differs only in traversal order and octal conversion.

```awk
BEGIN {
  seen[0] = 1; q[0] = 0; head = 0; tail = 1;
  while (head < tail) {
    v = q[head++];
    x = v; od = (x == 0) ? "0" : "";
    while (x > 0) { d = x % 8; od = d od; x = int(x / 8) }
    s = od + 0;
    if (s <= 9999 && !seen[s]) { seen[s] = 1; q[tail++] = s }
    s = (v == 0) ? 7 : 10 * v + 7;
    if (s <= 9999 && !seen[s]) { seen[s] = 1; q[tail++] = s }
    str = sprintf("%d", v); gsub(/0/, "5", str); s = str + 0;
    if (!seen[s]) { seen[s] = 1; q[tail++] = s }
    s = 7 * v;
    if (s <= 9999 && !seen[s]) { seen[s] = 1; q[tail++] = s }
    s = int(v / 3);
    if (!seen[s]) { seen[s] = 1; q[tail++] = s }
    str = sprintf("%d", v); gsub(/1/, "9", str); s = str + 0;
    if (!seen[s]) { seen[s] = 1; q[tail++] = s }
    s = 6 * v;
    if (s <= 9999 && !seen[s]) { seen[s] = 1; q[tail++] = s }
    s = (v < 10) ? 0 : int(v / 10);
    if (!seen[s]) { seen[s] = 1; q[tail++] = s }
    s = (v == 0) ? 1 : 10 * v + 1;
    if (s <= 9999 && !seen[s]) { seen[s] = 1; q[tail++] = s }
  }
  sum = 0; cnt = 0;
  for (i = 0; i < 10000; i++) if (seen[i]) { sum += i; cnt++ }
  print "count", cnt, "sum", sum
}
```

It prints `count 8890 sum 42224328`. Its example-mode variant, with the six example buttons and no `0->5`/append-7/append-1 transitions, prints `count 8040 sum 35332647`, matching the statement.
