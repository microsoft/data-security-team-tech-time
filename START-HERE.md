# Start here

**Ten draft labs are available across seven modules.** They are checked against
current Microsoft Learn documentation but not yet tested in a live tenant, so
treat each one as ready for authorized hands-on evaluation, not established as
working. Six modules remain planned. No product dependency or licensing
entitlement is implied by catalogue order.

## For learners

Read [Lab Foundations](Lab%20Foundations/README.md) before selecting an
exercise. Use only an authorized, isolated nonproduction environment. A lab
marked draft is not known to work; even validated labs must be checked against
your current licensing, roles, environment, costs, and test date. If you run a
lab end to end, [open a lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md) with your results and cleanup.

For a first hands-on result, try [Publish and apply a sensitivity label](Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md).
You'll publish one label to one test user and check it in desktop Word. Allow
about 50 active minutes plus up to 24 hours for the policy to arrive.
If you want to find where sensitive data is exposed first, choose
[Data risk assessment with DSPM](Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md):
its two assessment waits total **at least four days**, separate from the
50 active minutes.

---
## Provisional phases

These are planning groups, not required prerequisites. Each draft lab row gives
its level, active time and preparation needs. Move topics when actual lab
evidence supports a better sequence.

| Phase | Intended focus | Indexes and labs | Availability |
| --- | --- | --- | --- |
| Prepare | Safe environment and synthetic fixtures | [Lab Foundations](Lab%20Foundations/README.md) | Guidance only |
| Explore posture | Assess data exposure and prioritize risk reduction | [Purview DSPM](Purview%20DSPM/README.md) | One draft lab below |
| Build posture | Beginner; ~50 active minutes plus two waits of at least 48 hours | [Data risk assessment with DSPM](Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md) | draft; needs DSPM set up with auditing on, the Compliance Administrator role and a dedicated SharePoint test site with synthetic files; no prior lab required |
| Explore protection | Classify, label and prevent loss of sensitive data | [Purview MIP](Purview%20MIP/README.md), [Purview DLP](Purview%20DLP/README.md), [Purview IRM](Purview%20IRM/README.md) | Six draft labs below |
| Build labelling | Beginner; ~50 active minutes plus up to 24 hours for policy delivery | [Publish and apply a sensitivity label](Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md) | draft; needs a label administrator role and a licensed non-admin test user on Windows with desktop Word; no prior lab required |
| Build labelling | Intermediate; ~55 active minutes plus up to 12 hours of simulation | [SharePoint auto-labeling from simulation to enforcement](Purview%20MIP/SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md) | draft; needs a suitable published label (your own test label or one from the label lab), an existing sensitive information type (SIT) verified on synthetic files, sensitivity labels turned on for SharePoint and OneDrive, auditing on and one test site |
| Build protection | Intermediate; ~58 active minutes plus about 1 hour for policy sync | [Cloud DLP policy tips across Microsoft 365](Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md) | draft; needs an existing SIT with verified synthetic content, two test users, a lab Microsoft 365 group, SharePoint, OneDrive and Teams, and an E5-level licence for Teams DLP; no prior lab required |
| Build protection | Intermediate; ~55 active minutes; simulate, enforce and roll back | [Endpoint DLP from audit to block](Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md) | draft; needs an existing SIT or published file label, prepared synthetic files, an authorized test tenant, licensed test user and Windows 11 device; no prior lab required |
| Build insider risk | Intermediate; ~55 active minutes | [Data leaks policy for a scoped test user](Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md) | draft; needs an IRM licence, auditing on, a licensed test user with a mailbox, an authorized external test mailbox and IRM owner sign-off; the Cloud DLP lab is optional as a trigger; no prior lab required |
| Build insider risk | Intermediate; ~50 active minutes | [Alert triage and case investigation](Purview%20IRM/Alert%20triage%20and%20case%20investigation/README.md) | draft; needs an IRM test alert, such as one from the data leaks policy lab |
| Explore information lifecycle | Retain, delete and manage records | [Purview DLM](Purview%20DLM/README.md), [Purview Records Management](Purview%20Records%20Management/README.md) | One draft lab below; Records Management planned |
| Build lifecycle | Intermediate; ~50 active minutes plus up to 7 days for policy distribution | [Retention policy with a safe test scope](Purview%20DLM/Retention%20policy%20with%20a%20safe%20test%20scope/README.md) | draft; needs one licensed test user, a new SharePoint communication site and the Retention Management role; retained copies can outlive the lab by about four months; no prior lab required |
| Explore investigation and oversight | Find, review and export evidence | [Purview Audit](Purview%20Audit/README.md), [Purview eDiscovery](Purview%20eDiscovery/README.md), [Purview Communication Compliance](Purview%20Communication%20Compliance/README.md), [Compliance Management](Compliance%20Management/README.md) | Two draft labs below; other topics planned |
| Build investigation | Beginner; ~50 active minutes plus a 60–90 minute ingestion wait | [Audit search for an investigation](Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md) | draft; needs auditing on, two test users and a reviewer with Audit Reader, and OneDrive or a lab site; the Cloud DLP lab is optional; no prior lab required |
| Build investigation | Intermediate; ~56 active minutes | [eDiscovery case from search to export](Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md) | draft; needs two E5 test users with a mailbox, Teams and OneDrive, and a temporary eDiscovery Manager role; the Audit lab is recommended first but not required |
| Explore emerging scenarios | Confirm terminology and supported capabilities first | [Agent 365 and Secure AI](Agent%20365%20and%20Secure%20AI/README.md), [Purview DSI](Purview%20DSI/README.md) | No labs |
| Connect | Reuse module exercises by linking | [End to End Use Cases](End%20to%20End%20Use%20Cases/README.md) | No labs |

