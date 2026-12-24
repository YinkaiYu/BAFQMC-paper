# Revision Workflow

Read the current text and nearby context before editing. Preserve its physical
purpose and author-approved logic, and make coherent changes within the task.

Do the research or derivation needed to establish correctness before compressing
it into prose. Check that the result reads smoothly for someone without the
authors' private context. Be confident and direct; remove unnecessary defensive
qualifications while preserving conditions that matter to the result.

When author feedback flags a flaw in one passage (such as an unexplained symbol,
opaque opener, rhythm-breaking digression, jargon, or punctuation clutter),
proactively sweep the rest of the manuscript for the same class of issue and
fix clear instances together rather than patching only the highlighted line.

Use the supporting guides when useful, without turning each edit into a full
manuscript audit or requiring a separate report.

Follow repository `AGENTS.md` for compilation, diff generation, validation, and
commits. Run build, word-count, and diff scripts sequentially because they share
`.build/`. Use `scripts/build-diffs.ps1` (or `scripts/build-diffs.sh`) to
refresh both `pdf/main-diff-round.pdf` (current round vs. previous substantive
manuscript revision) and `pdf/main-diff-main.pdf` (cumulative changes vs.
`main`, or `pdf/main-diff-arxiv.pdf` when on `main`), unless the user requests
another comparison. Regenerate both `review/main.md` and `review/SM.md`
verbatim from `main.tex` and `SM.tex` in the same editing round via
`python scripts/sync-review.py` (using standard KaTeX, exact compiled equation
numbers from `.build/main.aux`, and binary blue-box diff highlights).

Check relevant warnings, citations, labels, figures, and surrounding text after
manuscript changes. For documentation-only changes, validate the documentation
instead of rebuilding the manuscript. Preserve unrelated user changes.

If a revision round reveals an enduring writing aesthetic, PRL presentation
rule, or collaboration workflow improvement, concisely update `AGENTS.md`,
`docs/`, or this skill before closing the round so future sessions and agents
inherit it automatically.
