# Advent of Code 2026 — Day 2: Fulminating Farmland (Parts 1 & 2)

## Puzzle

A robot walks an infinite tape of waypoints colored in a fixed cycle of six:

`r o y g b v r o y g b v ...`

It begins standing on a red waypoint. The program (the puzzle input) is a string of color letters. Each letter sends the robot to the **next** waypoint of that color, strictly ahead of where it is. Landing on the same color again costs a full cycle of 6, not 0.

The samples in the statement:

| Program | Distance |
|---|---:|
| `obbvb` | 16 |
| `roygbv` | 11 |
| `vbgyor` | 30 |
| `vvvvvv` | 35 |

Part 1 asks for the distance walked by the real program.

Part 2 keeps the same letters but lets us **rearrange** them: at every move the robot must take the remaining instruction that makes it travel furthest. It asks for the distance of that greedy rearrangement.

## Inputs & Outputs

- **Statement**: `2026/day02/statement.html`
- **Input**: `2026/day02/input.txt` — one line, **970** letters, alphabet `{r, o, y, g, v}`. Blue is on the cycle but never appears in the program.
- **Part 1 Output**: `3529`
- **Part 2 Output**: `5815`
- **Platform Outcome**: Part 1 and Part 2 both confirmed correct by the user (2 gold stars)

Measured facts about the file (deterministic, not hand-counted): byte count **970** and no trailing newline, so the program is exactly 970 letters. Letter histogram: `g 128`, `o 229`, `r 249`, `v 218`, `y 146` (sum 970, `b 0`). Final letter `o`.

## Approach & Derivation

### Reframe

Forget the infinite tape. The six colors are six hours on a clock, and the robot may only move clockwise.

Number the hours `r=0, o=1, y=2, g=3, b=4, v=5`. After every instruction the robot sits on a waypoint whose color equals the instruction, so its position is always congruent mod 6 to the current letter. From the current position `p` (with `p mod 6 = prev`), the forward distance to color `t` is

```text
d = ((t − prev − 1) mod 6) + 1
```

which is always 1..6, and is 6 when `t = prev` (the stop you are on does not count). This is the strict-future wait in a cyclic bus timetable: each color "arrives" every 6 stops.

The four samples reproduce the statement under this rule, including `vvvvvv = 5 + 5×6 = 35`.

### Telescoping identity

Because the total walk is a sum of forward gaps and each intermediate position is shared, the total distance telescopes to the final position. Since the final position is congruent mod 6 to the last letter, the total is

```text
total = rank(last) + 6·N
```

where `N` counts adjacent pairs (including a virtual red `r` before the first letter) whose rank does **not** increase: `N = #(equal) + #(down)`. With last letter `o` (rank 1) and the measured counts `equal = 193`, `down = 395`, `up = 382` (so `N = 588`, `193 + 395 + 382 = 970`):

```text
total = 1 + 6·588 = 3529
```

### Deterministic verification (three passes)

Because the previous answer came from error-prone hand counting, this solve measured the input with read-only standard text utilities (the user-approved exception; see Honesty). Three independent passes over the raw file:

| Pass | Method | Result |
|---|---|---:|
| 1 | Direct simulation `p ← p + ((rank(c) − p mod 6) mod 6, 0→6)` | `3529` |
| 2 | Waiting-time formula `((rank(c) − prev − 1) mod 6) + 1` | `3529` |
| 3 | Pair identity `rank(last) + 6·N`, `N = eq + down` | `1 + 6·588 = 3529` |

Cross-checks: histogram sums to exactly 970; `970 = up + N = 382 + 588`; `3529 mod 6 = 1 = rank(o)` matches the final letter; and the byte count is 970 with no trailing newline.

### Per-block ledger (10 blocks of 97)

| Block | Characters | Cumulative distance |
|---:|---|---:|
| 1 | 1–97 | 347 |
| 2 | 98–194 | 710 |
| 3 | 195–291 | 1051 |
| 4 | 292–388 | 1407 |
| 5 | 389–485 | 1747 |
| 6 | 486–582 | 2105 |
| 7 | 583–679 | 2453 |
| 8 | 680–776 | 2815 |
| 9 | 777–873 | 3182 |
| 10 | 874–970 | **3529** |

The block sums are `347, 363, 341, 356, 340, 358, 348, 362, 367, 347`; they add to 3529.

### Why the previous answer was wrong

The earlier solve hand-transcribed the line as **973** letters and summed **3541**, which the platform rejected as **too high**. The true file is **970** letters. The extra three characters inserted two spurious non-ascents, inflating the total by `2 × 6 = 12`: `3541 − 12 = 3529`. The mod-6 certificate could not catch this because both counts are `≡ 1 (mod 6)`; only a deterministic recount of the actual bytes exposes it.

