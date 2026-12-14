# Microsoft Purview — Audit search for an investigation

> **Goal of this lab:** Generate a short, known sequence of file activity as a test user, then use a least-privilege Microsoft Purview Audit search to find, read, export and compare those records against your own ground truth.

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
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with auditing already on, a browser and PowerShell on the reviewer's workstation |
| Tested prerequisites | Not recorded; confirm the licences, roles and auditing status below before execution |
| Evidence | Not collected; Step 2 supplies a ground-truth record and Step 3 an expected-versus-observed record |
| Limitations | Product execution, ingestion timing, export columns and cleanup have not been validated; Audit (Premium) features, mailbox auditing and API automation are not exercised |
| Cleanup results | Not executed; Step 4 covers exports, search jobs, synthetic files, sharing and temporary roles; audit records cannot be deleted and remain per retention |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- Confirmed, without changing anything, that auditing is on in the test
  tenant, and searched it as a reviewer who is **not** a Global
  Administrator.
- A ground-truth table of five file and sharing actions performed by one
  test user on synthetic files, with times recorded in UTC.
- A scoped Audit search job filtered by date range, user, operation names and
  record types, and the record details read for each action.
- An exported CSV parsed with PowerShell, and an expected-versus-observed
  record that explains every gap.
- A cleanup inventory that separates what you can remove (files, exports,
  search jobs, roles) from what you cannot (the audit records themselves).

Everything happens in **one test OneDrive or SharePoint site**, with
synthetic `.txt` files. You will not turn auditing on or off, create audit
retention policies, change licensing or register an application. Searching the
audit log is read-only; the activities you generate are the only new data.

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Prepare + verify  | -> | Known activity    | -> | Wait for ingest   |
| Audit Reader;     |    | Test user acts on |    | Core services:    |
| auditing is on    |    | synthetic files   |    | 60-90 min typical |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Clean up          | <- | Compare + export  | <- | Scoped search     |
| Files, jobs and   |    | Ground truth vs   |    | UTC range, user,  |
| roles; records    |    | observed; CSV +   |    | operations and    |
| stay (retention)  |    | AuditData parsed  |    | record types      |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare access and verify auditing](Step1-Prepare-and-Verify.md) | Arrange least-privilege search access and confirm, read-only, that auditing is on | Yes: Hands-on | 10 minutes |
| 2 | [Step 2 — Generate known file activity](Step2-Generate-Known-Activity.md) | Perform five timed actions as the test user and record them as ground truth | Yes: Hands-on | 10 minutes |
| 3 | [Step 3 — Search, compare and export](Step3-Search-and-Compare.md) | Run a scoped search, read the details, export the CSV and compare with ground truth | Yes: Hands-on | 20 minutes |
| 4 | [Step 4 — Review retention and clean up](Step4-Retention-and-Cleanup.md) | Understand how long records and search jobs last, then remove only lab-created items | Yes: Hands-on | 10 minutes |

**Total active time:** 50 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes or more if you still need
test accounts, licences, a test site or role assignments. Role changes may not
apply immediately; arrange them before the timed exercise.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft does not guarantee audit record latency. For core services such as
SharePoint and OneDrive, records are typically available 60–90 minutes after
the event, and can take longer. Search jobs are queued and run in the
background. Use the readiness check in Step 2 rather than a timer alone.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | The activities you generate become audit records that cannot be deleted. Use a tenant where that is acceptable. |
| Auditing **already on** in that tenant | Step 1 checks this read-only. Turning auditing on is a tenant-wide change; if it is off, stop and ask the tenant owner. Auditing is on by default for enterprise organizations but not for Microsoft 365 Business Basic, Standard or Premium tenants. |
| Audit (Standard) entitlement for the test users | Audit (Standard) is included with Microsoft 365 E3/A3/A1/G3/F3/F1, Office 365 E3/E1/A3/A1/G3/G1/F3 and Microsoft 365 Business Basic/Standard/Premium, per the current service description. Audit (Premium) is **not** required; verify entitlement for your plans. |
| Two test users: `<test-user-1>` and `<test-user-2>` | `<test-user-1>` performs the actions; `<test-user-2>` receives one internal share. Both need OneDrive or SharePoint access and should hold no admin roles. |
| A reviewer identity, `<audit-reviewer>`, in the **Audit Reader** role group | Audit Reader grants View-Only Audit Logs: search and export, but not changing audit settings. The reviewer should not be a Global Administrator. |
| Someone who can run one read-only Exchange Online PowerShell command | `Get-AdminAuditLogConfig` is the documented status check. An authorized Exchange administrator can run it for you. |
| One test location | The test user's OneDrive, or a SharePoint site created for labs. Keep all activity in one place so the search can stay narrow. |
| A workstation with a browser and PowerShell | Windows PowerShell 5.1 or PowerShell 7 is enough to parse the exported CSV. No extra modules are needed for parsing. |
| A private evidence location | Ground truth, exports and screenshots contain user names and IP addresses. Keep them out of the repository. |
| About two hours of elapsed time | Most of it is waiting for ingestion between Steps 2 and 3. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared safety checklist: an authorized test tenant, dedicated test
> identities, synthetic data and a cleanup plan. No preconfigured demo tenant is
> assumed, and no other lab is required.

> 💡 **Why** This lab works on its own. If you have already completed
> [Cloud DLP policy tips across Microsoft 365](../../Purview%20DLP/Cloud%20DLP%20policy%20tips%20across%20Microsoft%20365/README.md),
> its DLP rule matches are also audit records. Step 3 includes an optional
> search for them using the same method.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real identifiers,
  exports and screenshots in your approved private evidence location; publish
  only a sanitized summary.
- Record every time in **UTC**. The Audit search uses UTC dates, and mixing
  local time with UTC is the most common reason for an empty result.
- Portal labels can change. If a field, role name or limit differs, use the
  linked current guidance rather than widening your search or your permissions.

---
## Key references

- [Learn about auditing solutions in Microsoft Purview](https://learn.microsoft.com/en-us/purview/audit-solutions-overview).
- [Get started with auditing, including role groups](https://learn.microsoft.com/en-us/purview/audit-get-started).
- [Verify that auditing is turned on](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).
- [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search).
- [Audit log activities and operation names](https://learn.microsoft.com/en-us/purview/audit-log-activities).
- [Export, configure and view audit log records](https://learn.microsoft.com/en-us/purview/audit-log-export-records).
- [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The search → check → read-only workflow idea was adapted from
the contributor's local `Audit-playbook.md`, titled *Audit playbook for agent
use cases*, from a separate demo kit, reviewed on 2026-12-08. The contributor
explicitly confirmed permission to adapt that note on 2026-12-08. There is no
older full guide for this solution, so most of this lab is newly authored from
current public Microsoft Learn guidance. That confirmation is specific to this
adaptation, not approval to publish other local materials or to change the
repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The playbook's general idea, to run a narrow, read-only search and then check record type, operation, user, time and target, is acknowledged here. |
| Changes | Replaced the playbook's demo-specific scenarios with a self-generated, timed ground truth on synthetic files. Added a read-only auditing check, least-privilege roles, UTC handling, ingestion waits, export parsing, retention, an optional automation note and cleanup. |
| Source assets and notices | The original note remains unchanged locally. No original prose, scripts, tenant details, search catalog identifiers or scenario names are redistributed; the source acknowledgment is retained above. |
| New content | Instructions and the PowerShell snippet are newly authored using the cited public technical guidance. Learners create their own synthetic files; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare access and verify auditing](Step1-Prepare-and-Verify.md) →
