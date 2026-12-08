# Data security team tech time

Hands-on, self-paced labs for Microsoft Purview data security and compliance.
Each lab explains why a control matters, then walks you through configuring,
testing and cleaning it up in an authorized test tenant, using synthetic data
only.

**Status: ten draft labs across seven modules are available for authorized
testing.** Every lab has been checked against current public Microsoft Learn
documentation, but none has yet been executed in a live tenant, so no
product-validation results are claimed. The remaining six modules are planned.

Start with [START-HERE](START-HERE.md) for the recommended order. Authors should
read [CONTRIBUTING](CONTRIBUTING.md) and [GOVERNANCE](GOVERNANCE.md).
The [authoring example](templates/Lab%20Authoring/README.md) is not curriculum.

## Before you start

- Use an isolated, nonproduction tenant that you are authorized to change.
  Never run these exercises against production data or someone else's tenant.
- Use synthetic documents, messages and identities only. Each lab says what to
  prepare and how to recognize a correct test result.
- Check each lab's licensing, least-privilege roles, costs, processing waits
  and cleanup before you begin. Some services take hours to show results.
- `draft` means the instructions have not yet been established as working in a
  recorded live run. If a step does not match what you see, open a
  [broken-lab report](.github/ISSUE_TEMPLATE/broken-lab.md) with sanitized details.
- Ran a lab end to end? Share a [lab test report](.github/ISSUE_TEMPLATE/lab-test-report.md).
  First live runs can come from Microsoft employees, Microsoft MVPs or
  customers; each report records who ran it, and a maintainer uses it to
  move the lab from `draft` to `validated`.

---
## Catalogue

Order is for navigation, not a claim about product dependencies. Abbreviated
module names are preserved as agreed; exact terminology and supported product
scope must be confirmed against current public documentation during authoring.

<!-- catalogue:start -->
| Module | Status | Real labs |
| --- | --- | --- |
| [Purview DLP](Purview%20DLP/README.md) | Draft labs available | 2 drafts; not product-validated |
| [Purview IRM](Purview%20IRM/README.md) | Draft labs available | 2 drafts; not product-validated |
| [Purview MIP](Purview%20MIP/README.md) | Draft labs available | 2 drafts; not product-validated |
| [Purview DSPM](Purview%20DSPM/README.md) | Draft lab available | 1 draft; not product-validated |
| [Agent 365 and Secure AI](Agent%20365%20and%20Secure%20AI/README.md) | Planned | None |
| [Purview DSI](Purview%20DSI/README.md) | Planned | None |
| [Purview DLM](Purview%20DLM/README.md) | Draft lab available | 1 draft; not product-validated |
| [Purview Records Management](Purview%20Records%20Management/README.md) | Planned | None |
| [Purview eDiscovery](Purview%20eDiscovery/README.md) | Draft lab available | 1 draft; not product-validated |
| [Purview Communication Compliance](Purview%20Communication%20Compliance/README.md) | Planned | None |
| [Purview Audit](Purview%20Audit/README.md) | Draft lab available | 1 draft; not product-validated |
| [Compliance Management](Compliance%20Management/README.md) | Planned | None |
| [End to End Use Cases](End%20to%20End%20Use%20Cases/README.md) | Planned | None |
<!-- catalogue:end -->

[Lab Foundations](Lab%20Foundations/README.md) is an additional shared area,
separate from the thirteen product and scenario modules.

---
## Directory tree

