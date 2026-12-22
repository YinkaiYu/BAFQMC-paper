# Manuscript maintenance

The paper and Supplemental Material are compiled together from
[`main.tex`](../main.tex), [`SM.tex`](../SM.tex), [`references.bib`](../references.bib),
and [`figures/`](../figures/). The `arxiv-v1` Git tag preserves the source of the
[first public version](https://arxiv.org/abs/2610.31541v1); `main` is the working
branch for subsequent revisions.

## Build

Use Linux or WSL with TeX Live providing `latexmk`, `pdflatex`, BibTeX, REVTeX
4.2, and the packages used by the manuscript. A full TeX Live installation is
convenient. Diff builds also require `latexpand` and `latexdiff`.

From the repository root on Linux/WSL:

```bash
bash scripts/build-manuscript.sh
```

From native Windows PowerShell, use the launcher for the same WSL build:

```powershell
.\scripts\build-manuscript.ps1
```

The final PDF is `pdf/main.pdf`; intermediate files are in `.build/`. Both are
local build outputs and are ignored by Git. Run build, word-count, and diff
scripts sequentially rather than concurrently because they share `.build/`.

## Interactive Markdown review

[`review/main.md`](../review/main.md) and [`review/SM.md`](../review/SM.md)
provide tracked, KaTeX-rendered mirrors of `main.tex` and `SM.tex` with exact
compiled equation numbers `(1)`–`(N)` and `(S1)`–`(SN)` and colored diff
highlights relative to `main` (or `arxiv-v1` when on `main`) for convenient
sentence highlighting and inline commenting across editors and agents (see
[`review/README.md`](../review/README.md)). Keep `main.tex` and `SM.tex` as the
canonical sources: apply edits to TeX first, rebuild the PDFs, and refresh both
mirrors with `python scripts/sync-review.py` using standard LaTeX/KaTeX (never
custom TeX macros from `main.tex`).

## Review changes

Maintain two diff PDFs after every manuscript editing round using the dual-diff
helper:

```bash
bash scripts/build-diffs.sh
```

```powershell
.\scripts\build-diffs.ps1
```

This builds sequentially:

- `pdf/main-diff-round.pdf`: the current round's changes against the previous
  substantive manuscript revision (or `HEAD` when manuscript edits are
  uncommitted). Pass an explicit first argument to override the round baseline.
- `pdf/main-diff-main.pdf`: the cumulative changes against `main` when working
  on a revision branch (or `pdf/main-diff-arxiv.pdf` against `arxiv-v1` when
  working directly on `main`). Pass an optional second argument to override the
  cumulative baseline.

To build a single diff PDF against any custom Git revision and output basename
(default `main-diff`):

```bash
bash scripts/build-diff.sh arxiv-v1 main-diff-arxiv
```

```powershell
.\scripts\build-diff.ps1 arxiv-v1 main-diff-arxiv
```

Refresh `pdf/main.pdf` and both review diff PDFs after changes to manuscript
sources, references, or figures, and review the affected passages, compiler
warnings, and layout. Documentation-only edits need no manuscript build; check
the changed documents and their links instead.

## Manuscript conventions

Follow the established notation in the surrounding text. The manuscript uses
`^+` for bosonic creation operators where appropriate, `Eq.~\eqref{...}` for
equations, `Fig.~\ref{...}` for figures, and `Sec.~\ref{...}` for sections.

## Supporting material

- See [literature and references](references.md) when changing citations.
- See the [benchmark guide](../reproducibility/README.md) when regenerating
  numerical figures or checking simulation parameters.
- Preserve publication snapshots through Git tags and keep the current manuscript
  separate from exploratory [research notes](../note/README.md) and
  [dated research batches](../research/README.md).
