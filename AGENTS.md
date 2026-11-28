# Working with this collection

- Start with the [catalogue](README.md#catalogue), then read the relevant README under `problems/`.
- Keep papers, scripts, Lean modules, certificates and audit notes inside the corresponding problem directory. Keep navigation in the catalogue and details in the problem entry.
- Before stating a result, check its exact scope and evidence. Distinguish computer-assisted proofs, replayed certificates, Lean-checked statements, conditional arguments, and open questions.
- Run the documented verifiers before upgrading a status. An archived log records a historical run. For Lean, inspect the theorem statement and its hypotheses as well as the axiom report.
- Preserve historical papers, certificates and release references. When moving material, update internal links and check that files remain accessible. Record material research milestones in [HISTORY.md](HISTORY.md).
- Use the public alias Kimi for attribution. Document AI assistance and keep private investigations out of the public tree. A license requires the maintainer’s approval.

## Paper style · Combo 01

Use this style for new papers and paper revisions.

| Element | Typeface |
| --- | --- |
| Title | STIX Two Text — Semibold (600) |
| Body | STIX Two Text — Regular (400) |
| Mathematics | STIX Two Math |
| Section headings | STIX Two Text — Bold (700) |
| Metadata | Inter |
| Code | JetBrains Mono |

| Color | Hex | Use |
| --- | --- | --- |
| Deep Ink | `#141820` | Titles and body |
| Cobalt Blue | `#315FCD` | Links and accents |
| Slate Gray | `#64748B` | Metadata and captions |
| Soft Paper | `#F9F9F7` | Page background |

Render displayed mathematics with a transparent background so it blends into Soft Paper (`#F9F9F7`). Do not embed opaque white equation boxes.

### Editorial typesetting and quality control

- Treat papers as academic publications, not presentations. Favor a single readable text column, restrained hierarchy, generous outer margins, and consistent alignment.
- Default to Letter (612 × 792 pt), 82 pt side margins, STIX Two Text 11.6 pt body on 15.8 pt leading, and 9 pt paragraph spacing. Use a ragged-right edge rather than forced wide justification.
- Use STIX Two Text Semibold for a compact, grammatically balanced title (about 27–30 pt), Inter for linked author/date metadata and quiet running heads, and STIX Two Text Bold for headings (15 pt; subsections 12.4 pt).
- Use Deep Ink for prose and mathematics, Cobalt Blue for links and restrained accents, Slate Gray for metadata, and a light neutral hairline (#D6DCE5). Soft Paper remains the page background; no opaque white boxes.
- Set displayed equations as native vector mathematics using STIX Two Math, with compatible scalable delimiter glyphs only where necessary. Use real italic variables, upright operators, subscripts, superscripts and consistent display-sized fractions. Allow about 9.5 pt of whitespace above and below each mathematical display. Center mathematical displays and align equation tags at the right margin; keep the introducing sentence with its equation.
- Differentiate theorem statements with typography and a thin accent rule, not heavy panels. Keep headings with the following content, prevent widows and orphans, and prefer logical section boundaries for page breaks.
- Use hanging numbered references, live citation and equation cross-links, linked author names and handles, unobtrusive running headers, numbered footers, and PDF bookmarks. Render commands in JetBrains Mono and keep links readable.
- Preserve the original research claims, proof scope, numerical values, references, and acknowledgment. Typographic improvements must not silently revise mathematical content or evidence status.
- Before committing a paper, render every page; check glyph coverage, equation legibility, text/annotation bounds, color continuity, hyperlinks, page breaks, and absence of raster equation images. Verify the prose against its source.
- The [IRDCS typesetter](problems/irdcs/typeset_paper.py) is the reference implementation. It builds from the Markdown source, uses pinned font blobs, and requires Python with reportlab, matplotlib, and fonttools. Run it from any working directory.

Design references: [Practical Typography — key rules](https://practicaltypography.com/summary-of-key-rules.html); [Ten simple rules for typographically appealing scientific texts](https://doi.org/10.1371/journal.pcbi.1008458).

### Canonical paper references and deterministic builds

The approved [IRDCS paper (PDF)](problems/irdcs/IRDCS-paper.pdf) is the canonical visual reference for Combo 01. Its [Markdown source](problems/irdcs/IRDCS-paper.md), [typesetter](problems/irdcs/typeset_paper.py), and [pinned build requirements](problems/irdcs/paper-requirements.txt) are the reference implementation. The [approved spacing revision](https://github.com/Its-Kimi/kimis-open-problems/blob/af74835f19ddf7796740d55e460a63fd7f310b52/problems/irdcs/IRDCS-paper.pdf) is an immutable visual reference.

- Before creating or revising any paper, inspect the canonical PDF at normal reading size and compare its title, metadata, margins, line heights, whitespace, equations, theorem treatments, references, headers, footers, and page-break rhythm. Do not invent a new layout or vary the style between papers. The content determines pagination; the design rules remain fixed.
- Additional approved papers may be listed here as references for other layouts or mathematical structures. Record their immutable commit links and what each demonstrates. Never treat an arbitrary draft as a reference or silently replace an approved reference.
- Extend or generalize the reference typesetter for new papers when necessary; keep the shared design constants and deterministic behavior. Do not copy IRDCS-specific title breaks or section breaks into unrelated papers.
- The same source, template, pinned fonts, dependency versions, and reference environment must produce byte-for-byte identical PDFs. Verify this by building twice in separate processes and comparing SHA-256 hashes, not merely by looking at the pages. Never depend on the clock, randomly generated identifiers, system font substitution, mutable remote assets, cache contents, or unpinned software versions.
- Use the reference environment: CPython 3.13.18 on Linux x86_64; zlib 1.3.1 and Matplotlib FreeType 2.6.1. Install the exact dependencies from the pinned requirements file. The builder checks immutable font blob hashes, regenerates static font instances, restricts font selection to approved or bundled faces, and uses invariant PDF metadata. The publication date comes from the paper, not the build clock.
- For IRDCS, run the following from the repository root:

```sh
python -m pip install --only-binary=:all: -r problems/irdcs/paper-requirements.txt
python problems/irdcs/typeset_paper.py
python problems/irdcs/typeset_paper.py --check
```

- For unchanged source, use the non-mutating check alone: `python problems/irdcs/typeset_paper.py --check`. It builds twice with different hash seeds and requires both outputs to match the committed reference PDF exactly. A mismatch is a failed build, not a reason to silently overwrite the reference. For intentional content or design revisions, review the new PDF before approving a replacement, then run the same check.
- Render every page and compare against the approved reference when the source has not changed. For deliberate edits, inspect the differences and verify all non-target content remains intact. Do not claim cross-platform byte reproducibility unless separately tested. Design changes and reference changes require explicit maintainer approval.
