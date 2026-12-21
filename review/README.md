# Interactive Markdown Review

This directory holds synchronized, KaTeX-rendered Markdown mirrors of the
manuscript for human-in-the-loop revision across editors and AI agents.

## Why This Exists

Highlighting individual clauses inside a compiled two-column PDF is awkward,
while reviewing raw `.tex` markup obscures prose rhythm and equations.
[`main.md`](main.md) mirrors [`../main.tex`](../main.tex) verbatim in clean
Markdown with standard KaTeX equations and matching equation numbers `(1)`–`(N)`
so authors can highlight any sentence or formula and leave inline comments in
any IDE or agent session.

## Source-Of-Truth And Sync Rules

1. **LaTeX remains canonical.** [`../main.tex`](../main.tex) and
   [`../SM.tex`](../SM.tex) are the single sources of truth for publication,
   builds, word counts, and diff PDFs.
2. **Edit TeX first, mirror in lockstep.** Whenever an editing round modifies
   `main.tex`, apply the change in `main.tex`, sweep the manuscript for
   same-class issues, rebuild `pdf/main.pdf` and both review diffs
   (`pdf/main-diff-round.pdf` and `pdf/main-diff-main.pdf`), and update
   `review/main.md` verbatim before committing.
3. **Use standard LaTeX/KaTeX only.** Never copy custom TeX macros from
   `main.tex` (such as `\ee`, `\ii`, `\dd`, `\Tr`, `\mc`, `\bb`, `\hc`,
   `\trans`, `\ket`, `\bra`, `\Eq`, `\Fig`) into `review/*.md`. Write standard
   KaTeX (`\mathrm{e}`, `\mathrm{i}`, `\mathrm{d}`, `\operatorname{Tr}`,
   `\mathcal{...}`, `\boldsymbol{...}`, `^\dagger`, `^\mathsf{T}`,
   `|\cdot\rangle`, `\langle\cdot|`) so every Markdown viewer renders cleanly.
4. **Match compiled equation numbers.** Tag displayed equations with `\tag{1}`,
   `\tag{2}`, ... matching the compiled `pdf/main.pdf` numbering, and resolve
   internal cross-references (`Eq. (3)`, `Theorem 1`, `Fig. 1`, `Sec. IV of the
   SM`) to their compiled labels.
5. **Optional SM mirror.** If interactive clause-level review of the
   Supplemental Material is needed, add `review/SM.md` following the same rules
   and keep it synchronized with `../SM.tex`.