<!-- tree:start -->
```text
.
|-- README.md
|-- START-HERE.md
|-- CONTRIBUTING.md
|-- GOVERNANCE.md
|-- LICENSE
|-- LICENSE-CODE
|-- SECURITY.md
|-- .gitignore
|-- Purview DLP/
|   |-- README.md
|   |-- Cloud DLP policy tips across Microsoft 365/
|   |   |-- README.md
|   |   |-- Step1-Prepare-Scope-and-Baseline.md
|   |   |-- Step2-Create-and-Simulate-Policy.md
|   |   |-- Step3-Enforce-and-Collect-Evidence.md
|   |   `-- Step4-Rollback-and-Cleanup.md
|   `-- Endpoint DLP from audit to block/
|       |-- README.md
|       |-- Step1-Prepare-and-Onboard.md
|       |-- Step2-Create-Scoped-Policy.md
|       |-- Step3-Test-and-Collect-Evidence.md
|       `-- Step4-Cleanup.md
|-- Purview IRM/
|   |-- README.md
|   |-- Data leaks policy for a scoped test user/
|   |   |-- README.md
|   |   |-- Step1-Prepare-Roles-and-Settings.md
|   |   |-- Step2-Create-Data-Leaks-Policy.md
|   |   |-- Step3-Verify-and-Test-Signal.md
|   |   `-- Step4-Keep-or-Remove.md
|   `-- Alert triage and case investigation/
|       |-- README.md
|       |-- Step1-Prepare-Review-Access.md
|       |-- Step2-Triage-The-Alert.md
|       |-- Step3-Investigate-The-Case.md
|       `-- Step4-Resolve-And-Clean-Up.md
|-- Purview MIP/
|   |-- README.md
|   |-- Publish and apply a sensitivity label/
|   |   |-- README.md
|   |   |-- Step1-Create-Lab-Label.md
|   |   |-- Step2-Publish-Scoped-Policy.md
|   |   |-- Step3-Apply-and-Verify.md
|   |   `-- Step4-Keep-or-Cleanup.md
|   `-- SharePoint auto-labeling from simulation to enforcement/
|       |-- README.md
|       |-- Step1-Prepare-Test-Site.md
|       |-- Step2-Create-Simulation-Policy.md
|       |-- Step3-Verify-Labels.md
|       `-- Step4-Cleanup.md
|-- Purview DSPM/
|   |-- README.md
|   `-- Data risk assessment with DSPM/
|       |-- README.md
|       |-- Step1-Prepare-Test-Site.md
|       |-- Step2-Tour-Posture-Pages.md
|       |-- Step3-Run-Custom-Assessment.md
|       `-- Step4-Remediate-and-Cleanup.md
|-- Agent 365 and Secure AI/
|   `-- README.md
|-- Purview DSI/
|   `-- README.md
|-- Purview DLM/
|   |-- README.md
|   `-- Retention policy with a safe test scope/
|       |-- README.md
|       |-- Step1-Plan-Safe-Scope.md
|       |-- Step2-Create-Retain-Only-Policy.md
|       |-- Step3-Edit-Delete-and-Verify.md
|       `-- Step4-Release-and-Clean-Up.md
|-- Purview Records Management/
|   `-- README.md
|-- Purview eDiscovery/
|   |-- README.md
|   `-- eDiscovery case from search to export/
|       |-- README.md
|       |-- Step1-Prepare-and-Seed.md
|       |-- Step2-Create-Case-and-Search.md
|       |-- Step3-Review-and-Tag.md
|       |-- Step4-Export-and-Verify.md
|       `-- Step5-Close-and-Clean-Up.md
|-- Purview Communication Compliance/
|   `-- README.md
|-- Purview Audit/
|   |-- README.md
|   `-- Audit search for an investigation/
|       |-- README.md
|       |-- Step1-Prepare-and-Verify.md
|       |-- Step2-Generate-Known-Activity.md
|       |-- Step3-Search-and-Compare.md
|       `-- Step4-Retention-and-Cleanup.md
|-- Compliance Management/
|   `-- README.md
|-- End to End Use Cases/
|   `-- README.md
|-- Lab Foundations/
|   `-- README.md
|-- templates/
|   `-- Lab Authoring/
|       |-- README.md
|       |-- Step1-Plan.md
|       |-- Step2-Verify.md
|       `-- Step3-Cleanup.md
|-- tools/
|   |-- validate_content.py
|   `-- test_validate_content.py
`-- .github/
    |-- CODEOWNERS
    |-- copilot-instructions.md
    |-- pull_request_template.md
    |-- ISSUE_TEMPLATE/
    |   |-- lab-proposal.md
    |   |-- broken-lab.md
    |   `-- lab-test-report.md
    `-- workflows/
        `-- content-checks.yml
