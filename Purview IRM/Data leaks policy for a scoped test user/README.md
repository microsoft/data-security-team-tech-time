# Microsoft Purview — Data leaks policy for a scoped test user

> **Goal of this lab:** Create an Insider Risk Management policy from the Data leaks template for one test user, verify its configuration, generate a benign test signal and record honestly whether an alert appeared.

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
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with one licensed test user |
| Tested prerequisites | Not recorded; confirm the licences, roles, auditing and external test mailbox below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record that includes whether an alert appeared |
| Limitations | Policy health, trigger behavior, alert generation and cleanup have not been validated; whether one benign test message crosses the default thresholds is not established; device, HR connector and departing-user scenarios are not covered |
| Cleanup results | Not executed; Step 4 offers a keep-or-remove fork, restores recorded settings and removes temporary roles; activity, alert and audit history can persist |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- A recorded baseline of the tenant-wide Insider Risk Management (IRM)
  settings you touch, with privacy pseudonymization still on.
- The smallest set of policy indicators this test needs, enabled with the IRM
  owner's authorization.
- A new policy from the **Data leaks** template that includes only one test
  user and uses default thresholds.
- An expected-versus-observed record of policy health, scope, trigger, users
  in scope and whether an alert appeared.
- A decision to keep the policy for the triage lab or to remove it and restore
  the recorded baseline.

You will send one synthetic attachment from the test user to an external test
mailbox that you control and are authorized to use. There is no need for real
sensitive content, an HR connector, onboarded devices, seeded demo activity or
automation. **Departing-user (data theft) policies, HR connectors, device
onboarding and alert triage are outside this lab.**

---
## The big picture

```text
+---------------------+    +---------------------+    +---------------------+
| Baseline + roles    |    | Data leaks policy   |    | Benign test signal  |
| Record settings;    | -> | <test-user-1> only; | -> | Synthetic file to   |
| minimal indicators  |    | trigger + defaults  |    | authorized external |
+---------------------+    +---------------------+    +---------------------+
                                                                 |
                                                                 v
+---------------------+    +---------------------+    +---------------------+
| Keep for triage     |    | Record observed     |    | Readiness gates     |
| OR delete policy;   | <- | Health, scope and   | <- | Sent and delivered  |
| restore baseline    |    | alert: yes or no    |    | -> user in scope    |
|                     |    |                     |    | -> alert or none    |
+---------------------+    +---------------------+    +---------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare roles and review settings](Step1-Prepare-Roles-and-Settings.md) | Arrange least-privilege roles, record the settings baseline and enable only the indicators the test needs | Yes: Hands-on | 15 minutes |
| 2 | [Step 2 — Create a Data leaks policy for the test user](Step2-Create-Data-Leaks-Policy.md) | Choose a trigger, include one test user and keep default thresholds | Yes: Hands-on | 15 minutes |
| 3 | [Step 3 — Verify the policy and generate a test signal](Step3-Verify-and-Test-Signal.md) | Check health and scope, send a synthetic attachment and use readiness gates | Yes: Hands-on | 15 minutes |
| 4 | [Step 4 — Keep or remove the lab policy](Step4-Keep-or-Remove.md) | Keep the policy for triage, or delete it and restore the baseline | Yes: Hands-on | 10 minutes |

**Total active time:** 55 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes if you still need the test
user, licence assignments, role assignments, owner authorization or an
external test mailbox.
**Propagation/processing waits:** Additional and excluded from active time.
Role changes can take up to 30 minutes. Microsoft Learn states that alerts
from activity indicators start after about 24 hours, and a user enters scope
only after a triggering event. Policy deletion can take up to 72 hours. Use
the readiness gates in Step 3 rather than a timer alone.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization from the tenant's IRM owner for an isolated nonproduction Microsoft 365 tenant | IRM settings such as privacy and policy indicators apply to **every** IRM policy in the tenant, not only to this lab. |
| A dedicated test user, `<test-user-1>`, with IRM entitlement | The service description lists IRM in, for example, Microsoft 365 E5 and Microsoft 365 E5 Insider Risk Management. Verify the current service description for every user whose activity is monitored. |
| An Exchange Online mailbox for the test user | The recommended trigger uses an email indicator. Guest accounts can't be included in IRM policies. |
| An external test mailbox you control, `<external-test-recipient>` | The test signal is an email with a synthetic attachment sent outside the organization. Use only a recipient you own and are authorized to send test data to. |
| Auditing turned on in the tenant | IRM relies on audit data for the activities it detects. Auditing is on by default; Step 1 shows how to confirm it. |
| Task-specific administrative access | IRM Admins can configure policies but can't see alerts. Step 1 lists separate, expiring role assignments. |
| A cleanup plan | Policy indicators and other settings are shared. Record their values before changing anything so Step 4 can restore them. This lab doesn't enable pay-as-you-go indicators, forensic evidence or Security Copilot. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. No preconfigured demo tenant, seeded activity or
> existing IRM policy is assumed, and no other lab is required for the
> recommended exfiltration-activity trigger.

> 💡 **Why** If you choose the optional DLP policy match trigger in Step 2, you
> need an existing DLP policy for Exchange, SharePoint or OneDrive that
> generates **High** severity incident reports and includes the test user.
> Complete [Cloud DLP policy tips across Microsoft 365](../../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md)
> first if you don't have one, and agree any severity change with its owner.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real identifiers,
  portal exports and screenshots in your approved private evidence location;
  publish only a sanitized summary.
- Portal labels can change. If a page, option or required permission differs,
  use the linked current guidance and don't widen the policy scope until the
  difference is understood.

---
## Key references

- [Get started with Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-configure).
- [Insider Risk Management permissions and role groups](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Insider Risk Management settings overview](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings).
- [Privacy settings and pseudonymization](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy).
- [Policy indicators](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-indicators).
- [Policy templates, including Data leaks](https://learn.microsoft.com/en-us/purview/insider-risk-management-policy-templates).
- [Create and manage policies, health and deletion](https://learn.microsoft.com/en-us/purview/insider-risk-management-policies).
- [Insider risk alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from the contributor's local
`Insider Risk Management Demo Guide_02_01_2023_V1.3.docx`, titled
*Microsoft Purview Insider Risk Management Demo Guide*, together with the
local `IRM Policy Creation.docx` and the contributor's notes titled
*Insider Risk Management — New Features Demo Notes*,
reviewed on 2026-12-08. The contributor explicitly confirmed permission to
adapt the workflow of those documents on 2026-12-08. That confirmation is
specific to this adaptation, not approval to publish other local materials or
to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guides' settings → Data leaks policy → activity → alert review workflow is acknowledged here. |
| Changes | Replaced demo-tenant assumptions, select-all indicators, broad user scope, seeded activity and automation with a recorded baseline, a minimal indicator set, one included test user, one benign synthetic signal and explicit readiness gates. HR connectors, departing-user policies and demo seeding are excluded. Added least-privilege roles, honest alert recording, waits and cleanup. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, tenant details or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners create their own synthetic attachment; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare roles and review settings](Step1-Prepare-Roles-and-Settings.md) →
