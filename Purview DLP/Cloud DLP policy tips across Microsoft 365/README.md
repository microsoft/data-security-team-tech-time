# Microsoft Purview — Cloud DLP policy tips across Microsoft 365

> **Goal of this lab:** Use an existing sensitive information type to build one narrowly scoped DLP policy for Exchange, SharePoint, OneDrive and Teams, simulate it with policy tips, and prove what users see and what is blocked when it is turned on.

**Draft lab:** These are instructions for an authorized test environment, not
evidence that the exercise has been run successfully. If you run it end to
end, share a [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md)
to help validate it.

| Lab detail | This lab |
| --- | --- |
| Level | Intermediate |
| Lifecycle | draft |
| Last tested | Not tested in a live tenant |
| Consenting stewards | Unassigned |
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with two licensed test users, one test SharePoint site, OneDrive and Teams |
| Tested prerequisites | Not recorded; confirm the licences, roles, group scope and client support below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record for each location |
| Limitations | Product execution, policy propagation, policy tips, overrides, alerts and cleanup have not been validated; no device, Copilot, on-premises or third-party app coverage is claimed; the external-recipient test is optional |
| Cleanup results | Not executed; Step 4 covers rollback, the lab policy, synthetic content, the lab group and temporary roles; existing SITs and policies are preserved |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- One new custom DLP policy covering **Exchange email**, **SharePoint sites**,
  **OneDrive accounts** and **Teams chat and channel messages**, scoped to a
  lab group of two test users and one test site.
- One rule that uses an existing sensitive information type (SIT), shows
  policy tips, blocks access to matching content and allows an override with
  a business justification.
- A simulation-mode review showing which test items would match before
  anything is blocked.
- An expected-versus-observed record per location: the Outlook policy tip, the
  SharePoint and OneDrive file tip and sharing result, and the blocked Teams
  message, each compared with a control item.
- Correlated DLP alerts, Activity explorer events and audit records.
- A rollback and cleanup record that removes only what the lab created.

Every test is **internal**: one test user sends or shares to the other. You do
not need to email or share with anyone outside your organization. An optional
external test is described only for a second test tenant that you control.
**Creating or tuning SITs is outside this lab.** Bring an existing SIT and
synthetic content already verified against it.

This lab protects data in Microsoft 365 services. To apply the same
audit-first discipline to files on a Windows device, see the sibling lab
[Endpoint DLP from audit to block](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md).

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Existing SIT +    | -> | Pilot group       | -> | Custom DLP policy |
| verified positive |    | 2 test users +    |    | Exchange, SPO,    |
| and control       |    | 1 test site       |    | OneDrive, Teams   |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Off, then delete  | <- | Enforce + test    | <- | Simulate + tips   |
| Lab policy only;  |    | Tips, blocks,     |    | Matches logged;   |
| history persists  |    | alerts, audit     |    | nothing blocked   |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare the test scope and baseline](Step1-Prepare-Scope-and-Baseline.md) | Confirm the SIT, licences and roles, prepare the lab group and site, and record a baseline | Yes: Hands-on | 10 minutes |
| 2 | [Step 2 — Create the policy and run a simulation](Step2-Create-and-Simulate-Policy.md) | Build one rule for four locations, review it while off, simulate with policy tips and review matches | Yes: Hands-on | 18 minutes |
| 3 | [Step 3 — Enforce the policy and collect evidence](Step3-Enforce-and-Collect-Evidence.md) | Turn the policy on, test positive and control content in each location, and correlate alerts, activity and audit | Yes: Hands-on | 20 minutes |
| 4 | [Step 4 — Roll back and clean up](Step4-Rollback-and-Cleanup.md) | Turn the policy off, prove rollback, remove only lab resources and choose a next lab | Yes: Hands-on | 10 minutes |

