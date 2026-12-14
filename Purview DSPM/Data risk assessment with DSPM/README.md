# Microsoft Purview — Data risk assessment with DSPM

> **Goal of this lab:** Tour Microsoft Purview Data Security Posture Management (DSPM) read-only, run a custom data risk assessment against one test SharePoint site you seeded yourself, and prove that removing your own overshared link changes a fresh assessment's result.

**Draft lab:** These are instructions for an authorized test environment, not
evidence that the exercise has been run successfully. If you run it end to
end, share a [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md)
to help validate it.

| Lab detail | This lab |
| --- | --- |
| Level | Beginner |
| Lifecycle | draft |
| Last tested | Not tested in a live tenant |
| Consenting stewards | Unassigned |
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant where DSPM setup is already complete, with one dedicated test SharePoint site |
| Tested prerequisites | Not recorded; confirm the licences, roles, auditing status and site sharing settings below before execution |
| Evidence | Not collected; Step 4 supplies an expected-versus-observed record |
| Limitations | Assessment creation, result timing, item-level scanning, link remediation and cleanup have not been validated; no OneDrive, Fabric, AI-interaction, agent or non-Microsoft data source coverage is claimed |
| Cleanup results | Not executed; Step 4 covers the test link, synthetic files, lab assessments and any optional app registration; tenant-wide DSPM setup and auditing are preserved |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- One dedicated test SharePoint site holding synthetic files and **one**
  deliberately overshared sharing link that you created and own.
- A read-only understanding of the DSPM **Posture**, **Objectives** and
  **Reports** pages, and of how the classic DSPM experiences map to them.
- A custom data risk assessment scoped to that one site, with its results
  reviewed.
- Evidence that removing your own link changes the result of a fresh
  assessment, captured in an expected-versus-observed record.
- A cleanup record that separates lab objects from tenant-wide settings.

DSPM reads signals from across the tenant, but this lab **changes nothing
tenant-wide**. You don't accept setup tasks, apply one-click policies, use
Protect-tab actions, create labels or DLP policies, or change sharing settings.
Those are real tenant changes that belong to their owners. The only things you
create are a few files, one link, one or two assessments and, optionally, an
owner-approved app registration.

---
## The big picture

