# Microsoft Purview — Retention policy with a safe test scope

> **Goal of this lab:** Create a retain-only retention policy scoped to one dedicated test SharePoint site, prove that edited and deleted files are preserved, and release the policy without anything being deleted automatically.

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
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with one new SharePoint communication site created for this lab |
| Tested prerequisites | Not recorded; confirm the licences, roles, site type and test user below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record |
| Limitations | Policy distribution, Preservation Hold library behavior, release and cleanup timing have not been validated; no Exchange, OneDrive, Teams, Copilot, adaptive-scope, retention-label or deletion-action coverage is claimed |
| Cleanup results | Not executed; Step 4 deletes only the lab policy and records the 30-day grace period and delayed cleanup of retained copies; other policies are preserved |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- One new, dedicated SharePoint communication site holding three synthetic
  files.
- A **static** retention policy that includes only that site, retains items
  for 30 days and then does nothing. It never deletes content automatically.
- Evidence that an edited file and a deleted file each leave a preserved copy,
  while an untouched control file does not.
- A release record that separates what ends when you delete the policy from
  what waits for a grace period and what persists for weeks afterwards.

This lab teaches retention **policies**. Retention labels, adaptive scopes,
delete actions, Preservation Lock and priority cleanup are explained as
concepts in Step 1 and deliberately left out of the hands-on path. Retention
is designed to stop data from disappearing, so its effects are slow to undo.
The scope is kept to one site you create, and the cleanup is planned before
you begin.

---
## The big picture