---
## Planning map

Use the table above if you prefer a text version of the map. Dotted arrows
are suggested routes, not mandatory previous labs. **What you bring still
matters:** auto-labeling needs a suitable published label, and IRM case triage
needs a test alert. If you already have the required item, go straight to
that lab; otherwise follow the suggested earlier lab to prepare it.

```mermaid
flowchart TD
    foundations["Lab Foundations: guidance only"]
    entry["Standalone lab entry"]
    plannedTopics["Records Management, Communication Compliance, Compliance Management: planned"]
    emerging["Agent 365 and Secure AI, Purview DSI: planned"]
    connected["End to End Use Cases: planned"]
    dspmLab["DSPM data risk assessment (Beginner, ~50 min + 48 h waits)"]
    mipLabel["Publish and apply a sensitivity label (Beginner, ~50 min)"]
    mipAutoLabel["SharePoint auto-labeling: simulate to enforce (Intermediate, ~55 min)"]
    cloudDlp["Cloud DLP policy tips (Intermediate, ~58 min)"]
    endpointDlp["Endpoint DLP: audit to block (existing SIT or label; draft, ~55 min)"]
    irmPolicy["IRM data leaks policy for a test user (Intermediate, ~55 min)"]
    irmTriage["IRM alert triage and case (Intermediate, ~50 min)"]
    auditSearch["Audit search for an investigation (Beginner, ~50 min)"]
    ediscovery["eDiscovery case: search to export (Intermediate, ~56 min)"]
    dlmRetention["Retention policy with a safe test scope (Intermediate, ~50 min + up to 7 days)"]
    click dspmLab "Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md"
    click mipLabel "Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md"
    click mipAutoLabel "Purview%20MIP/SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md"
    click cloudDlp "Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md"
    click endpointDlp "Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md"
    click irmPolicy "Purview%20IRM/Data%20leaks%20policy%20for%20a%20scoped%20test%20user/README.md"
    click irmTriage "Purview%20IRM/Alert%20triage%20and%20case%20investigation/README.md"
    click auditSearch "Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md"
    click ediscovery "Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md"
    click dlmRetention "Purview%20DLM/Retention%20policy%20with%20a%20safe%20test%20scope/README.md"
    foundations -.-> entry
    foundations -.-> plannedTopics
    foundations -.-> emerging
    foundations -.-> connected
    entry -.-> dspmLab
    entry -.-> mipLabel
    entry -.-> cloudDlp
    entry -.-> endpointDlp
    entry -.-> irmPolicy
    entry -.-> auditSearch
    entry -.-> ediscovery
    entry -.-> dlmRetention
    dspmLab -.-> mipLabel
    dspmLab -.-> cloudDlp
    mipLabel -.-> endpointDlp
    mipLabel -.-> mipAutoLabel
    cloudDlp -.-> irmPolicy
    cloudDlp -.-> auditSearch
    irmPolicy -.-> irmTriage
    auditSearch -.-> ediscovery
    ediscovery -.-> dlmRetention
    classDef standalone fill:#eef,stroke:#446
    class entry standalone
    class dspmLab standalone
    class mipLabel standalone
    class cloudDlp standalone
    class endpointDlp standalone
    class irmPolicy standalone
    class auditSearch standalone
    class ediscovery standalone
    class dlmRetention standalone
```

---
## For contributors

Contribute across the repository; modules are not ownership silos.

1. Open a lab proposal using the issue template. Confirm scope and safe access.
2. Read [CONTRIBUTING](CONTRIBUTING.md), then copy the
   [authoring example](templates/Lab%20Authoring/README.md) into a module.
3. Replace every author instruction and example outcome. Leave the lab draft
   until a real authorized test establishes its evidence and cleanup results.
4. Update the root catalogue's availability, root lab ToC and tree, module lab
   table and suggested order, this phase table, and the map together.
5. Follow the [contribution walkthrough](CONTRIBUTING.md#the-contribution-process):
   run `python tools/validate_content.py`, inspect the changes, and open a
   **pull request (PR)**. Peer feedback is welcome. Once **Content checks**
   passes and review conversations are resolved, a contributor with merge
   permission can merge without a second person's approval.

Prerequisite and next-step links must work in both directions. End-to-end labs
link to existing module steps rather than copying their instructions.

---
## What is safe to contribute now

Original labs, approved adaptations, synthetic fixtures, and authoring
improvements are welcome.
Do not upload source exports, private review links, real identities, customer
material, or screenshots from internal environments. Resolve reuse rights and
publication approval before importing any existing source.
