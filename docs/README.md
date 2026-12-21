# BAFQMC paper documentation

This guide is the starting point for working with the manuscript, reproducing its
results, and exploring further research.

## Manuscript

- [Build and revise the manuscript](manuscript.md): sources, dependencies, PDF
  builds, and version comparisons.
- [Interactive Markdown review](../review/README.md): synchronized KaTeX
  mirror (`review/main.md`) for inline highlighting and commenting across
  sessions.
- [Literature and references](references.md): citation metadata and the local
  reference PDF cache.
- [Published preprint](https://arxiv.org/abs/2610.31541).

## Computational reproduction

- [Benchmark guide](../reproducibility/README.md): physical conventions, data,
  and reproduction commands.
- [Computational resources](../reproducibility/RESOURCES.md) and
  [validation](../reproducibility/VALIDATION.md).
- [Number-conserving solver](../software/number_conserving/README.md),
  [paired solver](../software/pairing/README.md), and
  [shared numerical routines](../software/common/README.md). Their implementation
  documentation lives alongside the code.

## Research

- [Research notes](../note/README.md): evolving theory, derivations, and
  supporting verification code.
- [Research reports](../research/README.md): dated investigations, numerical
  studies, and literature audits, with their supporting files.
- [Archive](../archive/README.md): retired project material retained for history.

## Repository map

| Location | Purpose |
|---|---|
| `main.tex`, `SM.tex`, `references.bib`, `figures/` | Manuscript sources |
| `review/` | Synchronized KaTeX Markdown review copies for inline commenting |
| `docs/` | Maintained repository documentation |
| `note/` | Research notes and reusable verification code |
| `research/` | Individual research batches and their evidence |
| `reproducibility/`, `software/` | Benchmark reproduction and manuscript solver snapshots |
| `scripts/` | Build and maintenance commands |
| `archive/` | Retired project materials |
| `local_reference_pdfs/` | Local literature cache, ignored by Git |
| `.build/`, `pdf/` | Local build products |

## Working across Windows and WSL

Both environments address the same checkout. Use PowerShell for native Windows
editing and Git, and Linux/WSL for LaTeX builds and scientific verification.
Use the repository's PowerShell launchers from Windows and the corresponding
scripts directly from Linux/WSL. For other Linux commands from Windows, use
`scripts/run-in-wsl.ps1`.

Follow `.gitattributes` and `.editorconfig` to preserve LF text endings. Before
reporting a clean working tree, run `git status --short --untracked-files=all`
with both Windows and WSL Git. From PowerShell, the WSL check is:

```powershell
.\scripts\run-in-wsl.ps1 'git status --short --untracked-files=all'
```

Report unavailable checks and investigate discrepancies with `git diff` and
`git ls-files --eol`. Keep build products and temporary review files in ignored
locations. Avoid changing global Git settings to hide checkout discrepancies.

For agent-assisted work, see [AGENTS.md](../AGENTS.md).
