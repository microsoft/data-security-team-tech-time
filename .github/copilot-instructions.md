# Repository authoring guidance

Read README.md, START-HERE.md, CONTRIBUTING.md and GOVERNANCE.md before editing.
Preserve the thirteen module names, including Purview DSPM, and the additional
Lab Foundations area.
Draft labs exist in several modules (see the root catalogue); modules without
labs remain Planned / None. Every lab stays `draft` until authorized live
execution and cleanup are recorded. Templates are authoring examples, not labs.
Do not invent product acronym expansions, tested results, stewards or consent.

Follow the landing/step contracts in CONTRIBUTING.md and the example under
templates/Lab Authoring. Explain why, expected evidence, least privilege, licensing,
nonproduction authorization, costs, waits, cleanup and charge avoidance.
Use synthetic data only. Keep lifecycle/provenance portable within each lab.
Do not copy restricted source content or claim publication/MIT approval.
Do not link Sources folders, create decorative empty asset folders, or invent URLs.
Encode spaces and parentheses in relative Markdown destinations.

For every lab addition update root catalogue, lab ToC and tree child node,
module table and suggested order, and START-HERE phase row and dependency map.
Use reciprocal prerequisite links and reuse end-to-end instructions by linking.
Run python tools/validate_content.py. Passing content checks is not product
validation. Report validation limits honestly.

No deployment workflows, credentials, elevated PR execution or blanket Admin.
Do not add placeholder CODEOWNERS or claim documented controls are live.
Use a PR for every change to `main`. Peer approval is optional; the required
content check must pass and review conversations must be resolved before merge.