```
<!-- tree:end -->

---
## Lab table of contents

<!-- labs:start -->
| Lab | Module | Level | Active time | Lifecycle |
| --- | --- | --- | --- | --- |
| [Data risk assessment with DSPM](Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md) | Purview DSPM | Beginner | ~50 minutes, plus two waits of at least 48 hours | draft; not tested in a live tenant |
| [Publish and apply a sensitivity label](Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md) | Purview MIP | Beginner | ~50 minutes | draft; not tested in a live tenant |
| [SharePoint auto-labeling from simulation to enforcement](Purview%20MIP/SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md) | Purview MIP | Intermediate | ~55 minutes | draft; not tested in a live tenant |
| [Cloud DLP policy tips across Microsoft 365](Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md) | Purview DLP | Intermediate | ~58 minutes | draft; not tested in a live tenant |
| [Endpoint DLP from audit to block](Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md) | Purview DLP | Intermediate | ~55 minutes | draft; not tested in a live tenant |
| [Data leaks policy for a scoped test user](Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md) | Purview IRM | Intermediate | ~55 minutes | draft; not tested in a live tenant |
| [Alert triage and case investigation](Purview%20IRM/Alert%20triage%20and%20case%20investigation/README.md) | Purview IRM | Intermediate | ~50 minutes | draft; not tested in a live tenant |
| [Retention policy with a safe test scope](Purview%20DLM/Retention%20policy%20with%20a%20safe%20test%20scope/README.md) | Purview DLM | Intermediate | ~50 minutes, plus up to 7 days for policy distribution | draft; not tested in a live tenant |
| [Audit search for an investigation](Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md) | Purview Audit | Beginner | ~50 minutes | draft; not tested in a live tenant |
| [eDiscovery case from search to export](Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md) | Purview eDiscovery | Intermediate | ~56 minutes | draft; not tested in a live tenant |
<!-- labs:end -->

Lab additions must update the catalogue, this ToC, the tree's lab child node,
the module table/order, and [START-HERE](START-HERE.md) phases and dependency map.

---
## Release status

Legal review feedback reported no further legal questions. Before making the
repository public, verify the **Legal client guidance** checklist at the bottom
of the Legal review tab. That checklist has not been verified here. Additional
review or approvals may apply to privacy, machine learning, AI, or model content;
determine applicability separately.

This independent Microsoft repository is not a fork. Raw source documents and
assets have not been imported. Each lab records in its own provenance section
which author-owned demo guides it adapted, the recorded permission, and the
public Microsoft Learn pages it was checked against. Licensing is not disclosure
authorization. Do not adapt or copy source material until its rights and
disclosure approvals are recorded.

Before the repository can be made public, an authorized administrator must also
complete the original repository onboarding process (no setup URL was supplied,
so locate the approved process rather than guessing one), verify the
branch-protection items in the [admin checklist](GOVERNANCE.md#admin-activation-checklist),
and obtain one qualified peer approval for the content.

Live testing is not a release prerequisite. Labs are published as `draft` and
validated afterwards through [lab test reports](.github/ISSUE_TEMPLATE/lab-test-report.md)
from Microsoft employees, Microsoft MVPs or customers; see
[who can validate a lab](GOVERNANCE.md#who-can-validate-a-lab).

The dedicated contributor team's Write access has been verified.
[CODEOWNERS](.github/CODEOWNERS) will request that team for review once the file
is on the pull request's base branch, normally `main`. It does not grant access,
approve changes or enforce merge protections. See
[review automation](GOVERNANCE.md#what-is-automated) and the
[admin checklist](GOVERNANCE.md#admin-activation-checklist) for the distinction
between configured files and verified live controls.

---
## Licensing

Copyright (c) Microsoft Corporation.

Documentation and other non-code content, including diagrams and synthetic
sample data, are licensed under
[Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
Code, including scripts, workflow configuration and code snippets embedded in
documentation, is licensed under the [MIT License](LICENSE-CODE).
The [CC BY 4.0 summary](https://creativecommons.org/licenses/by/4.0/) explains
how to share content: give credit, link to the licence and indicate changes.

Material identified with a separate license or notice remains subject to its
own terms. Confirm rights and disclosure authorization before adding third-party
or restricted material.
