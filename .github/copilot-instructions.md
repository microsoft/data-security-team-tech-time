# Repository authoring guidance

Read README.md, START-HERE.md, CONTRIBUTING.md and GOVERNANCE.md before editing.
Preserve the thirteen module names, including Purview DSPM, and the additional
Lab Foundations area.
All initial modules are planned; templates are authoring examples, not real labs.
Do not invent product acronym expansions, tested results, stewards or consent.

Follow the landing/step contracts in CONTRIBUTING.md and the example under
templates/Lab Authoring. Explain why, expected evidence, least privilege, licensing,
nonproduction authorization, costs, waits, cleanup and charge avoidance.
Use synthetic data only. Keep lifecycle/provenance portable within each lab.
Do not copy restricted source content or claim publication or licence approval.
Follow LICENSING-PROPOSAL.md: proposed CC-BY-4.0 covers documentation, not code;
software terms remain pending and copied material retains its source terms.
Do not link Sources folders, create decorative empty asset folders, or invent URLs.
Encode spaces and parentheses in relative Markdown destinations.

For every lab addition update root catalogue, lab ToC and tree child node,
module table and suggested order, and START-HERE phase row and dependency map.
Use reciprocal prerequisite links and reuse end-to-end instructions by linking.
Run python tools/validate_content.py. Passing content checks is not product
validation. Report validation limits honestly.

No deployment workflows, credentials, elevated PR execution or blanket Admin.
Do not add placeholder CODEOWNERS or claim documented controls are live.
One qualified authorized non-author peer approves; changes need re-review.
