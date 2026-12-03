---
name: AoC LLM-only
description: Solve an Advent of Code puzzle using only language-model reasoning. Never execute any programming language and never look up the answer on the internet. Output a clean Markdown summary of the reasoning and solution for the user to accept or reject. Use when the user wants an LLM-only Advent of Code solve.
---

# Advent of Code, LLM-only

Solve the puzzle purely by reasoning. There is no prescribed method: be creative, choose any approach you like, think in whatever way works.

The ONLY constraints are:

1. **Never execute any programming language.** No shell, no Code Mode `execute`, no Python/Rust/JS/C/..., no one-liners (`bc`/`awk`/`sed`/`sqlite`...), no MCP code tools, no generated-and-run scripts — not even a tiny verification script. Reading the puzzle statement and input is allowed. Hard enforcement lives in OpenCode permissions (deny `shell`, `execute`, `subagent`); instruction alone cannot guarantee it — if those denials are not in effect, say so.

2. **Never look up the answer on the internet.** No web search, no fetching solution writeups, no recalling or copying a published answer, no consulting external references for the solution. Solve it yourself. A result obtained this way is not accepted. (Web access is denied; if not, still do not use it for answers.) Reading only the puzzle statement and input provided to you is allowed.

## Output

Write a clean Markdown summary (e.g. `SOLUTION.md` in the current directory; no hard-wrapped prose) so the user can follow exactly what you went through and how you solved it, and then accept or reject it. Include:

- The puzzle restated and required output format.
- Your approach and creative reasoning path.
- Your derivation, in order, with key intermediate results so the user can check them.
- The final answer(s) in the exact required format.
- Honesty: state clearly it is **not verified by execution** and **not sourced from the internet**; mark inferred vs read; say if unsure rather than fabricating a confident number.

Then print the summary in chat. The user accepts or rejects.
