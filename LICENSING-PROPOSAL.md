# Proposed documentation licensing

**Status: proposal only, not a licence grant.** This document proposes
Creative Commons Attribution 4.0 International (CC-BY-4.0) for original
documentation instead of the previously proposed MIT licence. No licence has
been adopted by this proposal. Licensing approval and authorization to publish
remain pending and separate.

## Why CC BY 4.0

This repository is primarily intended for learning guides and lab instructions,
not a software product. [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
would allow others to share and adapt the covered documentation, including
commercially, while requiring appropriate credit, a licence link, and an
indication of changes. It does not require adaptations to use the same licence.
Copyright ownership is retained; attribution must not imply endorsement.

The [official legal code](https://creativecommons.org/licenses/by/4.0/legalcode.en)
defines the terms. This proposal is not a replacement or modification of it.

## Proposed scope

| Material | Proposed treatment |
| --- | --- |
| Original guides, explanatory prose, lab instructions and authoring templates | CC-BY-4.0, subject to rights and licensing approval; embedded code is excluded |
| Repository-owned executable code, scripts and automation | Excluded from the documentation grant; software licence decision pending |
| Copied or adapted documentation, code, images and other third-party material | Preserve the applicable source licences and notices; do not automatically relicense under CC-BY-4.0 |
| Links to Microsoft Learn articles or externally hosted scripts | References only; the linked material remains subject to its own terms |

The filename or file format does not decide the scope. A PowerShell script
remains code when copied into a Markdown code block or saved as a `.ps1` file.
A link to the original script does not include that script in this repository.

The repository is not entirely code-free. It already contains
[the content validator](tools/validate_content.py),
[its regression tests](tools/test_validate_content.py), and
[the content-check workflow](.github/workflows/content-checks.yml).
These are maintenance tooling, not learner-facing product code, but they must
not be silently included in a documentation-only licence grant.

MIT is a possible software licence for repository-owned code, not an approved
choice or a grant made here. The applicable software terms must be agreed and
recorded before that code is released. A documentation licence decision alone
does not authorize publishing the whole repository.

## Microsoft Learn references and copied examples

Prefer a link to the official example when copying is unnecessary. If including
or adapting content, check the exact page and any linked source repository.
[Microsoft Learn's terms](https://learn.microsoft.com/en-us/legal/termsofuse)
recognize separate document licences and software-specific terms; not every
download, script or linked third-party example has the same licence.

Do not assume an example is MIT-licensed merely because Microsoft Learn links
to it, and do not replace a source licence with CC-BY-4.0. Before inclusion,
record alongside the material:

- The exact source URL and version or retrieval date.
- The applicable licence and required copyright, attribution and other notices.
- What was changed, if anything.
- The confirmed reuse rights and disclosure authorization.

Keep these records portable with the lab, using public source references and
retaining any required source notices. Do not publish private review records,
internal contact details or restricted source material.

## Decisions needed before adoption

- [ ] The authorized licensing reviewer and maintainers confirm CC-BY-4.0 for the documentation scope and the authority to license the included material.
- [ ] Agree and record separate software terms for the existing tools and any future repository-owned scripts or embedded code.
- [ ] Verify the source terms, attribution and permissions for any copied material; resolve unclear cases before including them.
- [ ] After approval, add the approved licence texts and explicit scope/attribution notices, then update the pending statements consistently.
- [ ] Obtain one qualified, authorized non-author peer's approval under [GOVERNANCE](GOVERNANCE.md) before merging the adoption changes.
- [ ] Confirm publication approval separately before changing repository visibility or externally distributing the content.

No reviewer approval, software licence selection or publication authorization is
claimed by these checkboxes. They remain open until verified.
