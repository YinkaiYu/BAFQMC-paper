# BAFQMC paper documentation

This guide is the starting point for working with the manuscript, reproducing its
results, and exploring further research.

## Manuscript

- [Build and revise the manuscript](manuscript.md): sources, dependencies, PDF
  builds, and version comparisons.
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
| `docs/` | Maintained repository documentation |
| `note/` | Research notes and reusable verification code |
| `research/` | Individual research batches and their evidence |
| `reproducibility/`, `software/` | Benchmark reproduction and manuscript solver snapshots |
| `scripts/` | Build and maintenance commands |
| `archive/` | Retired project materials |
| `local_reference_pdfs/` | Local literature cache, ignored by Git |
| `.build/`, `pdf/` | Local build products |

For agent-assisted work, see [AGENTS.md](../AGENTS.md).
