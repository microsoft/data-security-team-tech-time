# Data security team tech time

Practical, shared learning about data security and compliance. This repository
is a curriculum scaffold: **all thirteen modules are planned; no real labs,
deployable exercises, or product-validation results are available yet.**

Start with [START-HERE](START-HERE.md). Authors should read
[CONTRIBUTING](CONTRIBUTING.md) and [GOVERNANCE](GOVERNANCE.md).
The [authoring example](templates/Lab%20Authoring/README.md) is not curriculum.

## Repository onboarding notice

The original onboarding notice is retained below. Starter navigation does not
replace repository setup or establish that access controls are configured:

> # Repository setup required :wave:
>
> Please visit the website URL :point_right: for this repository to complete the setup of this repository and configure access controls.

No setup URL was supplied in the original notice. An authorized administrator
must locate the repository's approved setup process; do not guess a URL.

---
## Catalogue

Order is for navigation, not a claim about product dependencies. Abbreviated
module names are preserved as agreed; exact terminology and supported product
scope must be confirmed against current public documentation during authoring.

<!-- catalogue:start -->
| Module | Status | Real labs |
| --- | --- | --- |
| [Purview DLP](Purview%20DLP/README.md) | Planned | None |
| [Purview IRM](Purview%20IRM/README.md) | Planned | None |
| [Purview MIP](Purview%20MIP/README.md) | Planned | None |
| [Purview DSPM](Purview%20DSPM/README.md) | Planned | None |
| [Agent 365 and Secure AI](Agent%20365%20and%20Secure%20AI/README.md) | Planned | None |
| [Purview DSI](Purview%20DSI/README.md) | Planned | None |
| [Purview DLM](Purview%20DLM/README.md) | Planned | None |
| [Purview Records Management](Purview%20Records%20Management/README.md) | Planned | None |
| [Purview eDiscovery](Purview%20eDiscovery/README.md) | Planned | None |
| [Purview Communication Compliance](Purview%20Communication%20Compliance/README.md) | Planned | None |
| [Purview Audit](Purview%20Audit/README.md) | Planned | None |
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
|   `-- README.md
|-- Purview IRM/
|   `-- README.md
|-- Purview MIP/
|   `-- README.md
|-- Purview DSPM/
|   `-- README.md
|-- Agent 365 and Secure AI/
|   `-- README.md
|-- Purview DSI/
|   `-- README.md
|-- Purview DLM/
|   `-- README.md
|-- Purview Records Management/
|   `-- README.md
|-- Purview eDiscovery/
|   `-- README.md
|-- Purview Communication Compliance/
|   `-- README.md
|-- Purview Audit/
|   `-- README.md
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
    |   `-- broken-lab.md
    `-- workflows/
        `-- content-checks.yml
```
<!-- tree:end -->

---
## Lab table of contents

<!-- labs:start -->
No real labs yet. Add each real lab's landing-page link here when it exists.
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

This independent Microsoft repository is not a fork, and no source labs or
assets have been imported. Licensing is not disclosure authorization. Do not
adapt or copy source material until its rights and disclosure approvals are
recorded.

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
