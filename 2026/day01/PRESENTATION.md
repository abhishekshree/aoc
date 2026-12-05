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
    font-size: 0.82em;
    width: 100%;
    border-collapse: collapse;
  }
  th {
    background: #1e293b;
    color: #38bdf8;
  }
  td, th {
    border: 1px solid #334155;
    padding: 8px 12px;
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

# Advent of Code 2026 — Day 1: Dusty Shed

**How to solve a 1,990-line frequency puzzle with zero code execution**

`1,990 IDs` · `0 scripts` · `Part 1: 329571312` · `Part 2: 158870400`

---

## The Rules: Why We Needed a Strategy

![w:920 center](diagrams/01-constraints.svg)

---

## The Problem: Dusty Shed (`statement.html`)

![w:920 center](diagrams/02-problem.svg)

---

## Warm-Up: The 21-Container Example

![w:920 center](diagrams/03-example-bars.svg)

> At 21 lines, you can count in one glance. At **1,990 lines**, a single-pass tally fails.

---

## Part 1: What It's Asking & The Memory Bottleneck

**Goal:** Find the **3 most common** IDs (`contraptions, gizmos, apparatuses`) and multiply them.

```text
Naive single pass (breaks at 1,990 lines)        Radix-bucket pass (fits in working memory)
──────────────────────────────────────────        ──────────────────────────────────────────
read all 1,990 lines at once                      split 100–999 into 9 buckets (~220 lines each)
  track ~900 counters simultaneously                100–199 │ 200–299 │ ... │ 900–999
  risk: drift, skipped lines, ID confusion          tally one bucket at a time
                                                    keep candidates ≥ 5, audit the 5× tier
```

---

## Part 1: How We Reached the Solution

![w:920 center](diagrams/04-part1-pipeline.svg)

```diff
- 587? (briefly mislabelled during manual scan)
+ 588  (4 occurrences — lines 794, 1528, 1561, 1988; below the 5× cutoff)
```

---

## Part 1: Winners & Independent Cross-Check

| Rank | Container ID | Occurrences | Exact Lines in `input.txt` |
|---:|:---:|:---:|:---|
| **1** | `908` | **7×** | `111, 381, 419, 615, 724, 1241, 1274` |
| **2** | `812` | **6×** | `23, 548, 1127, 1139, 1155, 1199` |
| **3** | `447` | **6×** | `440, 510, 590, 900, 1116, 1143` |

```text
Order A:  812 × 447 ──▶ 362,964 ──▶ × 908 ──▶ 329571312 ✓
Order B:  908 × 812 ──▶ 737,296 ──▶ × 447 ──▶ 329571312 ✓
```

---

## Part 2: What It's Asking & Why Part 1's Trick Fails

**Goal:** Find the **3 least common** IDs (`thingamabobs, thingamajigs, screws`) and multiply them.

![w:880 center](diagrams/05-tail-vs-mode.svg)

---

## Part 2: How We Reached the Solution (90 Decades)

![w:920 center](diagrams/06-part2-sharding.svg)

```diff
- 664: 2?  (initial manual decade scan)
+ 664: 3   (exact search: lines 1487, 1616, 1725)
- 669: 2?  (initial manual decade scan)
+ 669: 3   (exact search: lines 480, 796, 1739)
```

---

## Part 2: Winners & Independent Cross-Check

| Rank | Container ID | Occurrences | Exact Lines in `input.txt` |
|---:|:---:|:---:|:---|
| **1** | `640` | **1×** | `648` |
| **2** | `741` | **1×** | `5` |
| **3** | `335` | **2×** | `525, 1630` |

```text
Order A:  640 × 741 ──▶ 474,240 ──▶ × 335 ──▶ 158870400 ✓
Order B:  640 × 335 ──▶ 214,400 ──▶ × 741 ──▶ 158870400 ✓
```

---

## What New Fields & Mental Models This Teaches

![w:920 center](diagrams/07-insights.svg)

---

## Summary & Honesty Ledger

| Part | Target | Strategy | Proof | Answer |
|:---|:---|:---|:---|:---|
| **Part 1** | Top 3 most common | 9 hundreds-buckets | `5×` tier line-count match | `329571312` |
| **Part 2** | Bottom 3 least common | 90 decade shards | `Σ = 1,990` + exact-ID audit | `158870400` |

- **Zero code executed** — solved via partitioning, plain text line-matching, and two-order hand arithmetic.
- **Zero answer lookup** — derived directly from `statement.html` and `input.txt`.

---

## Self-Evaluation Scorecard & User Feedback

| Parameter | Weight | Self-Score | User Feedback |
|:---|---:|---:|:---|
| **Correctness & Verification Rigor** | 25% | **10 / 10** | **10 / 10** (confirmed on AoC) |
| **Creativity & Reframing** | 25% | **4 / 10** | **4 / 10** (not creative enough) |
| **Cross-Disciplinary Synthesis** | 20% | **5 / 10** | — |
| **Elegance & Cleanliness** | 20% | **7.5 / 10** | **7–8 / 10** (reasonably clean) |
| **Insight & Pedagogical Value** | 10% | **7 / 10** | — |
| **Overall** | **100%** | **6.7 / 10** | **6 / 10** |
