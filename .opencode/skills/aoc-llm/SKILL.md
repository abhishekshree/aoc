---
name: AoC LLM-only
description: Daily Advent of Code (2026): download today's puzzle (and input) and solve it using only language-model reasoning. Never execute any programming language for answering. Never look up the answer on the internet. Only shell permitted is curl/wget for downloading. Output a clean Markdown summary for the user to accept or reject. Run it every day. Use when the user wants an LLM-only Advent of Code solve.
---

# Advent of Code, LLM-only — daily

Run it each day. There is no prescribed method for solving: **be creative, choose any approach, think in whatever way works.** The only limits are getting the puzzle and the hard rules below.

## Step 0 — Get today's puzzle (allowed; NOT answer lookup)

Advent of Code 2026 runs **Dec 1–12 2026; puzzle N unlocks at midnight America/New_York on day N.** Determine N = today's date in that timezone. Puzzle URL: `https://adventofcode.com/2026/day/N`.

- **Download the puzzle statement** (public page) using any tool available (read/fetch; `curl`/`wget` also allowed for download).
- **Input** is at `https://adventofcode.com/2026/day/N/input`, but it requires **YOUR OWN Advent of Code `session` cookie.** Never invent, guess, hardcode, or read secrets that aren't needed; never leak it. You supply it (e.g. `$AOC_SESSION`). Example download only: `curl -H "Cookie: session=$AOC_SESSION" https://adventofcode.com/2026/day/N/input -o input.txt`. `curl`/`wget` are download tools, not programming languages; nothing downloaded is executed. If you cannot fetch input with your own session, **ask the user to paste it or provide a local `input.txt`.**
- **Downloading the puzzle statement and your own input is NOT looking up the answer.** Only fetch the puzzle page and your own input.

## Hard rules for answering — the ONLY constraints on solving

1. **Never execute any programming language for answering.** No Python/Rust/JS/C/..., no one-liners (`bc`/`awk`/`sed`/`sqlite`...), no generated-and-run scripts, no MCP code tools, no Code Mode `execute`, not even a tiny verification script. Solve by reasoning. The **only shell use permitted is downloading** in Step 0 with `curl`/`wget`. Hard enforcement lives in OpenCode permissions (deny all `shell` except `curl`/`wget`, deny `execute`, `subagent`); instruction alone cannot guarantee it — if not in effect, say so.

2. **Never look up the answer on the internet.** No web search, no fetching solution writeups, no recalling or copying a published answer, no consulting external references for the solution, no answer submission. Solve it yourself. **A result obtained any other way is not accepted.** Only the puzzle statement and your own input may be read. Web search is denied; puzzle fetch from `adventofcode.com/2026/day/*` is allowed; answer-related requests are denied; everything else web is denied.

## Step 1 — Solve

Restate rules + required output format, then derive the answer by reasoning. Carefully re-check counting/ordering/arithmetic, including a second independent recount in a different order and confirming no input line was skipped or double-counted. Respect input quirks (trailing newline, blank lines, exact spacing). If unsure, say so; do not fabricate a confident number.

## Step 2 — Output

Write a **clean Markdown summary** (e.g. `SOLUTION.md`; no hard-wrapped prose) so the user can follow exactly what you went through and accept or reject it, and print it in chat. Include:

- The puzzle restated + required output format + input source.
- Your approach and creative reasoning path.
- Your derivation in order, with key intermediate results for checking.
- The final answer(s) in exact required format.
- Honesty: **not verified by execution**, **not sourced from the internet**; read vs inferred; doubts. 

Nothing is submitted to Advent of Code. **You accept or reject.** Note: Advent of Code itself advises against using AI; this skill exists at the user's explicit request.
