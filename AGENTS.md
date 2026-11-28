# Working with this collection

- Start with the [catalogue](README.md#catalogue), then read the relevant README under `problems/` and its **Paper (agent-friendly)** link. For automated research access, also see the [agent reading index](llms.txt).
- Keep papers, scripts, Lean modules, certificates and audit notes inside the corresponding problem directory. Keep navigation in the catalogue and details in the problem entry.
- Before stating a result, check its exact scope and evidence. Distinguish computer-assisted proofs, replayed certificates, Lean-checked statements, conditional arguments, and open questions.
- Run the documented verifiers before upgrading a status. An archived log records a historical run. For Lean, inspect the theorem statement and its hypotheses as well as the axiom report.
- Preserve historical papers, certificates and release references. When moving material, update internal links and check that files remain accessible. Record material research milestones in [HISTORY.md](HISTORY.md).
- Use the public alias Kimi for attribution. Document AI assistance and keep private investigations out of the public tree. A license requires the maintainer’s approval.


## Research status, extensions, and progressive disclosure

Organize each investigation as **Catalogue → Problem overview → Paper → Detailed research and verification**. Keep the primary discovery immediately visible, and expose more detail only where useful.

### Catalogue and status policy

- Maintain exactly one catalogue row per research problem, with columns **Problem | Field | Research status | Extensions | Lean verification**. Link the problem name to its problem-specific README, never directly to the paper.
- Research status applies only to the original question or explicitly defined research objective. Extensions describe additional investigated directions independently. Lean verification describes the formal proof scope, not the mathematical result or a successful numerical check.
- Use the existing custom SVG badges (`assets/resolved.svg`, `assets/partial.svg`, `assets/open.svg`) as clickable links to the relevant problem-page sections: `#main-result`, `#extensions`, and `#lean-verification`. Give each image meaningful alt text. Use an em dash (—) for extensions not investigated; likewise use an em dash when no Lean work has been attempted.
- **Resolved** means an established answer to the defined objective; **Partial** means substantive but incomplete progress; **Open** means unresolved. For the aggregate Extensions badge, use Resolved only if all investigated objectives are established, Partial when there is substantive progress but at least one investigated objective remains incomplete, and Open when none has been resolved or has established progress. Extension summaries may also specify conditional results or verified certificates. For Lean, distinguish complete end-to-end proofs, checked subresults, conditional theorem statements, uncompiled drafts, and unchecked goals.
- Never downgrade an established original result because extensions or formalization remain unfinished. Equally, never promote a candidate, conditional argument, finite search, numerical experiment, or unverified proof to a resolved result. A maintainer may conclude an investigation and publish its established results without finishing every extension.
- Check claims against the actual proof, exact verifier, audit and Lean statement. Distinguish current runs from historical logs, and mathematical implications from executable arithmetic. Status upgrades require adequate evidence, not merely an attractive presentation or an axiom/placeholder scan.

### Problem-specific landing pages

Use this hierarchy consistently: title and compact navigation; original problem and source; **Main result**; additional established results; **Extensions**; verification and reproduction (including **Lean verification** when applicable); research materials and references. Use stable heading anchors matching the catalogue.

- Put the main theorem or discovery near the top, with a precise result, status, and direct proof/evidence links. Provide **Paper (PDF)** first and **Paper (agent-friendly)** second. Readers should not need to understand the file tree to find the research.
- Separate additional established results from open, partial, conditional, or conjectural extensions. Give each significant extension a concise objective, principal progress, precise status and direct link to its proof, certificate, formalization, or detailed research section.
- Prefer short paragraphs, succinct lists and only genuinely useful tables. Do not copy entire derivations, raw logs, or lengthy experiments into the landing page. Provide reproduction commands and describe what they do and do not establish.

### Publication and supporting research

- When relevant, include a concise **Further results and extensions** section in both paper formats. For each significant extension, identify the mathematical objective, principal result/progress, exact mathematical and verification status, and a direct link to the supporting material. Keep established and conditional claims distinct.
- The main theorem and supporting argument must remain complete, rigorous and independently assessable; identify and reference every essential external dependency, certificate and verifier precisely. The extension summary does not replace the detailed research and must not imply that pending obligations are discharged.
- Preserve detailed proofs, experiments, intermediate results, certificates, computational searches, archived releases and unfinished investigations under the corresponding problem directory. Do not remove research merely because it is not included in the publication. Link descriptively to existing materials; avoid unnecessary new files and duplication.
- Maintain direct raw-file access and update the root `llms.txt` agent reading index when publication structure or evidence links change. The agent-friendly Markdown is canonical publication text; the PDF is the human-facing typeset edition. Maintain consistent mathematical content and verification status.
- Apply the existing scientific visualization, typography, palette, spacing, and deterministic-build standards. Check every changed internal link and section anchor, external reference availability where possible, mathematical statements and evidence status, publication synchronization, full PDF rendering and reproducibility before committing. Report inaccessible sources, unfinished verification or untested environments rather than claiming validation that was not performed.

## Publication navigation and typography

### Paper links

- Prioritize the PDF as the primary human-facing publication link throughout the repository. Label it **Paper (PDF)** in the problem-page navigation.
- Provide the Markdown version as a secondary, clearly labeled **Paper (agent-friendly)** link. Place it after the PDF, not instead of it. Keep the Markdown file directly accessible through GitHub and raw file retrieval. For AI agents, automated readers and mathematical analysis, the Markdown is the canonical publication text and must be read before the PDF or any summary.
- Both versions must remain synchronized in mathematical content, proof scope, numerical results, figures, references, acknowledgment and verification status. Regenerate and validate the PDF when the source changes. Navigation and machine-readable data notes may appear only in Markdown; they must not contradict or alter the publication’s mathematical content.
- Main catalogue entries must link to their respective problem pages, not directly to papers. Problem pages provide both publication formats and links to research materials and verification evidence.
- Make the agent-friendly paper genuinely machine-readable: use UTF-8 Markdown, semantic heading levels, plain selectable prose, explicit LaTeX mathematics, clear theorem statements, textual captions and direct links to figures, exact data and generation code. Do not embed figures or photographs in the agent-friendly paper. Graphics belong in the PDF and separate assets; the Markdown contains the information needed to reconstruct them when scientifically relevant. Preserve relevant exact values, hypotheses, definitions, indexing conventions, provenance and verification status in text; do not make a reader or agent reconstruct critical information from an image or PDF layout.
- Add a concise agent-reading note to the root and problem READMEs and maintain the root [llms.txt](llms.txt) index with direct raw Markdown, verification and evidence links. Never substitute catalogue summaries or extracted PDF text for the canonical source when it is available. If source, audit or verifier disagree, report the discrepancy rather than upgrading a claim.
- Keep navigation links descriptive, stable and resolvable. Link directly to relevant verifiers, audit reports, data and figure-generation code when useful. Preserve immutable historical references and avoid duplicating mathematical content in ways that can drift.

### Italic typography

- Main paper titles: STIX Two Text Semibold Italic (600).
- Section headings: STIX Two Text Bold (700), upright.
- Subheadings: STIX Two Text Regular Italic (400).
- Figure captions: STIX Two Text Regular Italic (400), including the figure label; retain the restrained accent color.
- Body text: STIX Two Text Regular (400), upright, except where semantic emphasis or mathematical notation calls for italics.
- Preserve the existing palette, spacing, grid, mathematical notation, and publication design standards. Apply these rules through the deterministic typesetter, not arbitrary manual formatting.

Use italics deliberately to establish an elegant editorial identity while maintaining readability and a clear visual hierarchy. The semantic Markdown heading hierarchy must remain intact; PDF-specific presentation is handled by the typesetter.

## Paper style · Combo 01

Use this style for new papers and paper revisions.

| Element | Typeface |
| --- | --- |
| Main paper title | STIX Two Text — Semibold Italic (600) |
| Body | STIX Two Text — Regular (400), upright |
| Mathematics | STIX Two Math |
| Section headings | STIX Two Text — Bold (700), upright |
| Subheadings | STIX Two Text — Regular Italic (400) |
| Figure captions | STIX Two Text — Regular Italic (400) |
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
- Use STIX Two Text Semibold Italic for a compact, grammatically balanced title (about 27–30 pt), Inter for linked author/date metadata and quiet running heads, upright STIX Two Text Bold for section headings (15 pt), and STIX Two Text Regular Italic for subheadings (12.4 pt) and figure captions (10.4 pt). Body prose remains upright regular.
- Use Deep Ink for prose and mathematics, Cobalt Blue for links and restrained accents, Slate Gray for metadata, and a light neutral hairline (#D6DCE5). Soft Paper remains the page background; no opaque white boxes.
- Set displayed equations as native vector mathematics using STIX Two Math, with compatible scalable delimiter glyphs only where necessary. Use real italic variables, upright operators, subscripts, superscripts and consistent display-sized fractions. Allow about 9.5 pt of whitespace above and below each mathematical display. Center mathematical displays and align equation tags at the right margin; keep the introducing sentence with its equation.
- Differentiate theorem statements with typography and a thin accent rule, not heavy panels. Keep headings with the following content, prevent widows and orphans, and prefer logical section boundaries for page breaks.
- Use hanging numbered references, live citation and equation cross-links, linked author names and handles, unobtrusive running headers, numbered footers, and PDF bookmarks. Render commands in JetBrains Mono and keep links readable.
- Preserve the original research claims, proof scope, numerical values, references, and acknowledgment. Typographic improvements must not silently revise mathematical content or evidence status.
- Before committing a paper, render every page; check glyph coverage, equation legibility, text/annotation bounds, color continuity, hyperlinks, page breaks, and absence of raster equation images. Verify the prose against its source.
- The [IRDCS typesetter](problems/irdcs/typeset_paper.py) is the reference implementation. It builds from the Markdown source, uses pinned font blobs, and requires Python with reportlab, matplotlib, and fonttools. Run it from any working directory.

Design references: [Practical Typography — key rules](https://practicaltypography.com/summary-of-key-rules.html); [Ten simple rules for typographically appealing scientific texts](https://doi.org/10.1371/journal.pcbi.1008458).

### Canonical paper references and deterministic builds

The approved [IRDCS paper (PDF)](problems/irdcs/IRDCS-paper.pdf) is the canonical visual reference for Combo 01. Its canonical text source, [Paper (agent-friendly)](problems/irdcs/IRDCS-paper.md), [typesetter](problems/irdcs/typeset_paper.py), and [pinned build requirements](problems/irdcs/paper-requirements.txt) are the reference implementation. The [approved spacing revision](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/af74835f19ddf7796740d55e460a63fd7f310b52/problems/irdcs/IRDCS-paper.pdf) is an immutable historical spacing reference; the current italic typography standard takes precedence.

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

- For unchanged source, use the non-mutating check alone: `python problems/irdcs/typeset_paper.py --check`. It builds twice with different hash seeds and requires both outputs to match the committed reference PDF and all referenced SVG figures exactly. A mismatch is a failed build, not a reason to silently overwrite the reference. For intentional content or design revisions, review the new PDF before approving a replacement, then run the same check.
- Render every page and compare against the approved reference when the source has not changed. For deliberate edits, inspect the differences and verify all non-target content remains intact. Do not claim cross-platform byte reproducibility unless separately tested. Design changes and reference changes require explicit maintainer approval.

### Scientific figures and visualizations

Actively consider opportunities to communicate mathematical and scientific concepts, results, mechanisms and evidence visually. A visualization is part of the scientific argument or explanation, not decoration.

The following inventory is deliberately non-exhaustive. Select, combine, adapt, or invent methods suited to the research rather than limiting the paper to these examples:

- Function plots, distributions, statistical charts and numerical tables.
- Bounds, uncertainty intervals, convergence curves, comparative results and candidate optima.
- Geometric constructions, proof diagrams, cross-sections and structural illustrations.
- Heatmaps, contour maps, 3D surfaces, vector fields and phase portraits.
- Networks, graph diagrams, simulation states or sequences, and scientific illustrations.
- Any other representation that provides meaningful mathematical or scientific insight.

Include a figure only when it is necessary or substantially improves comprehension, intuition, interpretation, verification, or communication. A paper may contain many figures, one figure, or none. There is no figure quota. Do not force a chart, table, or diagram onto content better expressed in prose or equations.

#### Tools and scientific integrity

- Use appropriate tools actively: Python, Matplotlib, NumPy, SciPy, SymPy, ReportLab, SVG, TikZ/PGFPlots, Graphviz, numerical solvers, or other relevant rendering and scientific software. These are examples, not mandatory tools. Choose by suitability, accuracy, and reproducibility.
- Derive quantitative figures from authentic research data, exact definitions, proof certificates, verified examples, or documented simulations. Never fabricate data or use an image-generation model to draw quantitative plots, precise geometry, scientific evidence, or proof diagrams.
- Clearly distinguish proven results, computational evidence, approximations, conjectures, and illustrative examples. Label axes, units, scales, parameters, uncertainty and legends whenever applicable; state assumptions and data provenance in captions or accompanying text.
- Preserve the figure-generation source beside its research materials. Prefer native vector output (SVG/PDF) and live/vector mathematical notation; use high-resolution raster output only when the subject warrants it. Set deterministic seeds and pin all relevant data, fonts, software and rendering parameters.
- Keep scientific figures reproducible as part of the paper build. On unchanged inputs, compare figure assets byte for byte as well as the final PDF. Any stochastic experiment must have a documented seed and reproducible configuration.

#### Visual integration and quality control

- Follow Combo 01: STIX Two mathematics and text, Inter labels and metadata, Soft Paper, Deep Ink, Cobalt Blue and Slate Gray. Use subtle tints and restrained additional colors only when scientifically meaningful; distinguish series with shape, line style or annotation as well as color when needed.
- Match the paper's grid, line weights, type scale, caption hierarchy, margins, and whitespace. Avoid cramped labels, unnecessary frames, gratuitous gradients, overplotting, visual clutter and mismatched backgrounds. Use transparent backgrounds within the PDF; standalone SVG figures may use the exact Soft Paper background for legibility in light and dark viewers.
- Prefer readable proportions, carefully aligned axes, appropriate tick density, meaningful legends and self-contained captions. Avoid misleading scales or decorative embellishments. Number figures consistently and place them near the relevant discussion in the PDF, with enough space to remain legible. In the agent-friendly source, use plain Figure N captions followed by a direct vector-asset link and exact data provenance; the typesetter inserts the vector drawings automatically.
- Use the available analysis, plotting and rendering tools to inspect actual outputs, not just their source code. Review every page and figure at reading size and magnified scale; check clipping, glyphs, mathematical accuracy, color contrast, spacing, and data coverage. Iterate when necessary, and never approve a visually appealing but scientifically misleading figure.
- The [IRDCS paper](problems/irdcs/IRDCS-paper.pdf) provides two approved examples: [certificate functions](problems/irdcs/figures/certificate-functions.svg) and [a verified finite-cover incidence diagram](problems/irdcs/figures/finite-cover.svg). Their [figure-generation code](problems/irdcs/paper_figures.py) reads the actual verifier data and renders the same vector drawings for PDF and SVG. Reuse these visual principles, not necessarily their layouts or plot types.

Scientific substance, clarity, and visual elegance are joint priorities. Choose the most effective representation for the subject, even when it does not appear in this inventory.