```text
+---------------------+    +---------------------+    +---------------------+
| New test comm. site | -> | Static retain-only  | -> | Readiness gate      |
| 3 synthetic files,  |    | policy: 1 site,     |    | Distribution status |
| seeded first        |    | 30 days, do nothing |    | + Policy lookup     |
+---------------------+    +---------------------+    +---------------------+
                                                                 |
                                                                 v
+---------------------+    +---------------------+    +---------------------+
| Release + clean up  | <- | Verify evidence     | <- | Test user acts      |
| Delete lab policy;  |    | Copies in the hold  |    | Edit file A         |
| 30-day grace, then  |    | library; control C  |    | Delete file B       |
| delayed cleanup     |    | has no copy         |    | Leave file C alone  |
+---------------------+    +---------------------+    +---------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Plan a safe retention scope](Step1-Plan-Safe-Scope.md) | Compare retention options, confirm access, create the test site and seed synthetic files | Yes: Hands-on | 15 minutes |
| 2 | [Step 2 — Create a retain-only policy](Step2-Create-Retain-Only-Policy.md) | Create a static, one-site, retain-only policy and pass the readiness gate | Yes: Hands-on | 12 minutes |
| 3 | [Step 3 — Edit, delete and verify retention](Step3-Edit-Delete-and-Verify.md) | Act as the test user, then compare expected and observed preserved copies | Yes: Hands-on | 13 minutes |
| 4 | [Step 4 — Release the policy and clean up](Step4-Release-and-Clean-Up.md) | Delete only the lab policy and record the grace period and residual data | Yes: Hands-on | 10 minutes |

**Total active time:** 50 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 20–40 minutes more if you still need a
licensed test user, a retention role group or a SharePoint administrator to
create the site. Those tasks are outside the timed exercise.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft Learn states that a retention policy can take up to seven days to be
distributed and applied. Plan the lab across at least two sessions and use the
readiness gate in Step 2 rather than a timer. After release, retained copies
remain for a 30-day grace period and are then cleaned up by timer jobs and the
second-stage Recycle Bin, so residual copies can outlive the lab by months.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | Even a narrow retention policy creates preserved copies that you can't purge on demand. The tenant owner should agree to that residual data before you start. |
| Licensing for retention policies for every owner and member of the test site | The service description lists plans such as Microsoft 365 E3/E5, Office 365 E3/E5 and Business Premium for include/exclude retention policies, and SharePoint Plan 2 for SharePoint locations. For shared locations such as SharePoint sites, owners and members need the licence; visitors don't. Check the current service description rather than relying on this summary. |
| An unrestricted retention administrator with the **Retention Management** role | Learn recommends the Compliance Administrator role group, or a custom role group with only the Retention Management role. This lab uses the narrower custom role group. Restricted administrators (assigned to administrative units) can't configure policies that include SharePoint sites. |
| A SharePoint Administrator to create the test site | Site creation in the SharePoint admin center needs SharePoint Administrator permissions. Keep this separate from the retention role. |
| A test user, `<test-user-1>`, who will be a **Member** of the new site | The edit and delete tests must be ordinary user actions, not administrator actions. |
| A **new communication site** created only for this lab | The static location **SharePoint classic and communication sites** covers communication sites. A new site has no history, so every preserved copy is one you created. Group-connected team sites need a different location and are out of scope. |
| Three synthetic Word documents | Use fictional Contoso text that clearly states it is test data. Never use real personal, customer or business content. |
| A cost and residual-data plan | The Preservation Hold library counts toward the site's storage quota. Pay-as-you-go billing is needed only for the AI app locations, which this lab doesn't use; leave the optional archive setting off. Retained copies persist after the lab, as Step 4 explains. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first
> for the shared safety checklist. No other lab is required, and no
> preconfigured demo tenant or existing retention policy is assumed.

> 💡 **Why** Retention decides what eDiscovery can still find after users edit
> or delete content. If you have completed
> [eDiscovery case from search to export](../../Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md),
> this lab shows the other side of that story. It is related and optional, not
> a prerequisite.

If the tenant already has an organization-wide SharePoint retention policy,
your new site is covered by it too. The longest retention period wins, so your
observations may reflect that policy. Step 1 records this baseline with
**Policy lookup** before you create anything.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real site URLs,
  account names, portal exports and screenshots in your approved private
  evidence location; publish only a sanitized summary.
- Portal labels can change. If a page, option or required permission differs
  from these instructions, use the linked current guidance. Never choose a
  delete option, a broader location or a lock to work around a difference.

---
## Key references

- [Learn about retention policies and retention labels](https://learn.microsoft.com/en-us/purview/retention).
- [Create and configure retention policies](https://learn.microsoft.com/en-us/purview/create-retention-policies).
- [Common settings for retaining and deleting content](https://learn.microsoft.com/en-us/purview/retention-settings).
- [Learn about retention for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint).
- [Get started with data lifecycle management, including permissions](https://learn.microsoft.com/en-us/purview/get-started-with-data-lifecycle-management).
- [Identify errors in retention policies](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365/purview/retention/identify-errors-in-retention-and-retention-label-policies).
- [Create a SharePoint site](https://learn.microsoft.com/en-us/sharepoint/create-site-collection).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from the contributor's local
`Microsoft Purview Data Lifecycle Management Demo_Apr_2022.docx`, titled
*Microsoft Purview Data Lifecycle Management Demo Guide*, reviewed on
2026-12-08. The contributor explicitly confirmed permission to adapt that
document's workflow on 2026-12-08. That confirmation is specific to this
adaptation, not approval to publish other local materials or to change the
repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guide's permissions → retention configuration → scope → submit sequence is acknowledged here. |
| Changes | Replaced the older portal experience, a retain-then-delete retention label, an auto-apply label policy built from a regulatory template and an all-sites SharePoint scope with one retain-only retention policy, a static scope of one new test site, a distribution readiness gate, user-driven edit and delete tests and an honest release. Retention labels, auto-apply policies and deletion settings are explained as concepts or excluded. Added least-privilege roles, waits, costs and cleanup. |
| Source assets and notices | The original document remains unchanged locally. No original prose, screenshots, scripts, tenant details or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners create their own synthetic files; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Plan a safe retention scope](Step1-Plan-Safe-Scope.md) →