**Total active time:** 58 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes or more if you still need
test accounts, licence assignments, a test SharePoint site, a lab group or role
assignments. The SIT and its verified synthetic content must be ready before
the timed exercise.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft documents that policies generally take effect about an hour after
being turned on, and Teams changes need about an hour to sync. Alerts can take
up to three hours to appear after alert settings are configured. Activity
explorer and audit data for core services typically arrive after 60–90
minutes. Plan the lab across two sittings rather than racing a timer.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | A DLP policy changes what real users can send and open. Even a narrow scope is an enforcement change in that tenant. |
| Two dedicated test users, `<test-user-1>` (sender/owner) and `<test-user-2>` (recipient) | Every test is one test user sending or sharing to the other. Neither account needs an administrative role. |
| A cloud DLP licence for both users, and a Teams DLP licence if you test Teams | Exchange, SharePoint and OneDrive DLP is included in plans such as Microsoft 365 E3/E5 and Office 365 E3/E5. Teams chat and channel DLP needs a Teams DLP entitlement such as Microsoft 365 E5 or Office 365 E5 with the **Microsoft Communications DLP** service plan enabled. Verify both against the current service description; do not infer them. |
| One test SharePoint site | `<test-user-1>` must be able to upload files. `<test-user-2>` must be a site **member**, not an owner or site admin, so the block can be observed. |
| OneDrive for `<test-user-1>` and Teams chat between the two users | These are the OneDrive and Teams test locations. A test team is optional, only for a channel-message test. |
| An existing built-in or custom SIT | The policy consumes it unchanged. Record its exact name, confidence level and instance count. |
| Synthetic positive and control content verified against that SIT | A short text snippet for email and Teams, and two files of the same format for SharePoint and OneDrive. Use a synthetic value your SIT is verified to match; never real sensitive data. |
| A lab group containing only the two test users | Exchange, OneDrive and Teams locations are scoped to this group. Step 1 explains which group types work for all three. |
| Task-specific administrative access | Use the role breakdown in Step 1. Policy authoring, alert review and audit search can be separate assignments. |
| A cost and cleanup plan | The lab creates no Azure resources and requires no pay-as-you-go or preview feature. Existing licences still cost money. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. No other completed lab is required, and no
> preconfigured demo tenant or default DLP policy is assumed.

> 💡 **Why** If you completed
> [Data risk assessment with DSPM](../../Purview%20DSPM/Data%20risk%20assessment%20with%20DSPM/README.md),
> its findings about oversharing on a site can motivate which SIT and location
> to protect here. It is optional. The device-based counterpart of this lab is
> [Endpoint DLP from audit to block](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md).

If you do not yet have a SIT and verified synthetic content, prepare them with
the information protection owner first. This lab consumes the existing
detection configuration; it does not teach its creation.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real identifiers,
  message traces, portal exports and screenshots in your approved private
  evidence location; publish only a sanitized summary.
- Portal labels can change. If a location, scope control or option differs,
  use the linked current guidance and keep the policy off or in simulation
  until the difference is understood.

---
## Key references

- [Create and deploy a DLP policy](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [DLP policy reference: locations, scoping, actions and overrides](https://learn.microsoft.com/en-us/purview/dlp-policy-reference).
- [Learn about simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn).
- [Get started with simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-get-started).
- [Create a DLP policy to protect email](https://learn.microsoft.com/en-us/purview/dlp-create-policy-cc-email).
- [Create a DLP policy for SharePoint and OneDrive sharing](https://learn.microsoft.com/en-us/purview/dlp-create-policy-spo-odb-external).
- [DLP for Microsoft Teams](https://learn.microsoft.com/en-us/purview/dlp-microsoft-teams).
- [User notifications and policy tips](https://learn.microsoft.com/en-us/purview/dlp-use-notifications-and-policy-tips).
- [Policy tip support by app](https://learn.microsoft.com/en-us/purview/dlp-policy-tips-reference).
- [Get started with DLP alerts](https://learn.microsoft.com/en-us/purview/dlp-alerts-get-started).
- [Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from the contributor's local
`Data_Loss_Prevention_Demo_Guide_V2.0_01_2023.docx`, titled *Microsoft Data
Loss Prevention Demo Guide* (January 2023), and the contributor's local notes
titled *DLP New Features Demo Notes*. The contributor explicitly confirmed
permission to adapt their workflow on 2026-12-08 and requested fresh public
instructions. That confirmation is specific to this adaptation, not approval
to publish other local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guide's create policy → test email → test sharing → test Teams sequence is acknowledged here. |
| Changes | Replaced the retired compliance portal, demo-tenant personas, template-based rollout and sharing to outside recipients with the current Purview portal, one custom policy scoped to a lab group and one test site, internal-only tests and an off → simulation → enforce → off sequence. SIT creation is a prerequisite and is excluded. Added licensing, least-privilege roles, waits, evidence correlation and cleanup. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, tenant details or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners supply synthetic content appropriate to their existing SIT; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare the test scope and baseline](Step1-Prepare-Scope-and-Baseline.md) →
