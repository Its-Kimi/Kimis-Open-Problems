# Publication design · K.O.P.

The visual identity and deterministic typesetting standard for all papers, scientific figures and publication assets. For research scope, verification, status labels, repository structure and navigation, follow [AGENTS.md](AGENTS.md). Design must never change the meaning or evidence status of a result. Apply the [repository-wide scalability policy](AGENTS.md#repository-wide-scalability): reuse shared design tokens, generators, layouts and deterministic build infrastructure; parameterize content-dependent variations rather than duplicating visual systems. Test representative growth cases without compromising the approved visual identity or scientific integrity.

## Excellence beyond the written rules

The publication standard is not simply to pass a checklist or produce something that functions. Aim for exceptional scientific communication: clear, coherent, legible, restrained, precise and thoughtfully executed. These rules establish a floor, not the full extent of good judgment. Proactively notice and resolve avoidable visual, editorial and usability defects even when they are not explicitly listed.

A mathematically correct equation in a code box, for example, may convey the same information as proper LaTeX, but it is not an acceptable reader-facing presentation. Similarly, inconvenient line breaks, misaligned badges, inconsistent notation, awkward spacing, broken cross-references, clipped labels and hard-to-read tables deserve attention even when they do not prevent access to the result. Inspect the work as a reader, at normal reading size and relevant narrower widths. Prefer the most effective professional solution rather than the first acceptable one; refine it when a meaningful improvement is available.

Quality is not decoration, complexity, or perfectionism without purpose. Preserve scientific meaning, the approved visual identity, accessibility, reproducibility and literal evidence. Respect the authorized scope and the maintainer's approval requirements for changing design standards. Identify worthwhile improvements outside that scope rather than silently redesigning unrelated material. If a necessary quality check is unavailable, state the limitation instead of declaring the work fully validated.

## Mandatory two-pass design review

Before starting any task, read the current DESIGN.md and AGENTS.md in full and verify the applicable rules and starting state twice before acting. For visual or publication work, inspect the current rendered reference, source and dependencies. Double-check the proposed approach against all applicable design, evidence and excellence standards before editing; explicitly look for omissions, scope errors, mathematical notation problems and downstream effects.

After editing, perform a second independent review of the diff and actual rendered result, not only a source inspection. Check equations, narrow layouts, link targets, typography and preservation of the underlying research. Fix detected problems before committing. If a renderer or required check is unavailable, state that limitation rather than claiming visual verification.

## Design system map

| Surface | Authoritative implementation or reference |
| --- | --- |
| Collection catalogue, labels, publication navigation, agent disclosure | [navigation.py](scripts/navigation.py), [generate_badges.py](scripts/generate_badges.py), [root README](README.md) |
| Per-problem reading flow | [problem-page reference](problems/irdcs/README.md), generated blocks defined in [AGENTS.md](AGENTS.md#deterministic-status-badge-generation) |
| Badge colors, sizes, separators, accessibility and SVG generation | [badge generator](scripts/generate_badges.py); see [catalogue status presentation](#catalogue-status-presentation) |
| Mathematical notation on GitHub | [GitHub mathematical notation](#github-mathematical-notation) |
| Paper typography, layout, colors, build and scientific figures | [Combo 01](#paper-style--combo-01), canonical paper and pinned typesetter below |

These surfaces form one collection identity. Reuse shared patterns rather than styling each new problem separately. For any new custom element, record its role, exact visual behavior and authoritative implementation here; put data, evidence, structural contracts and validation in AGENTS.md. Treat the generator and approved rendered references as the actual implementation, not approximate copied examples.

## Human-first repository UX

Design for the reader's task, not the repository's internal implementation. The root README opens with the collection title, one concise description, compact navigation and the visual catalogue. Keep machine-specific instructions, duplicate text-only views and extended citation guidance in closed native GitHub disclosure sections at the end; the canonical raw agent index remains directly accessible in the tree. Keep the essential status-count semantics visible directly below the catalogue in its generated count legend. Use “completed / investigated” for research extensions, “formally verified / completed” for extension Lean coverage, and state that the original problem and its Lean verification are assessed independently. The approved exact sentence is the LEGEND constant in [navigation.py](scripts/navigation.py); do not change the counting semantics.

Problem pages open with authorship, direct publication links and the original question and main result. Use a consistent attribution pattern: Author (GitHub · X/Twitter), with each available platform label independently hyperlinked. Omit unavailable profiles rather than inventing links; do not use an unlabeled author-name link as a substitute for a platform label. Make **Paper (PDF)** the bold primary publication link and **Paper (Markdown)** the secondary, human-readable alternative (or **Paper + extensions (PDF)** and **Paper + extensions (Markdown)** when the resource inventory explicitly records extension coverage), with Catalogue first and Verification audit when available. Separate inline navigation links with a middle dot surrounded by spaces. Generate those links from the resource inventory; omit absent optional resources without dead links, separators or placeholders. On a second compact line, generate section jumps in reading order (Main result, Extensions, Verification, Research materials), including only existing headings. Keep the primary theorem and its qualifications in the default visible flow. Show important conclusions, actual evidence links and material limitations without requiring expansion. Put lengthy supporting inventories and per-objective technical detail behind clearly labeled `<details>` sections when useful; keep stable heading anchors outside disclosures. End the page with a closed disclosure labeled “For agents and automated readers” containing the generated raw-resource navigation and text-only status summary. Keep this final section after all human-facing content. The root disclosure contains the full text-only catalogue and raw agent index; llms.txt remains uncollapsed and contains generated per-problem resource sections. Do not hide necessary scientific qualifications, attribution or license scope behind agent-only navigation.

Use native GitHub Markdown, simple links, real headings and native disclosures rather than decorative HTML, duplicated buttons or custom navigation that depends on JavaScript. Avoid redundant navigation, large hero graphics and empty sections. Preserve semantic order and accessibility in narrow layouts, light and dark themes, raw Markdown and text-only extraction. As the collection grows, keep the same compact catalogue and put problem-specific detail in the problem entry rather than the root. Review the rendered result as a first-time visitor looking for a result, a researcher checking evidence, a contributor and an automated reader.

### Research revision presentation

For problems with multiple archived manuscripts, use a compact research revision index linked from the problem's Research materials section. Show the **Latest archived revision** of each distinct research lineage first, with a descriptive title linked to its exact manuscript or dossier section and a concise scope qualification. Keep original version IDs as secondary provenance, never as the primary link label. Place earlier revisions and supporting dependencies below, using concise descriptive links and progressive disclosure when the history is long. Use ordinary bold text for the latest label, not a green proof-status badge: recency and scientific verification are independent. Distinguish the latest archive from the current published paper and later formal-verification milestones. Do not edit historical source text merely to change a display title. Follow [AGENTS.md](AGENTS.md#research-revisions-and-latest-version-tracking).

## Catalogue status presentation

The [parameterized badge generator](scripts/generate_badges.py) is the authoritative implementation of the custom status SVG system. Use a 20 px borderless rounded capsule, 11 px system-ui typography and muted tinted fills with readable foregrounds: green (Resolved), warm orange (Partial), blue (Open) and neutral gray (no applicable verification). Both light and dark themes are mandatory. The palette is defined once in OKLCH, with deterministic matching sRGB hex fallbacks emitted before each OKLCH CSS declaration and as baseline SVG presentation attributes. Do not rely on OKLCH-only declarations or an outer stroke. Keep the colors within the sRGB gamut and require at least 4.5:1 foreground/background contrast in both themes. Retain the original standalone SVGs as visual references. Use a neutral capsule for scoped em-dash states; do not imply that missing formalization is a successful proof.

Put the scope, status and applicable count inside a single SVG, separated by subtle low-opacity internal rules. No outer outline, shadow or glow. The research status badge has no scope or count; the Extensions column contains the research status and completion count; the Lean cell stacks Main and Extensions capsules with the established-only coverage count in the latter. Keep scope text slightly lighter than status text, use tabular numerals, automatically size the width to its segments, and maintain sufficient padding. The entire capsule is one linked image with a meaningful text alternative. For extractors that omit image alt text, retain the generated image-independent catalogue in the root README and agent index as specified in [AGENTS.md](AGENTS.md#image-independent-agent-access). Never put counts or scope labels in external subscript text. Use the existing five-column catalogue and align the Lean badges at their leading edges. For a problem with no investigated extensions, show only the unscoped main Lean badge and an em dash in Extensions.

Generate the badges from per-problem status metadata; do not draw one file for every possible combination. Only generate the variants that are used. The output must be deterministic and require no network, JavaScript, or external image service. Test the generator and run its non-mutating `--check` before committing. Inspect the actual SVGs in light and dark themes, including multi-digit counts and narrow table layouts. Test the fallback palette by removing the OKLCH declarations; ensure fill, text, contrast, status meaning and geometry remain consistent. Keep deterministic color conversion in the shared generator, not in manually maintained duplicated palettes. Prefer compact intrinsic widths, let narrow tables scroll or scale images proportionally rather than separating or clipping labels, and avoid additional columns, nested tables or decorative elements. Follow the [independent counting policy](AGENTS.md#independent-extension-counts) and [Lean verification scopes](AGENTS.md#lean-verification-scopes).

## GitHub mathematical notation

Apply to all reader-facing Markdown, including research dossiers and supplementary manuscripts.

- Use standalone display blocks with opening and closing double-dollar delimiters on their own lines and blank lines around each block. Use dollar-delimited inline mathematics outside literal code.
- Do not use fenced code blocks or monospaced text boxes for reader-facing equations, vectors, polynomial coefficient lists, symbolic definitions, or mathematical inequalities. Convert them to readable LaTeX displays (with subscripts, powers, fractions and standard symbols). Use separate compact displays or short labeled groups for long coefficient tuples; use a multiline math environment only when necessary. Keep executable code, commands, exact serialized data and verification logs literal and unchanged.
- Do not use LaTeX tags in GitHub-facing displays: preserve equation numbers in adjacent prose (e.g. **Equation (6).**) or a simple mathematical number. Avoid renderer-dependent alignment tables when separate compact displays are sufficient. Split long multi-equation displays at meaningful mathematical boundaries; never change the formulas or the referenced equation numbers.
- Check the actual rendered math, particularly numbered displays, long formulas, narrow widths, and light/dark mode. Verify the raw math remains correct and machine-readable. Preserve fenced source code, archived data and original archive bytes.
- PDF typesetting may retain native right-aligned equation tags; the canonical Markdown and PDF must remain mathematically consistent. Do not copy PDF-only layout into a GitHub display.

## Paper style · Combo 01

Use this style for new papers and paper revisions. Maintain the repository’s established visual identity, including its existing SVG status labels. For label semantics and navigation, see [AGENTS.md](AGENTS.md#catalogue-and-status-policy).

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

### Italic typography

- Main paper titles: STIX Two Text Semibold Italic (600).
- Section headings: STIX Two Text Bold (700), upright.
- Subheadings: STIX Two Text Regular Italic (400).
- Figure captions: STIX Two Text Regular Italic (400), including the figure label; retain the restrained accent color.
- Body text: STIX Two Text Regular (400), upright, except where semantic emphasis or mathematical notation calls for italics.
- Preserve the existing palette, spacing, grid, mathematical notation, and publication design standards. Apply these rules through the deterministic typesetter, not arbitrary manual formatting.

Use italics deliberately to establish an elegant editorial identity while maintaining readability and a clear visual hierarchy. The semantic Markdown heading hierarchy must remain intact; PDF-specific presentation is handled by the typesetter.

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

The approved [IRDCS paper (PDF)](problems/irdcs/IRDCS-paper.pdf) is the canonical visual reference for Combo 01. Its canonical text source, [Paper (Markdown)](problems/irdcs/IRDCS-paper.md), [typesetter](problems/irdcs/typeset_paper.py), and [pinned build requirements](problems/irdcs/paper-requirements.txt) are the reference implementation. The [approved spacing revision](https://github.com/Its-Kimi/Kimis-Open-Problems/blob/316b95d0376b6f08da902189e436ba4dbc04bca3/problems/irdcs/IRDCS-paper.pdf) is an immutable historical spacing reference; the current italic typography standard takes precedence.

- Before creating or revising any paper, inspect the canonical PDF at normal reading size and compare its title, metadata, margins, line heights, whitespace, equations, theorem treatments, references, headers, footers, and page-break rhythm. Do not invent a new layout or vary the style between papers. The content determines pagination; the design rules remain fixed.
- Additional approved papers may be listed here as references for other layouts or mathematical structures. Record their immutable commit links and what each demonstrates. Never treat an arbitrary draft as a reference or silently replace an approved reference.
- Extend or generalize the reference typesetter for new papers when necessary; keep the shared design constants and deterministic behavior. Do not copy IRDCS-specific title breaks or section breaks into unrelated papers.
- Publication categories are editorial descriptions of the contribution, independent of the verification method. Use the mathematical or scientific field or topic as the first-page label, preferably the registered field in status.json. Do not use generic document-type labels such as “Research article” or “Mathematical proof”, or infer a computational label from the verification method. Preserve approved historical publications unless their revision is requested. Exact certificate checking, computer-assisted discovery, or Lean verification alone does not make an article computational research. The canonical Markdown metadata supplies the first-page category and PDF subject; never inherit a category from another paper. For the shared builder, write the metadata as `Author (linked platform labels) | date | category`; multiple authors are separated by semicolons, and profiles are optional. [paper_metadata.py](scripts/paper_metadata.py) validates distinct author identities and links. PDF Author metadata contains names only, not profile labels or handles. The existing IRDCS adapter retains its approved historical metadata format. The generic renderer preserves the standard outer spacing of equation groups and uses compact internal spacing for adjacent displays, keeping consecutive equations together when the group fits a page.
- Shared Combo 01 fonts, vector mathematics, page geometry and typography are implemented in [paper_style.py](scripts/paper_style.py). New text-and-math manuscripts may use [typeset_paper.py](scripts/typeset_paper.py), with a canonical Markdown source, explicit PDF destination and optional running title. It supports semantic headings, paragraphs, inline and display mathematics, emphasis, links, theorem statements, command fences and numbered references; unsupported formats require an explicit renderer extension rather than silent content loss. Use the same pinned requirements as the IRDCS reference. For example, from the repository root:

```sh
python scripts/typeset_paper.py --source problems/latin-square-transversals/latin-square-transversals-paper.md --output problems/latin-square-transversals/latin-square-transversals-paper.pdf
python scripts/typeset_paper.py --source problems/latin-square-transversals/latin-square-transversals-paper.md --output problems/latin-square-transversals/latin-square-transversals-paper.pdf --check
```

  The check builds in separate processes with different hash seeds and compares both outputs to the published PDF. The IRDCS-specific adapter retains its approved figure and manuscript behavior.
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
