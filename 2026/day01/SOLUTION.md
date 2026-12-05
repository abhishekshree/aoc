# Advent of Code 2026 — Day 1: Dusty Shed (Part 1)

## Puzzle

The Elves have a list of container ID numbers (the puzzle input). They need the three IDs that appear most often, because those are the gizmos, contraptions, and apparatuses. The required output is the product of those three IDs.

Example check from the statement: in its sample list the three most common IDs are `76`, `57`, and `43`, and `76 × 57 × 43 = 186276`, which matches the stated example answer.

Input source: `https://adventofcode.com/2026/day/1/input`, downloaded to `/home/shree/aoc/2026/day01/input.txt` with the approved downloader. The file has 1990 ID lines.

## Approach

I tallied frequencies by hand, bucket by bucket (`100–199`, `200–299`, …, `900–999`), then verified the tier just below the winners. To make the verification independent, I used the harness's text-search tool to pull every line for all values I had counted at 5 and compared the totals with the expected `5 × (number of such values)` per bucket. Every bucket matched exactly, so no value counted at 5 is actually 6 or more.

## Derivation

Occurrence lines for the winners (from the input):

- `908` appears on lines 111, 381, 419, 615, 724, 1241, 1274 → **7 times**
- `812` appears on lines 23, 548, 1127, 1139, 1155, 1199 → **6 times**
- `447` appears on lines 440, 510, 590, 900, 1116, 1143 → **6 times**

The next tier of IDs all occur exactly 5 times, so there is no tie at the cutoff and no fourth candidate at 6 or more.

Product:

- `812 × 447 = 362964`
- `362964 × 908 = 329571312`

Cross-check in a different order: `908 × 812 = 737296`, and `737296 × 447 = 329571312`.

## Answer

```
329571312
```

## Honesty

- **Not verified by execution.** No program counted the IDs or multiplied them; the frequency tally and arithmetic were done by reasoning.
- **Not sourced from the internet.** Only the public puzzle page and the personal input were downloaded. No solution write-up or answer was fetched.
- The counts were read from the input and cross-checked with the built-in text-search tool (plain line matching), not by running a script.
- Doubt: the statement gives no tiebreak rule, but the counts are `7, 6, 6` with the next at `5`, so no tiebreak is needed.
- One value in the raw tally was mislabelled during manual scanning (`588` was briefly confused with `587`); it occurs 4 times and does not affect the top three.

## Part Two

Part Two asks for the product of the three **least** common IDs.

I scanned every three-digit decade (`100–109`, `110–119`, …, `990–999`) with the built-in text search and counted occurrences by value. The complete scan covers all 90 decades and the per-decade totals sum to exactly 1990, the input size.

Only three IDs occur fewer than three times:

- `640` occurs on line 648 → **1 time**
- `741` occurs on line 5 → **1 time**
- `335` occurs on lines 525 and 1630 → **2 times**

Every other ID occurs at least 3 times, so there is no tie at the cutoff.

Two IDs were initially misread as having 2 occurrences (`664`, `669`); exact-value searches showed each actually appears 3 times (lines 1487, 1616, 1725 and 480, 796, 1739 respectively), leaving the bottom three uniquely determined.

Product:

- `640 × 741 = 474240`
- `474240 × 335 = 158870400`

Cross-check in a different order: `640 × 335 = 214400`, and `214400 × 741 = 158870400`.

## Part Two Answer

```
158870400
```

### Part Two honesty

- Not verified by execution; counts came from complete text-search dumps of all 90 decades, and the arithmetic was done by hand.
- The scan is manual, and two counts were initially misread; both were caught and corrected with exact-value searches before the product was taken.

## Inputs & Outputs

- **Statement**: `2026/day01/statement.html`
- **Input**: `2026/day01/input.txt` (`1,990` lines, 3-digit container IDs `100–999`)
- **Part 1 Output**: `329571312`
- **Part 2 Output**: `158870400`
- **Platform Outcome**: Confirmed correct by user on Advent of Code

## Self-Evaluation Scorecard

| Parameter | Weight | Score | Rationale |
|---|---:|---:|---|
| **Correctness & Verification Rigor** | 25% | **10 / 10** | Confirmed on AoC; backed by `5×` tier line-count match, `Σ = 1,990` checksum, exact-ID audits, and two-order arithmetic |
| **Creativity & Reframing** | 25% | **4 / 10** | Straightforward radix/decade tallying rather than a novel reframing |
| **Cross-Disciplinary Synthesis** | 20% | **5 / 10** | Touches external-memory sharding and accounting checksums, though applied conventionally |
| **Elegance & Cleanliness** | 20% | **7.5 / 10** | Clean structure and bounded invariants, with manual friction across 90 decade scans and 3 caught misreads |
| **Insight & Pedagogical Value** | 10% | **7 / 10** | Visual Marp deck with exact trace, caught errors, and 4 systems/stats takeaways |
| **Weighted Overall** | **100%** | **6.7 / 10** | `0.25(10) + 0.25(4) + 0.20(5) + 0.20(7.5) + 0.10(7)` |

## User Feedback

- **2026-12-05**: Confirmed answers correct (`10/10` correctness). Creativity rated `4/10` (not creative), cleanliness rated `7–8/10`, overall `6/10`. Requested explicit deny-list-only rules (allowing subagents under the same constraints), stronger focus on cross-disciplinary novelty/elegance over speed, and concrete 0–10 rubric self-scoring.

## Presentation

See the visual Marp slide deck walking through the problem, exact reasoning path, caught misreads, rubric scorecard, and broader takeaways in [PRESENTATION.md](PRESENTATION.md).