```text
+---------------------+    +---------------------+    +---------------------+
| Prepare test site   | -> | Read-only tour      | -> | Custom assessment   |
| Synthetic files +   |    | Posture, objectives |    | One site only;      |
| one test link       |    | and reports         |    | wait 48 h or more   |
+---------------------+    +---------------------+    +---------------------+
                                                                 |
                                                                 v
+---------------------+    +---------------------+    +---------------------+
| Clean up            | <- | Rerun and compare   | <- | Review results      |
| Lab objects only;   |    | Duplicate; wait     |    | Remove only your    |
| tenant setup kept   |    | 48 h; record        |    | own test link       |
+---------------------+    +---------------------+    +---------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare the test site and access](Step1-Prepare-Test-Site.md) | Confirm authorization, roles and DSPM readiness without changing them; seed synthetic files and one test link | Yes: Hands-on | 12 minutes |
| 2 | [Step 2 — Tour the posture pages read-only](Step2-Tour-Posture-Pages.md) | Read Posture, Objectives and Reports, and spot which buttons create real policies | Yes: Hands-on | 10 minutes |
| 3 | [Step 3 — Run a custom data risk assessment](Step3-Run-Custom-Assessment.md) | Read the default assessment, then create one custom assessment for the test site | Yes: Hands-on | 13 minutes |
| 4 | [Step 4 — Remediate the test link and clean up](Step4-Remediate-and-Cleanup.md) | Review results, remove your own link, rerun, record evidence and clean up | Yes: Hands-on | 15 minutes |

**Total active time:** 50 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes or more if you still need
role assignments, a dedicated test site or an owner decision about DSPM's
first-run setup. If nobody has opened DSPM in the tenant before, its required
**Auditing and analytics** setup task and the "day or so" Learn allows for
data to appear must be complete before the timed exercise. The optional
item-level route adds its own approval time for an app registration.
**Propagation/processing waits:** Additional and excluded from active time.
Learn says to wait at least 48 hours after a custom assessment runs before its
results appear, and those results don't update afterwards. The before/after
comparison therefore needs a second (duplicate) assessment and another wait of
at least 48 hours, so plan for at least four days across three short sessions.
Results expire after 30 days. The default assessment's first results take four
days and aren't needed for this lab.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant, from its owner | Even read-only DSPM pages summarize organization-wide data, sharing and AI activity. |
| DSPM already set up by the tenant owner, with auditing on | The first-run **Auditing and analytics** setup task is required to see meaningful data and is a tenant-wide decision. This lab checks the status; it doesn't change it. |
| A supporting licence for DSPM, confirmed against the current service description | Learn's DSPM prerequisites defer to the Microsoft Purview service description. When checked on 2026-12-08, it didn't list DSPM as a separate feature row: it states that data classification analytics (Content explorer and Activity explorer) needs E5/A5/G5-level licensing and points to the DSPM for AI considerations for AI licensing. Ask your licensing owner; portal access alone isn't proof of entitlement. |
| Least-privilege role assignments for the tasks in Step 1 | Creating an assessment needs a Compliance Administrator assignment; viewing works with read-only roles; item file details need an extra Content explorer role group. |
| One dedicated test SharePoint site that you own, containing no real content | The assessment is scoped to this site, and you remediate only your own items in it. |
| Site sharing settings that already permit the link you plan to create | Creating a link is an ordinary site-member action. Changing site or organization sharing settings needs a SharePoint Administrator and is outside this lab. |
| Two or three synthetic files | Use obviously fictional Contoso content. An owner-verified synthetic file that matches an existing sensitive information type (SIT) is an optional extra, not a requirement. |
| A cost and cleanup plan | The core path creates no Azure resources, Security Copilot usage or pay-as-you-go configuration. The optional item-level route creates an Entra app registration and client secret that must be removed or handed to a named owner. Some DSPM one-click policies need pay-as-you-go billing; this lab applies none. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist. No other completed lab is required, and no
> preconfigured demo tenant or preloaded scenario content is assumed. You seed
> the only content this lab inspects.

The core path uses the assessment's default site-level results and needs no
app registration. Item-level scanning, which lists individual overshared files
and offers a **Remove sharing link** action, is an optional route for tenants
whose owner approves a high-privilege app registration (see Step 3).

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- The lab spans several days because of assessment processing. Record the
  assessment names and run times so you can resume at the right step.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real identifiers,
  portal exports and screenshots in your approved private evidence location;
  publish only a sanitized summary.
- Portal labels can change. If a page, option or required permission differs,
  use the linked current guidance and don't select an action whose effect you
  can't explain.

---
## Key references

- [Learn about Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about).
- [Setup tasks for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-setup).
- [Permissions for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions).
- [Considerations and prerequisites for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-considerations).
- [Prevent oversharing with data risk assessments](https://learn.microsoft.com/en-us/purview/data-security-posture-management-oversharing).
- [Item-level scanning prerequisites and one-click policies](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations).
- [Find familiar tasks from the classic versions](https://learn.microsoft.com/en-us/purview/dspm-task-mapping).
- [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).
- [How shareable links work in OneDrive and SharePoint](https://learn.microsoft.com/en-us/sharepoint/shareable-links-anyone-specific-people-organization).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).
- [General availability announcement for the new DSPM experience (May 2026)](https://www.microsoft.com/en-us/security/blog/2026/05/21/whats-new-in-microsoft-security-may-2026/).

**Provenance:** The workflow ideas were adapted from the contributor's local
`DSPM Demo Setup and Scenarios.txt`, titled *Data Security Posture Management
(DSPM) — Demo Setup and Scenarios*, dated April 2026 and reviewed on
2026-12-08. The contributor explicitly confirmed permission to adapt that
note's workflow on 2026-12-08. There is no older full guide for this topic, so
most instructions come from current public Microsoft Learn documentation. That
confirmation is specific to this adaptation, not approval to publish other
local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The note's sequence — tour posture and objectives, glance at AI observability, run a custom data risk assessment, act on an overshared item and review reports — is acknowledged here. |
| Changes | Replaced the demo tenant, its preloaded scenario content and its preview-era descriptions with an authorized test tenant, one learner-seeded test site and a single learner-owned link. Removed agent and Security Copilot dependencies from the core path, made item-level scanning an owner-approved option, and added least-privilege roles, honest waits, an expected-versus-observed record and cleanup. Updated product status to the generally available DSPM experience verified on 2026-12-08. |
| Source assets and notices | The original note remains unchanged locally. No original prose, screenshots, scripts, tenant details, scenario or project names, or packaged assets are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners create their own synthetic files; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare the test site and access](Step1-Prepare-Test-Site.md) →