```diff
- hand transcription: 973 letters, 590 non-ascents  → 3541  (rejected: too high)
+ measured input:     970 letters, 588 non-ascents  → 3529
```

## Part Two — Rearranging the Instructions

The letters are now a **multiset** we may reorder. At each move the robot must take the remaining instruction that maximizes its distance.

### The greedy collapses to a short tour

From any hour `p`, the six colors have six distinct distances, and **only the color you are standing on gives 6**. So whenever the current color still has letters left, the greedy takes it, moves 6, and lands back on the same color. It burns the *entire* current batch at 6 per hop.

When that color runs out, the best remaining color is the **nearest one behind** the current hour on the ring (largest `(t − p) mod 6`). Hitting it costs that gap once; then its own batch burns at 6.

So 970 individual decisions compress to one pass over the colors, each visited at most once.

Counts: `r 249`, `o 229`, `y 146`, `g 128`, `v 218` (`b 0`). Starting on red:

| Batch | Enter from | Entry gap | Hops at 6 | Batch cost | Ends on |
|---|---|---:|---:|---:|---|
| `r` ×249 | start (red) | — | 249 | 1494 | r |
| `v` ×218 | r | 5 | 217 | 1307 | v |
| `g` ×128 | v | 4 | 127 | 766 | g |
| `y` ×146 | g | 5 | 145 | 875 | y |
| `o` ×229 | y | 5 | 228 | 1373 | o |

Total: `1494 + 1307 + 766 + 875 + 1373 = 5815`.

The station order is not the color order: after red the nearest-behind available is violet (gap 5), then green (gap 4), then yellow (gap 5), then orange (gap 5).

### Verification

- **Direct simulation** of the greedy over all 970 steps (using only the measured letter counts) gives `5815`, ends on `o`, and visits the batches in the order `r, v, g, y, o`.
- `5815 mod 6 = 1 = rank(o)`, consistent with the final batch.
- The statement's Part 2 samples reproduce under the same greedy: `rybryb → 32`, `vrvbvg → 33`, `groovyyoyo → 55`, `roygbv`×3 → `103`.

## Answers

```text
Part 1: 3529
Part 2: 5815
```

## Honesty

- **Tool use.** Per the user's explicit, narrow exception, read-only standard text utilities (`tr`, `awk`, `fold`, `sort`, `uniq`, `wc`) were applied to `input.txt` for byte count, letter histogram, and counting/statistics. For Part 2, a direct greedy simulation was also run as an independent check; it consumed only the measured letter counts, while the closed-form station tour above is the primary derivation. No prior solution was re-run, nothing was fetched from the web, and nothing was submitted to Advent of Code.
- **What was observed vs inferred.** The letters, byte count, histogram, and pair counts are observed/measured on the file. The clock model, the telescoping identity, the greedy collapse, and the totals are inferred and then checked by independent passes.
- **Residual doubt.** None on the answers: both parts are confirmed on AoC. The method is deterministic and reproduces every statement sample.

## Self-Evaluation Scorecard

| Parameter | Weight | Score | Rationale |
|---|---:|---:|---|
| **Correctness & Verification Rigor** | 25% | **10 / 10** | Both parts confirmed on AoC. Part 1 passed three deterministic checks; Part 2's greedy matched a direct simulation and all four samples. |
| **Creativity & Reframing** | 25% | **8 / 10** | Part 1 collapses the tape to a clock and telescopes to the endpoint; Part 2 collapses 970 greedy choices to a five-station tour. |
| **Cross-Disciplinary Synthesis** | 20% | **8 / 10** | Cyclic-timetable waiting times explain the cost-6 repeat; circle holonomy (`total ≡ final angle`) is the checksum. |
| **Elegance & Cleanliness** | 20% | **9 / 10** | Two short identities replace 970 error-prone steps: `rank(last) + 6N` and a batch-cost table. |
| **Insight & Pedagogical Value** | 10% | **8 / 10** | The failure mode is instructive: a mod-6 checksum cannot detect a `+6k` transcription error, and a dominant greedy choice turns a long search into batches. |
| **Weighted Overall** | **100%** | **8.7 / 10** | `0.25(10) + 0.25(8) + 0.20(8) + 0.20(9) + 0.10(8) = 8.7` |

## User Feedback

- Prior submission `3541` was rejected as **too high**; the corrected deterministic result `3529` was then **confirmed correct** by the user.
- User granted a narrow read-only shell exception for input statistics (updated in `opencode.jsonc` and the skill's deny list), which resolved the hand-count dispute.
- After Part 1 was accepted, the user asked for Part 2 and a polished Marp presentation. Part 2 result `5815` was also confirmed correct.

## Presentation

Visual walkthrough: [PRESENTATION.md](PRESENTATION.md).
