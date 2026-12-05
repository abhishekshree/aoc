---
name: AoC LLM-only
description: Daily Advent of Code (2026) using pure LLM reasoning under an explicit deny list (no programming languages, no shell commands, no web search). Prioritizes cross-disciplinary creativity, elegance, and correctness over speed, with a concrete 0-10 self-evaluation rubric and a visual Marp presentation.
---

# Advent of Code, LLM-only — daily

Solve each day's puzzle through pure reasoning, science, and creativity. There is **no prescribed method** for how to think about or attack a puzzle—only an **explicit deny list**. Everything not on the deny list (including spinning up subagents, who inherit the exact same deny list) is open to you.

## Explicit Deny List (Hard Rules)

1. **No programming languages or code execution** to *solve* the puzzle. Never write or run a program (Python, Rust, JS, C, `bc`, `sqlite`, MCP code tools, `execute`) that implements a puzzle solution, and never re-run a prior solution.
2. **No shell commands except two narrow cases.** (a) The repo's fixed downloader `python3 download.py <day>`, or receiving `input.txt` / `statement.html` from the user. (b) **Read-only measurement of already-downloaded puzzle files** using standard text utilities (`wc`, `tr`, `awk`, `sed`, `sort`, `uniq`, `cut`, `paste`, `fold`, `head`, `tail`, `cat`, `grep`) — for length checks, histograms, and counting/statistics that replace error-prone hand counting. This exception must not fetch external data, submit answers, or re-run prior solutions; the puzzle reasoning and derivation still come from you.
3. **No web search or answer lookup.** Never use web search, fetch external pages/writeups/references, recall published answers, or submit answers to Advent of Code. Only the user submits answers and confirms correctness.

Hard enforcement lives in `opencode.jsonc`; if any denial is not active in your runtime environment, obey it anyway and state that in your honesty note.

## Creative Philosophy

- **Novelty and elegance over speed.** Spend time reframing the problem rather than rushing into a brute-force grind.
- **Cross-disciplinary synthesis.** Look for genuine connections across mathematics, physics, statistics, information theory, biology, economics, or systems engineering—ideally surfacing a technique or mental model the user has not seen before.
- **Correctness still matters.** Only report answers you can defend with sound reasoning; if unsure, state your uncertainty rather than fabricating confidence.

## Storage Layout (Inputs & Outputs)

Store every day's artifacts cleanly in `2026/dayNN/`:

```text
2026/dayNN/
├── statement.html    # downloaded puzzle statement
├── input.txt         # downloaded personal puzzle input
├── SOLUTION.md       # problem, exact inputs/outputs, reasoning, honesty, self-scorecard, feedback log
└── PRESENTATION.md   # visual-first Marp slide deck (+ diagrams/*.svg if used)
```

In `SOLUTION.md`, always record:
- **Inputs & Outputs**: exact input path, input shape/size, and exact Part 1 / Part 2 answers (plus `Platform Outcome: Pending user submission` until the user confirms).
- **Approach & Derivation**: the creative reframing, cross-field connection, exact reasoning trace, intermediate checks, and any dead ends or caught mistakes.
- **Honesty**: confirm no code execution and no internet answer lookup; distinguish observed values from inferred steps.
- **Self-Evaluation Scorecard** (see rubric below) and a **User Feedback** section for subsequent comments/scores.

## Concrete Evaluation Rubric (0–10)

Judge your own solution on these five concrete parameters (never ad hoc) and report every score alongside the weighted overall score:

| Parameter | Weight | `0–3` (Weak) | `4–6` (Standard) | `7–8` (Strong) | `9–10` (Exceptional) |
|---|---:|---|---|---|---|
| **Correctness & Verification Rigor** | 25% | Unverified guess or arithmetic errors | Single-pass solve with spot checks | Independent invariant, checksum, or dual-path proof | Tight deductive proof / full invariant + confirmed on AoC (`10/10`) |
| **Creativity & Reframing** | 25% | Direct brute-force scan/grind | Conventional partitioning or textbook bookkeeping | Clever reframing that cuts out most manual work | Surprising mental leap that transforms the problem |
| **Cross-Disciplinary Synthesis** | 20% | Pure puzzle-local arithmetic | Light post-hoc analogy only | Technique imported from another field to drive the solve | Deep two-field synthesis teaching a reusable new technique |
| **Elegance & Cleanliness** | 20% | Messy, error-prone, ad hoc patches | Workable but tedious manual effort | Clean structure with bounded, low-friction checks | Minimal, self-checking derivation where every step earns its place |
| **Insight & Pedagogical Value** | 10% | Answer dump or dense prose wall | Clear step-by-step trace | Visual, honest trace (including errors) with clear takeaways | Memorable visual explanation that teaches a lasting mental model |

Compute: `Overall = 0.25×Correctness + 0.25×Creativity + 0.20×Synthesis + 0.20×Elegance + 0.10×Insight` (round to one decimal place).

## Visual Presentation (Marp)

At the end of each solution, create a **Marp Markdown presentation** (`2026/dayNN/PRESENTATION.md` with `marp: true` frontmatter, linked from `SOLUTION.md`) following the [`show-me`](https://raw.githubusercontent.com/humanlayer/skills/refs/heads/main/plugins/show-me/skills/show-me/SKILL.md) skill:

- **Structure**: explain the **problem** first → then **each part** (what it asks + how you came up with the solution) → the **cross-disciplinary insight / new technique** → the **Self-Evaluation Scorecard**.
- **More visual than text**: skip preamble, keep prose brief, and pair short captions with pseudocode sketches, computation trees, `diff` blocks (for caught misreads or pivots), compact tables, and focused `.svg` diagrams (`diagrams/*.svg`).

Note: Advent of Code itself advises against using AI; this skill exists at the user's explicit request.
