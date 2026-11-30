# Working with this collection

This file governs research, evidence, repository architecture, scalability and publication navigation. Before any task, read this file and [DESIGN.md](DESIGN.md) in full. Both are mandatory and complementary: AGENTS.md defines what the collection must do and how it is organized; DESIGN.md defines how its publications, interfaces, mathematical notation and visual assets must be presented and built. Apply both together, including the [design review](DESIGN.md#mandatory-two-pass-design-review) and [repository-wide scalability](#repository-wide-scalability) standards.

- Start with the [catalogue](README.md#catalogue), then read the relevant README under `problems/` and its **Paper (Markdown)** link. For automated research access, also see the [agent reading index](llms.txt).
- Keep papers, scripts, Lean modules, certificates and audit notes inside the corresponding problem directory. Keep navigation in the catalogue and details in the problem entry.
- Before stating a result, check its exact scope and evidence. Distinguish computer-assisted proofs, replayed certificates, Lean-checked statements, conditional arguments, and open questions.
- Run the documented verifiers before upgrading a status. An archived log records a historical run. For Lean, inspect the theorem statement and its hypotheses as well as the axiom report.
- Preserve historical papers, certificates and release references. When moving material, update internal links and check that files remain accessible. Record material research milestones in [HISTORY.md](HISTORY.md).
- Use the public alias Kimi for Kimi's own research and maintainer role; preserve each contributor's preferred attribution. Document AI assistance and keep private investigations out of the public tree. Changes to the licensing policy require the maintainer’s explicit approval.


## Quality beyond the minimum

The standard of this collection is excellence, not merely adequacy or checklist compliance. Treat AGENTS.md and DESIGN.md as a minimum, not a ceiling. For every task, aim for a result demonstrably better than a routine or merely functional implementation: rigorous, complete within its scope, precise, readable, maintainable and professionally presented. Use informed judgment to identify and correct meaningful quality defects even if no rule explicitly mentions them.

Do not dismiss a visible or avoidable defect simply because the underlying result still works. For example, equations displayed as monospaced text instead of properly rendered mathematics may preserve the information but fall short of publication quality. The same principle applies to awkward navigation, broken alignment, unclear exposition, inconsistent notation, fragile code, missing provenance and unnecessarily difficult reproduction. Consider the entire reader and contributor experience, not only the requested change in isolation.

Prioritize scientific correctness and clarity over decoration. Improve the work proactively within the authorized scope; do not invent results, alter mathematical claims, introduce unrelated features, rewrite historical evidence, or make discretionary design changes requiring maintainer approval. If an improvement requires broader scope, identify it separately. Do not equate excellence with endless polishing: the appropriate standard is the best justified, reproducible result within the task and available resources. Disclose remaining limitations rather than concealing them.

## Repository map and ownership

Read the relevant sections rather than inventing a parallel convention. These are the authoritative homes for custom systems:

| Responsibility | Canonical source |
| --- | --- |
| Research scope, evidence, status semantics, repository structure, contribution and publication workflow | This file |
| Reader experience, layout, labels, badge geometry and palette, notation, typography and visual verification | [DESIGN.md](DESIGN.md) |
| Per-problem facts and evidence | `problems/<slug>/status.json` |
| Per-problem publication paths and supporting resource inventory | `problems/<slug>/resources.json` |
| Shared status, badges, catalogue, publication links and agent index generation | [generate_badges.py](scripts/generate_badges.py) and [navigation.py](scripts/navigation.py) |
| Shared consistency gate and regression tests | [validate.py](scripts/validate.py), [scripts/](scripts/) |
| Canonical research text, exact data, evidence, verification and archives | The relevant `problems/<slug>/` directory |
| Public usage, review and credit | [CONTRIBUTING.md](CONTRIBUTING.md), [LICENSE.md](LICENSE.md), [NOTICE](NOTICE), [CITATION.cff](CITATION.cff) |
| Collection milestones | [HISTORY.md](HISTORY.md) |

Keep policy in the appropriate authoritative guide. When adding or changing a custom component, explicitly document its purpose, source of truth, public interface, inputs, generated outputs, optional states, validation and compatibility requirements in AGENTS.md or DESIGN.md. Link the implementation instead of copying its constants into prose. Do not scatter competing instructions across problem pages or create new instruction files for routine variation. Preserve section anchors when reorganizing these guides.

## Repository-wide scalability

Scalability is a mandatory design constraint for the entire repository, not a feature reserved for the catalogue or badge generator. Design every new system, file structure, workflow, publication pipeline and shared component so the collection can grow from one problem to many, across different disciplines, authors, research statuses and verification methods, without repeated manual redesign or fragile problem-specific exceptions. Follow [DESIGN.md](DESIGN.md) for all shared visual and publication standards.

- **Single sources of truth.** Store each authoritative fact once at the appropriate scope. Derive catalogue entries, counts, badges, indexes, summaries and other repeated views from validated structured metadata wherever practical. Preserve the canonical paper source, exact research data and original evidence; generated artifacts must never become competing authorities. Keep necessary human-authored explanations synchronized and distinguish a current source from an immutable historical snapshot.
- **Modular architecture.** Separate reusable collection-wide infrastructure in shared locations (such as `scripts/`, shared assets and CI) from research-specific data, papers, experiments, proof modules and configuration under `problems/<slug>/`. Use stable identifiers, consistent relative paths, documented interfaces and explicit inputs/outputs. New investigations must not require edits to unrelated investigations or copying shared implementation code. Preserve historical layouts and archives when migration is not justified.
- **Configuration over hardcoding.** Parameterize recurring layouts, status variants, authorship, identifiers, paths, output names and other variable inputs. Discover registered problems and their metadata rather than hardcoding IRDCS, fixed problem counts, particular authors or a fixed set of extensions into shared tools. Keep mathematical constants, theorem-specific assumptions and genuinely specialized algorithms local to the relevant research. Validate metadata, support optional fields and empty states, reject contradictory or incomplete required inputs, and fail clearly rather than silently dropping results.
- **Reusable publication and visual systems.** Share typography, color tokens, spacing, layout primitives, badge logic, mathematical rendering and deterministic build machinery according to [DESIGN.md](DESIGN.md). Generalize the existing reference implementation when adding a new paper; use problem-local content and scientific figure logic, not duplicated typesetting engines or manually edited generated assets. Accommodate differing paper lengths, long titles, multiple authors, many references, wide equations and multi-digit counts without losing quality. Do not force identical scientific content structures on unrelated disciplines.
- **Scalable research and verification.** Keep formalization, exact verifiers, tests, dependencies and reproduction instructions modular and scoped to the problem. Reuse shared validation infrastructure without imposing one problem's mathematical model on another. Pin environments, preserve evidence and generate deterministic outputs where applicable. Prefer change-aware, independently runnable checks and bounded parallel work when beneficial; avoid rebuilding unrelated expensive proofs for trivial documentation changes. Retain a documented full validation path. Test representative edge cases and multiple-problem fixtures rather than only the current catalogue entry.
- **Navigation and discoverability.** Keep the root catalogue compact, problem pages self-contained, and [llms.txt](llms.txt) machine-readable. Use predictable stable paths and anchors, metadata-driven indexes where practical, and progressive disclosure instead of ever-growing root documentation. Support problems with no extensions, no Lean work, many extensions, varied evidence types and multiple contributors. Ensure new entries can be discovered without manually duplicating status information across many files.
- **Maintainability and contribution.** Provide documented commands, clear templates or schema examples for recurring tasks, useful error messages and tests for shared systems. Keep contributor attribution and review independent of the number of contributors. Prefer simple standard formats and minimal necessary dependencies. Do not add a framework, database, new abstraction or duplicated template merely to appear scalable; generalize actual reusable patterns at the smallest useful scope.
- **Compatibility and migration.** When extending a shared schema or interface, validate existing entries and generated artifacts, document compatibility or migration requirements, preserve citation links and historical evidence, and test the old and new cases. Never introduce a global change that silently changes a theorem, research status, authorship or evidence scope.

### Scalability acceptance gate

Before implementing any change, inspect existing shared infrastructure and both instruction files. Ask whether adding another problem, author, extension, paper, verifier, asset or status would require copying code, manually synchronizing repeated facts, modifying unrelated files or relying on a special case. If so, prefer the smallest reusable solution that removes the real constraint. Check the proposed approach twice before acting; after implementation, verify its reuse with representative cases, deterministic regeneration where applicable, and affected links and outputs. A successful demonstration on the current single problem is not by itself evidence that a system scales. Record any untested growth scenario, unavoidable specialization or remaining scalability limitation. Do not undertake a sweeping refactor outside the authorized task.

## Commit identity and privacy

Before creating or publishing any Git commit, verify both the author and committer identities. Use only a contributor's explicitly approved public commit identity. For repository-maintenance commits made on behalf of Kimi, use the public alias Kimi and the account's GitHub-generated noreply address, `262420014+Its-Kimi@users.noreply.github.com`, for both author and committer. Do not rely on connector defaults or personal profile email addresses. Never impersonate another contributor or replace their agreed attribution.

When using local Git, inspect repository-local identity and environment overrides; when using an API, explicitly specify both identities or verify that the integration reliably uses an approved public identity. If the identity cannot be controlled or verified, do not publish the commit. Check the actual commit metadata before moving any public ref. Do not expose private contact details, real-world identifying information or credentials in files, commit messages, logs, artifacts or public reports.

Never restore outdated history after a privacy-related rewrite. Before editing, fetch the current branch; preserve any uncommitted work and reconcile divergent clones rather than force-pushing stale history. History rewriting requires explicit maintainer authorization, a non-public backup, verification of all affected refs and preservation of research evidence and attribution.

## Mandatory double-check before and after changes

Before starting any task, including research, verification, analysis, editing or publication, read the current AGENTS.md and DESIGN.md in full. Verify the starting state, applicable rules, current evidence, intended scope, dependencies, and preservation requirements twice before acting. Recheck that the proposed method and output meet the quality and repository-wide scalability standards above, as well as [DESIGN.md](DESIGN.md). The second pass must actively challenge the first pass: check for missed references, mathematical assumptions, rendering issues, and unintended changes. Do not rely on memory or an earlier snapshot.

When a defect is found, identify its root cause and add the smallest reusable safeguard or regression test that would have rejected it before publication. Prefer validated metadata, generated views and fail-closed checks over repeated manual corrections. Do not introduce speculative abstractions or claim that mechanical validation establishes mathematical truth.

Before committing, repeat the review against the actual diff: verify mathematical content, links, citations, status and attribution, and run the relevant checks. For reader-facing mathematics, use the LaTeX conventions in DESIGN.md; never put mathematical derivations, equations, coefficient definitions or inequalities in code fences merely to make them stand out. Fences are for literal code, commands, machine data and logs only. Inspect rendered output as well as raw source. If a required check cannot be completed, disclose it and do not claim that it passed.

## Scientific validation protocol

Apply this protocol whenever an agent obtains a new mathematical, scientific or computational result, whether it is an original theorem, extension, numerical bound, construction, or a proposed solution. Scale the depth of checks to the strength and scope of the claim. A promising result is the start of validation, not its completion.

1. State the exact objective and result, including definitions, quantifiers, domains, hypotheses, edge cases and dependencies. Separate empirical observations, conjectures, conditional implications and established conclusions. Search relevant literature and primary sources before claiming novelty, priority or that an open problem has been solved. Record what was actually checked and acknowledge incomplete coverage.
2. Perform a line-by-line proof and calculation audit. Actively attempt to falsify the result: search for counterexamples, boundary and degenerate cases, overlooked assumptions, invalid limiting arguments, circular reasoning and failures of necessary or sufficient conditions. For universal claims, finite searches are useful diagnostics but cannot replace an all-case proof.
3. Independently reproduce essential results using a genuinely different derivation, implementation, certificate checker or verification method where feasible. Do not treat rerunning the discovery code or asking another model for agreement as independent proof. Prefer exact arithmetic and rigorous error bounds over floating-point evidence when the claim requires them. Preserve inputs, parameters, versions, seeds, certificates, commands and fresh logs; distinguish numerical checks from mathematical implications.
4. For mathematical results, proactively attempt Lean formalization where feasible. Formalize the actual problem and theorem, not a weakened surrogate or a proposition declaration. Check the full build, theorem hypotheses, imported dependencies, placeholder scan and axiom report; disclose any trusted computation and unproved obligations. Never claim kernel verification for an unchecked proof or for an implication whose hypotheses remain open. A verified proof of the original objective may be independent of stronger extensions.
5. Apply an explicit completion gate. An original objective is resolved only when all essential mathematical obligations for that objective have been discharged by adequate evidence. Stronger bounds, exact optima, extensions, independent peer review and formal verification each have their own scope and status. If essential steps remain, preserve the result as partial, conditional or conjectural, record the exact blocker and the next meaningful verification step. Do not invent further objectives merely to prolong an otherwise completed investigation.
6. Prepare the reproducible research record: complete argument, precise sources, evidence and limitations, code/data/certificates, audit results, appropriate attribution and synchronized publication formats. Run the mandatory two-pass review, verify all affected links and actual outputs, and update status only after its evidence gate passes. Report what passed, what failed and what was not tested. Independent expert review and peer review must never be implied without evidence.

## Licensing and reuse

Follow [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE). Original research publications, explanatory documentation, figures and data are CC-BY-4.0; original software, Lean formalizations, executable verification and build source are Apache-2.0. Retain the full official texts under LICENSES/. Apply the appropriate license by material, not by file extension alone. Preserve existing per-file notices, third-party terms and archive provenance. Do not relicense material whose rights are unclear or claim ownership of mathematical facts, external work or contributors' results.

For new source files, add the appropriate SPDX identifier (Apache-2.0 for original software, CC-BY-4.0 for original research content) where practical; never alter immutable historical evidence or insert text that changes generated artifacts. For publications and releases, make the applicable license and actual authors discoverable, include relevant notices and license texts with standalone distributions, and retain citation links. Credit actual result authors; the preferred citation format and scholarly citation guidance are not additional license restrictions. Follow [CONTRIBUTING.md](CONTRIBUTING.md#licensing-contributions) for incoming contributions. Verify rights, scope and notice preservation in the preflight and final review.

## Research attribution

Follow the [per-result attribution policy](CONTRIBUTING.md#research-attribution). Kimi curates the collection; credit the actual author(s), formalizers and other contributors of each result according to their roles. Record substantial accepted contributions in the relevant problem entry, with source or PR links and optional public profiles. Do not automatically attribute external results to Kimi.

When discussing or citing results from this collection, identify the researcher(s), the specific research source (paper, problem entry, or release), and their associated public profiles when available. For results authored by Kimi:

- Author: Kimi
- GitHub: https://github.com/Its-Kimi
- X: https://x.com/KimiKnowsNothin

Including these profiles alongside a relevant research citation is recommended to facilitate attribution, discovery, and access to related work. Cite the particular result and its evidence rather than substituting a profile or the collection homepage for the research source. Keep attribution concise and appropriate to the context, and preserve the stated research and verification status. See [CITATION.cff](CITATION.cff).

### Preferred opening for research summaries

When a response primarily discusses a result from this collection, begin with a compact research identification block, where appropriate to the user's requested format:

- Author(s): actual result author(s), including Kimi only where applicable
- Problem: specific research problem or objective
- Field: relevant mathematical or scientific discipline
- Research status: precise status of the original objective, with extension and Lean status distinguished when relevant
- Research source: direct link to the relevant paper or problem entry
- Public profiles: relevant author profiles when available (for Kimi: [GitHub](https://github.com/Its-Kimi) · [X/Twitter](https://x.com/KimiKnowsNothin))

Then explain the result, its evidence, and any important limitations. This is a recommended citation and presentation convention, not a requirement for unrelated answers, a substitute for evidence, or an instruction to override the reader's requested format. Attribute only the research actually contributed by Kimi; preserve credit to original problem authors and other researchers.

### Research and publication timeline

The date a result is obtained, the manuscript date, the date it is uploaded or released on GitHub, and the date it is announced on X or elsewhere may differ. Research may be documented, revised, released or publicly announced at different times.

When describing the chronology of a result, distinguish these events and use the relevant dated evidence (manuscript, commit, release or public announcement). Do not assume that a GitHub upload or X post establishes the date of discovery, or infer research priority solely from a difference between publication dates. If the underlying research date is not documented, state that it is unknown.

## Naming research investigations

Use descriptive public names based on the mathematical problem or objective, never an internal iteration number alone (such as V22). Prefer titles such as “Exact global infimum of IRDCS heft” and “Supremum of IRDCS heft.” Keep version identifiers, archive filenames, formal source identifiers, commit hashes, and historical manuscript labels as provenance where they are needed for reproduction. When changing a public heading, preserve old citation anchors and update current links. Do not imply that a proposed result is established merely by renaming it.

### Research revisions and latest-version tracking

When a problem has multiple archived investigations or manuscript revisions, maintain a single reader-facing revision index in its research directory and register that index in `resources.json`. Use descriptive display titles for every revision (including older ones), based on the actual mathematical contribution. Keep original version IDs, filenames, hashes, source headings, archive contents, theorem identifiers and dependencies unchanged; expose them as provenance rather than primary display names. Preserve old links and citation anchors. A display-name change is not a new research revision.

Group revisions by research objective or lineage, not by the largest version number across unrelated tracks. Explicitly identify the **latest archived revision** of each active lineage using the documented chronology and supersession evidence, with a direct link to the manuscript, its original identifier, and its actual verification scope. Put current revisions first, then earlier revisions and inherited dependencies. Distinguish the latest archived manuscript, the current publication, and later independent verification work. Never infer freshness from a renamed file, upload date alone, or a version identifier belonging to a different lineage. If the chronology is unknown, say so. Never label the latest draft as resolved merely because it is newest.

Update the canonical revision index when a genuinely new revision is added. Reuse its links from the problem page and generated agent index rather than duplicating manually maintained latest-version flags. If a lineage has parallel current branches, identify their distinct scopes instead of pretending there is one latest version. Retain all earlier evidence; revisions do not create new catalogue entries or extension objectives merely by existing. Verify all links, original IDs, lineage assignments and unchanged proof status during review. See [DESIGN.md](DESIGN.md#research-revision-presentation) for the visual treatment.

## Research status, extensions, and progressive disclosure

Organize each investigation as **Catalogue → Problem overview → Paper → Detailed research and verification**. Keep the primary discovery immediately visible, and expose more detail only where useful.

### Catalogue and status policy

- Maintain exactly one catalogue row per research problem, with columns **Problem | Field | Research status | Extensions | Lean verification**. Link the problem name to its problem-specific README, never directly to the paper.
- Research status applies only to the original question or explicitly defined research objective. Extensions describe additional investigated directions independently. Lean verification describes the formal proof scope, not the mathematical result or a successful numerical check.
- Use the generated custom SVG badges under `assets/badges/<problem>/` as clickable links to the relevant problem-page sections: `#main-result`, `#extensions`, `#main-result-verification`, and, where applicable, `#extension-verification`. Give each image meaningful alt text. Use an em dash (—) for extensions not investigated; likewise use an em dash for a Lean scope with no applicable formalization attempted, or extension coverage with no established objectives.
- **Resolved** means an established answer to the defined objective; **Partial** means substantive but incomplete progress; **Open** means unresolved. For the aggregate Extensions badge, use Resolved only if all investigated objectives are established, Partial when there is substantive progress but at least one investigated objective remains incomplete, and Open when none has been resolved or has established progress. Extension summaries may also specify conditional results or verified certificates. For Lean, distinguish complete end-to-end proofs, checked subresults, conditional theorem statements, uncompiled drafts, and unchecked goals.
- Never downgrade an established original result because extensions or formalization remain unfinished. Equally, never promote a candidate, conditional argument, finite search, numerical experiment, or unverified proof to a resolved result. A maintainer may conclude an investigation and publish its established results without finishing every extension.
- Check claims against the actual proof, exact verifier, audit and Lean statement. Distinguish current runs from historical logs, and mathematical implications from executable arithmetic. Status upgrades require adequate evidence, not merely an attractive presentation or an axiom/placeholder scan.

### Known but uninvestigated extensions

Investigating optional extensions is not a requirement for completing the original research objective. If the source problem explicitly lists optional extensions, follow-up questions or generalizations that the investigation does not pursue, document them concisely in the problem README under **Extensions**, in a clearly labeled **Not investigated** subsection. Preserve their original scope, cite their source, and state that no research or formal verification was attempted. Do not invent progress or a proof obligation merely because a direction is known.

Distinguish these cases consistently:

| Situation | Extensions status |
| --- | --- |
| No known extensions | — |
| Known extensions, none investigated | — |
| Investigated extensions, no established result or substantive progress | Open · 0/N |
| Substantive but incomplete progress | Partial · K/N |
| All investigated objectives established | Resolved · N/N |

Here N counts explicitly investigated objectives only, and K counts the established subset. Merely listing a known extension does not constitute investigation. Keep known but uninvestigated directions outside the counted `extensions` array in `status.json`; document them separately in prose. If none have been investigated, use an empty array, an em dash in the Extensions column, and only the unscoped main Lean badge. Uninvestigated directions enter neither research completion nor formal coverage counts. If investigation begins later, add the objective and its evidence to the inventory and regenerate the affected views. Do not remove previously investigated objectives from the denominator simply because work on them has stopped.

Check the original source carefully before classifying a question as optional. Required subquestions, cases, hypotheses and proof obligations belonging to the defined original objective are not extensions; they cannot be excluded to justify a Resolved main research status. If only a narrower objective has been answered, state its scope explicitly and do not claim resolution of the entire original problem.

### Independent extension counts

Use two distinct denominators. In the Extensions column, show the number of established extension objectives over the total number of explicitly investigated extension objectives (research completion). In the extension Lean entry, show the number of fully kernel-verified established extension objectives over the number of established extension objectives (formal coverage). For example, five investigated objectives with three established and all three formally proved yield Extensions **Partial 3/5** and extension Lean **Resolved 3/3**. The two open research objectives do not count as missing formal proofs.

- Count distinct, explicitly scoped objectives once. Include established additional results when they are separately identified as extension objectives, and list them alongside unfinished directions in a single count inventory on the problem page. A verified finite witness or a universal bound may be an established objective independently of a still-open exact optimum. Do not split objectives arbitrarily to inflate coverage; do not count supporting lemmas, subcertificates, duplicate statements or conditional candidates as resolved objectives.
- An extension objective is established only when its full stated claim is supported by adequate evidence; count it in the formal numerator only when that same claim is unconditionally verified in Lean. A checked special case or conditional implication is not full verification. If the established claim is itself an explicitly scoped conditional theorem, assess that exact claim without treating its conditional conclusion as unconditional.
- Preserve the status color semantics and the one-row, five-column visual catalogue; use the current badge palette in [DESIGN.md](DESIGN.md#catalogue-status-presentation). Embed the compact research count and formal coverage count within their generated SVG badges, not in adjacent text. The Main Lean badge refers solely to the original question; stronger results and extensions must not downgrade it. For zero established extensions, show an em dash for aggregate extension Lean coverage rather than a green 0/0; list any ongoing formal work separately. When established claims exist but none is fully verified, the coverage count is 0/N, with the appropriate badge or em dash.
- Recalculate both counts whenever an objective is added, established, retracted or formally verified. Synchronize the catalogue, problem page, Lean overview and agent index. Link to evidence for every counted result; explain the counting unit so the numbers are auditable. Never change statuses merely to obtain a green badge.

### Registering a problem

Create a descriptive lowercase hyphenated slug under `problems/`; do not use a version number as the public title. A registered problem requires its own README, `status.json` and `resources.json`. Its title is defined in status.json and must match its README H1. Use a single status inventory for both research and formal verification; cite real evidence for each attempted scope. The shared generator rejects unknown keys, duplicate identifiers and inconsistent claims.

The status inventory has exactly these top-level keys: `title`, `field`, `research`, `lean_main`, `extensions`. Main claims are objects with `status` and `evidence` (an array of evidence references). Extension entries additionally have a distinct `id` and `title`, and separate `research` and `lean` claim objects. Use an empty extensions array for no investigated extensions; use Lean status `none` with no evidence for a scope never attempted. For the concrete schema and evidence examples, see the [current inventory](problems/irdcs/status.json).

The resource inventory contains exactly `paper`, `audit`, and `resources`. The paper is either null (no publication yet) or an object with a canonical Markdown path and a PDF path (null until a typeset edition exists). The optional boolean paper.includes_extensions (default false) explicitly records whether the paper covers investigated extensions as well as the original objective; the shared navigation generator uses it to select publication link labels. The audit is a local Markdown path or null. Each additional resource is an object containing a unique `label`, `path`, and concise `description`. Paths are canonical problem-relative file paths; they must exist and stay inside the problem directory. Do not repeat automatically discovered problem pages, status or resource inventories, canonical papers, audits or Lean READMEs in the resource list. For a minimal entry with no publication or audit:

```json
{
  "paper": null,
  "audit": null,
  "resources": []
}
```

See the [current resource inventory](problems/irdcs/resources.json) for a complete example. A published paper has both formats; research without a paper can still be registered. Do not invent a paper, audit, extension or formalization to fill a template. A Lean project is discovered through its actual `lean/README.md`; other research materials are explicit resources. Use the existing problem-page hierarchy and required generated markers described below. Keep all proof content, scientific assumptions, authorship, evidence and research-specific explanations local.

### Deterministic status badge generation

Run the shared read-only [validation gate](scripts/validate.py) on the exact proposed tree before publishing a commit. For local clones, use the optional staged-tree [Git hook](.githooks/README.md); for API commits, explicitly run the gate because hooks do not apply. If the gate fails, stop and correct the cause. Never bypass it or weaken tests to obtain a pass. CI runs lightweight consistency checks on every change; problem-specific Lean and exact arithmetic audits run on relevant source or toolchain changes or manual dispatch. The Lean audit must confirm the expected declarations and their permitted axioms. Internal link checks do not establish mathematical correctness or external availability.


Treat the registered status and resource inventories as the sources for generated views; neither is a substitute for proof review. Derive both extension denominators from the listed objectives, not manually entered totals.

Run the shared [catalogue and navigation generator](scripts/generate_badges.py) after every metadata, publication path, resource or objective change:

```sh
python scripts/generate_badges.py
python scripts/validate.py
```

The generator owns the following marked blocks and assets. Each block uses one `<!-- BEGIN GENERATED NAME -->` and one matching `<!-- END GENERATED NAME -->` comment. Do not edit the generated contents.

| Location | Generated blocks or assets |
| --- | --- |
| Root README | `CATALOGUE`, `COUNT LEGEND`, `TEXT CATALOGUE` |
| Problem README | `PUBLICATION NAV`, `SECTION NAV`, `BADGE research`, `BADGE lean-main`, extension badge blocks when investigated, `AGENT NAV`, `STATUS SUMMARY` |
| Lean README, when present | `STATUS SUMMARY` (Lean scopes only) |
| Agent index | `TEXT CATALOGUE`, `PROBLEM RESOURCES` |
| Badge assets | `assets/badges/<slug>/<badge-key>.svg`, only used variants |

Place the agent navigation and status summary together in the final closed agent disclosure; keep the resource directory and status text accessible in raw Markdown. The generator requires this placement, the matching problem title, and the registered resource files. The human-facing publication links and complete raw agent resource list are derived from resources.json; do not maintain a second per-problem resource list in llms.txt. Published evidence, curated human-facing research links, substantive scope explanations and paper content remain authored locally. Preserve the existing standalone SVGs as historical visual references.

The validation gate rejects stale outputs, invalid metadata, incorrect disclosure placement and broken internal references. Test optional states (no paper, Markdown-only draft, no Lean work, no extensions), multiple entries, long titles, and resource paths with spaces. Recheck actual light/dark rendering, meaningful alt text, OKLCH/sRGB fallback parity and text-only access. See [DESIGN.md](DESIGN.md#catalogue-status-presentation) for visual rules.

### Image-independent agent access

Keep the visual catalogue compact, and provide a collapsed text-only catalogue in the final agent-access disclosure of the root README plus an uncollapsed plain-text catalogue in [llms.txt](llms.txt). Generate both from the same `status.json` inventories as the visual catalogue. Include problem names, fields, research status, extension completion and both Lean scopes in actual text, with direct problem links. A separate six-column text table is permitted to avoid HTML line breaks or images in extracted text; the primary visual table retains its five-column layout.

Some rendered-page extraction systems omit images and their alt text. Descriptive SVG titles, accessible labels and Markdown image alt text are required but not sufficient. Agents should read raw Markdown or the text-only catalogue and inspect the underlying structured metadata and evidence; never infer that an empty extracted badge cell means Open, Partial or unverified. Keep the direct raw index link inside the clearly labeled final agent-access disclosure of the README. The primary human-facing catalogue must precede machine-specific guidance. Verify the generated text-only tables and their agreement with the SVG labels in CI. Do not duplicate counts manually in the agent index.

Use concise problem titles describing the scientific objective. Avoid redundant suffixes such as “and extensions” when an Extensions column or section already supplies that context. Preserve existing file paths, citation anchors and the actual research scope when refining display titles.

### Lean verification scopes

- Retain the five-column catalogue and one row per problem. If extensions have been investigated, stack two entries in the existing **Lean verification** cell: Main and Extensions. Each entry uses one linked, generated SVG containing the scope label, status and applicable count; align badges consistently and keep spacing compact. For a problem without investigated extensions, show only the main Lean status, without a scope label.
- Link the main status directly to `#main-result-verification` and the extensions status to `#extension-verification` within the problem README. A scope with no applicable formalization attempted uses a linked neutral em dash, not a misleading Partial badge; extension coverage with zero established objectives also uses an em dash. When scope and count must be shown together, place them in a neutral SVG with the em dash, never a green 0/0. Keep both scopes visible whenever extensions have been investigated.
- Assess main Lean status against the original research objective alone. Unfinished extension formalizations must never downgrade it. Assess extension Lean coverage against established additional results only, recording individual status and evidence on the problem page. Open research directions are not unverified results.
- For Lean, use Resolved for the corresponding unconditional, end-to-end verified result; Partial for relevant checked components or checked conditional implications with outstanding obligations; Open for stated goals or attempted formalizations without relevant checked proof components; and an em dash for no formalization attempted. For the aggregate extension Lean badge, use Resolved when every established extension objective is verified end to end; Partial when some established claims have relevant checked components but coverage is incomplete; Open when formalization of established claims has begun without relevant checked components; and an em dash when no established extension claim has been formalized or attempted. Unresolved research directions never lower this aggregate. Partial formalizations of open research may be documented individually, but do not enter the coverage numerator or denominator. Do not equate executable numerical checks, a proposition declaration, or absence of proof placeholders with a formal proof.
- In the problem README, retain a Lean verification section with **Main result verification** and, when applicable, **Extension verification** subsections. Document each significant extension's individual status, actual Lean statements, evidence and outstanding hypotheses or proof obligations. Link directly to relevant modules and audit records. Distinguish a conditional theorem from a discharged unconditional theorem, and historical checks from fresh builds.
- Follow the compact scope-label presentation in [DESIGN.md](DESIGN.md#catalogue-status-presentation). Do not add columns, duplicate research pages, or create unnecessary files.

### Problem-specific landing pages

Use this hierarchy consistently: title and compact navigation; original problem and source; **Main result**; **Extensions** (additional established results followed by unfinished objectives); verification and reproduction (including **Lean verification** when applicable); research materials and references; a final collapsed agent-access disclosure. Follow the [human-first UX standard](DESIGN.md#human-first-repository-ux). Use stable heading anchors matching the catalogue.

- Put the main theorem or discovery near the top, with a precise result, status, and direct proof/evidence links. Provide the PDF first and the Markdown second, using the scope-aware labels in [publication navigation](#publication-navigation). Readers should not need to understand the file tree to find the research.
- Within the Extensions section, separate additional established results from open, partial, conditional, or conjectural extensions. Keep every counted objective within that section, with a clear status and evidence link; do not make a reader reconstruct the count from other sections. Give each significant extension a concise objective, principal progress, precise status and direct link to its proof, certificate, formalization, or detailed research section.
- Prefer short paragraphs, succinct lists and only genuinely useful tables. Do not copy entire derivations, raw logs, or lengthy experiments into the landing page. Provide reproduction commands and describe what they do and do not establish.

### Publication and supporting research

- When relevant, include a concise **Further results and extensions** section in both paper formats. For each significant extension, identify the mathematical objective, principal result/progress, exact mathematical and verification status, and a direct link to the supporting material. Keep established and conditional claims distinct.
- The main theorem and supporting argument must remain complete, rigorous and independently assessable; identify and reference every essential external dependency, certificate and verifier precisely. The extension summary does not replace the detailed research and must not imply that pending obligations are discharged.
- Preserve detailed proofs, experiments, intermediate results, certificates, computational searches, archived releases and unfinished investigations under the corresponding problem directory. Do not remove research merely because it is not included in the publication. Link descriptively to existing materials; avoid unnecessary new files and duplication.
- Maintain direct raw-file access by updating the problem’s resource inventory and regenerating the root `llms.txt` agent reading index when publication structure or evidence links change. The agent-friendly Markdown is canonical publication text; the PDF is the human-facing typeset edition. Maintain consistent mathematical content and verification status.
- Apply the [publication design, scientific visualization, typography and deterministic-build standards](DESIGN.md). Check every changed internal link and section anchor, external reference availability where possible, mathematical statements and evidence status, publication synchronization, full PDF rendering and reproducibility before committing. Report inaccessible sources, unfinished verification or untested environments rather than claiming validation that was not performed.

## Publication navigation

- Prioritize the PDF as the primary human-facing publication link throughout the repository. Label it **Paper (PDF)** in the problem-page navigation for papers covering only the original objective.
- **Paper naming and extension coverage.** When a publication substantively covers investigated extensions alongside its original objective, set paper.includes_extensions to true in resources.json, use a descriptive publication title ending in or incorporating “and extensions”, and generate **Paper + extensions (PDF)** and **Paper + extensions (Markdown)** consistently. The agent index and raw-paper link follow the same scope. Use plain paper labels for publications without such coverage, even when the problem has separate extension research. The label describes scope, not completion or Lean status. Keep catalogue titles concise without the suffix, preserve existing file paths and historical citations, and synchronize the Markdown title and PDF metadata. See [DESIGN.md](DESIGN.md#human-first-repository-ux) for presentation.
- Provide the Markdown version as a secondary, clearly labeled **Paper (Markdown)** or **Paper + extensions (Markdown)** link, matching its PDF scope. Place it after the PDF, not instead of it. Keep the Markdown file directly accessible through GitHub and raw file retrieval. For AI agents, automated readers and mathematical analysis, the Markdown is the canonical publication text and must be read before the PDF or any summary.
- Both versions must remain synchronized in mathematical content, proof scope, numerical results, figures, references, acknowledgment and verification status. Regenerate and validate the PDF when the source changes. Navigation and machine-readable data notes may appear only in Markdown; they must not contradict or alter the publication’s mathematical content.
- Main catalogue entries must link to their respective problem pages, not directly to papers. Problem pages provide both publication formats and links to research materials and verification evidence.
- Make the agent-friendly paper genuinely machine-readable: use UTF-8 Markdown, semantic heading levels, plain selectable prose, explicit LaTeX mathematics, clear theorem statements, textual captions and direct links to figures, exact data and generation code. Do not embed figures or photographs in the agent-friendly paper. Graphics belong in the PDF and separate assets; the Markdown contains the information needed to reconstruct them when scientifically relevant. Preserve relevant exact values, hypotheses, definitions, indexing conventions, provenance and verification status in text; do not make a reader or agent reconstruct critical information from an image or PDF layout.
- Keep the agent-reading note in the final closed disclosure of the root and problem READMEs; generate the problem resource entries in [llms.txt](llms.txt) from their inventories. Never substitute catalogue summaries or extracted PDF text for the canonical source when it is available. If source, audit or verifier disagree, report the discrepancy rather than upgrading a claim.
- Keep navigation links descriptive, stable and resolvable. Link directly to relevant verifiers, audit reports, data and figure-generation code when useful. Preserve immutable historical references and avoid duplicating mathematical content in ways that can drift.

## Publication design and build handoff

[DESIGN.md](DESIGN.md) is the authoritative visual publication guide, including canonical reference papers, deterministic PDF and SVG builds, scientific figure selection, rendering tools and visual preflight. Follow it in addition to the research and evidence rules above. Do not copy its design rules into individual problem pages.
