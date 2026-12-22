# BAFQMC Collaboration

This repository contains the BAFQMC theoretical-physics manuscript.
Public preprint: https://arxiv.org/abs/2610.31541

## Working In The Repository

- Consult [the repository documentation](docs/README.md) for the project layout, tools, and maintenance workflows.
- Use `.codex/skills/bafqmc-prl-revision/SKILL.md` for manuscript research and revision.
- Read `note/AGENTS.md` when working on research notes.
- Work from the current sources and consult Git history when useful.
- Use PowerShell for native Windows editing and Git. Use Linux/WSL for LaTeX builds and scientific verification.

## Scientific Reasoning And Writing

- Apply these principles to manuscripts, notes, reports, and all exchanges with the user. Write for a broad physics readership and make the physical picture and mathematical reasoning clear, with smooth logical progression.
- Let the physical question guide the mathematics. Prefer elementary, intuitive derivations. Show the intermediate steps needed to understand the result, and explain indispensable mathematical tools, their assumptions, and their physical purpose. Work through the full algebra, branch choices, and consistency checks during research.
- Be confident and direct. State established results and their physical significance firmly, preserving essential conditions. Avoid unnecessary defensive qualifications, unsolicited negations, unrelated alternatives, and distracting digressions.
- Reduce reading burden. Prefer familiar physics language, and introduce new notation, variables, and concepts only when necessary. Avoid obscure jargon, invented terminology, and internal shorthand. Do not transfer explanation or backward searches to the reader.
- Serve the reader's understanding. Readers have no private collaboration context; treat author hints and off-the-record background as editorial compass bearings for a broad readership rather than transcribing private remarks into the paper, defensively over-answering a single comment, or advertising a revision. Preserve nearby author-approved prose and established notation.
- Keep the main text concise, intuitive, and story-driven like a top-journal Letter rather than a technical report. Write the Abstract and Introduction so readers immediately grasp the problem, breakthrough, and significance without unintroduced formulas, contextless jargon, or premature theorem details; let technical criteria unfold naturally in their proper sections. Make the Supplemental Material clearer and easier to read than the main text: walk readers step by step through omitted derivations using the exact same notation as the main text, without introducing unnecessary intermediate symbols or specialist jargon, and immediately adapt the SM whenever main-text notation or exposition changes.
- Prefer direct positive sentences. Avoid "not X, but Y" and similar constructions; use semicolons, colons, and dashes sparingly. Use standard LaTeX in conversation.

## References And Evidence

- Each citation must support the nearby claim. Verify every new or modified BibTeX entry against authoritative records; never guess bibliographic metadata.
- Maintain a complete local PDF cache for all cited external papers, with accurate manifests. This is mandatory. Report access limitations honestly and never substitute unrelated files. Follow [the reference guide](docs/references.md) and the skill's cache guidance.

## Validation And Collaboration

- Keep edits coherent and scoped to the request. Preserve unrelated author work and discuss changes to physics claims, assumptions, or theorem conditions explicitly.
- For manuscript, bibliography, or figure changes, refresh and review `pdf/main.pdf` together with both review diffs (`pdf/main-diff-round.pdf` for the current round and `pdf/main-diff-main.pdf` against `main`, or `pdf/main-diff-arxiv.pdf` when on `main`) according to [the build guide](docs/manuscript.md), and keep [the interactive review mirrors](review/README.md) (`review/main.md` and `review/SM.md`) synchronized with `main.tex` and `SM.tex` using standard LaTeX/KaTeX.
- Validate and commit each completed editing round. Follow the repository's documented Git and cross-platform checks; preserve unrelated changes and report them honestly.

## Continuous Self-Improvement

- **Proactive same-class sweeps:** When author feedback flags a writing, notation, clarity, or structural issue in one passage, sweep the rest of the manuscript for the same class of issue and fix clear instances together rather than patching only the highlighted line.
- **Distill enduring preferences:** When author feedback reveals a lasting writing aesthetic, PRL standard, notation philosophy, or workflow improvement, proactively update `AGENTS.md`, `docs/`, or `.codex/skills/bafqmc-prl-revision/` concisely so future sessions and other agents inherit it.
- **Keep governance lean:** Record general, reusable principles rather than one-off editing logs, and keep instructions synchronized across repository docs and skills.
