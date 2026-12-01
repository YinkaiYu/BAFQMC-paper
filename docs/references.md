# Literature and references

[`references.bib`](../references.bib) is the manuscript's bibliography. Verify new
or corrected entries against authoritative publication records, including authors,
title, publication details, DOI, and arXiv identifier where applicable. Check
that each cited paper supports the claim at its citation location.

## Local PDF library

Every external paper cited in the main text or Supplemental Material must have a
local PDF. The library is kept outside the public Git history so that third-party
papers and access-controlled material can be consulted locally.

| Location under `local_reference_pdfs/` | Contents |
|---|---|
| `manuscript/<citation_key>.pdf` | Exact-key PDFs for manuscript citations |
| `candidates/` | Literature considered or audited |
| `context/` | Background and writing-style reference papers |
| `cache-manifest.tsv` | Citation coverage, file identity, and access status |
| `candidates-manifest.tsv` | Candidate sources, aliases, and access limitations |

When citations change, reconcile the keys in both TeX files, BibTeX, the PDFs, and
the manifests. Check that each cached PDF is the correct paper and record its
version and any access limitation. A distinct paper or partial document cannot
substitute for the full cited work. Non-paper sources, such as software
repositories, can be recorded with their appropriate source URLs.

Literature reviews and citation audits belong in the [research directory](../research/README.md)
alongside other dated investigations. Local-only excerpts, reviews, and supporting
files can be kept in `research/local/`.
