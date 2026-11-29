# Contributing to Kimi's Open Problems

Everyone is welcome to contribute. You do not need a formal academic affiliation or prior publications. Critical scrutiny, negative results and corrections are as valuable as new results.

## What to contribute

- Errors, gaps, counterexamples and clarification requests.
- Alternative proofs, new bounds, extensions and research ideas.
- Lean formalizations, reproducible computations and independent verification.
- Documentation, references and improvements to research accessibility.

## How to contribute

1. Read the relevant problem entry and its canonical paper, as well as [AGENTS.md](AGENTS.md) and [DESIGN.md](DESIGN.md) in full before making changes.
2. Open an [issue](https://github.com/Its-Kimi/Kimis-Open-Problems/issues/new/choose) to discuss substantial changes or report a potential gap. Direct pull requests are welcome for well-scoped changes.
3. Fork the repository, create a branch, and make focused changes in the relevant problem directory.
4. Open a pull request targeting `main`. Explain the claim, evidence, limitations and verification steps using the supplied template.
5. Respond to review comments and revise as needed.

## Research standards

State exact hypotheses, distinguish proofs from conjectures and numerical evidence, cite sources, disclose relevant AI assistance, and provide reproducible commands or certificates where applicable. For Lean, report the theorem scope, build results, remaining assumptions and axioms. Keep main research, extensions and formal verification statuses independent. Do not mark an objective resolved without adequate evidence. Preserve publication history and synchronize paper formats when mathematical content changes.

## Before submitting

Run `python scripts/validate.py` from the repository root before submitting changes. If you intentionally change status metadata, first regenerate its derived views with `python scripts/generate_badges.py`. The validation gate is read-only and runs in CI. Local contributors can also install the [optional staged-tree hook](.githooks/README.md). Add a regression test when fixing a reusable infrastructure defect.

## Review and credit

Kimi personally reviews contributions and makes final acceptance decisions. Submission does not imply endorsement or mathematical verification. Changes may be accepted, revised or declined based on correctness, evidence and relevance. Substantial contributions will be credited by agreement, with appropriate acknowledgment or authorship reflecting actual intellectual contributions. Identify your preferred public attribution in the PR if desired. Respect third-party rights; do not submit material you lack permission to share. No copyright transfer is required. Contributions are licensed as described in the [licensing policy](LICENSE.md). Individual third-party materials retain their own terms.

## Licensing contributions

By intentionally submitting a contribution for inclusion, you agree to license the rights you hold in the submitted original material under the applicable repository license: Apache-2.0 for software and formal proof source, or CC-BY-4.0 for research publications, documentation, figures and original data. You retain copyright and result-level authorship. Identify pre-existing third-party material and its license, preserve its notices, and disclose any different proposed licensing terms before acceptance. Do not submit material you lack authority to license. Alternative terms require explicit agreement before merging; no copyright assignment is required. See [LICENSE.md](LICENSE.md) and [NOTICE](NOTICE).

## Research attribution

Kimi is the founder and maintainer of this collection, not automatically the author of every result published here. Attribution follows the actual intellectual contribution.

| Contribution | Credit |
| --- | --- |
| Independently established result or proof | Author of that result |
| Substantial joint mathematical or scientific work | Co-author of the relevant result or paper, by agreement |
| Independent Lean formalization | Formalization author or contributor, with its precise scope |
| Independent verification, computation, or important correction | Named contributor, with the specific role |
| Minor editorial or documentation change | Contributor credit through the PR and commit history |

For substantial accepted work, record the contributor's preferred public name or alias, optional public profile links, exact result or scope, role, and relevant PR or source in the problem page. Place authorship in the relevant publication and citation metadata when appropriate; preserve the distinction between the author of the original question and the author of a solution. A repository maintainer, reviewer or merger is not a co-author merely by virtue of that role. Never add, remove or change authorship without evidence and agreement from the affected contributors. Cite external work and preserve priority. Keep PDF and canonical Markdown author lists synchronized when publication authorship changes.

When citing a result, cite the actual authors and the particular paper or result; cite Kimi separately as collection maintainer only when relevant. Public aliases are welcome; legal names are not required. Do not publish personal information without permission.

Constructive disagreement is welcome. Focus criticism on claims and evidence, not people.
