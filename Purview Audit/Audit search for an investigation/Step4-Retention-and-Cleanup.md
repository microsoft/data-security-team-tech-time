# Step 4 — Review retention and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Understand how long your evidence lasts, remove everything the lab created that can be removed, and record what remains.

---
## Table of Contents

- [4.1 Understand how long records last](#41-understand-how-long-records-last)
- [4.2 Remove the lab-created items](#42-remove-the-lab-created-items)
- [4.3 Record what cannot be removed](#43-record-what-cannot-be-removed)
- [4.4 Record the outcome and where to go next](#44-record-the-outcome-and-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Understand how long records last

An investigation can only find records that still exist. Before you clean up,
note how long the records you found in
[Step 3](Step3-Search-and-Compare.md) are kept:

| What | How long | Notes |
| --- | --- | --- |
| Audit (Standard) records | 180 days | Records generated before October 17, 2023 were kept for 90 days. |
| Audit (Premium) default policy | 1 year | Covers Exchange Online, SharePoint, OneDrive and Microsoft Entra records for users with an eligible E5-type licence. Records for other users, including guests, are kept for 180 days. You cannot modify this policy. |
| Custom audit log retention policies | From 7 days up to 10 years | Audit (Premium) only. Need the **Organization Configuration** role; up to 50 policies; custom policies take priority over the default. Ten-year retention needs an add-on licence. |
| Search jobs in the portal | 30 days after completion | The job and its results, not the underlying audit records |
| Your CSV export | Until you delete it | Your responsibility, not the service's |

A record's retention is set when it enters the auditing pipeline. Changing a
licence or a retention policy later affects new records, not records already
stored.

> 💡 **Why** If an incident might be investigated months later, the retention
> that applies to the people involved matters more than the search skills.
> Check licensing against the
> [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description)
> rather than assuming every user is covered.

This lab does not create a retention policy. Creating one changes how long
records are kept for the whole tenant or its users, which is a decision for
the tenant owner.

---
## 4.2 Remove the lab-created items

Work through your cleanup inventory. Remove only what this lab created.

| Item | Cleanup and verification |
| --- | --- |
| CSV export and parsed output | Delete the exported file and any copies. Confirm that none are in a synced folder, repository or shared location. |
| Downloaded copy and local folder | Delete the downloaded copy recorded in A3. In the exact folder recorded in Step 2, delete the two lab text files and then the empty folder. Leave earlier runs and unrelated files alone. |
| Search jobs | As `<audit-reviewer>`, select each `TTT Audit lab01` job in **Audit > Search** and select **Delete**. This removes the job and its results, not the audit records. Confirm the jobs no longer appear. |
| Share | As `<test-user-1>`, open **Manage access** for `TTT-Audit-lab01-report-v2.txt` and remove `<test-user-2>`'s access. Confirm `<test-user-2>` can no longer open the file. |
| Synthetic files | Delete both `TTT-Audit-lab01` files from the test location. They move to the recycle bin. Delete them from the recycle bin as well only if your test process requires it. |
| Audit Reader membership | Have the role administrator remove `<audit-reviewer>` from **Audit Reader**, or confirm that the expiration set in Step 1 has passed. Remove any temporary Exchange role used for the status check in the same way. |
| Lab site | Delete it only if it was created solely for this lab and its owner approves. |

> ⚠️ **Watch out** Do not delete the test users, remove their licences or
> change tenant audit settings as part of cleanup. Other labs may depend on
> them, and none of them were created by this lab.

---
## 4.3 Record what cannot be removed

Audit records cannot be deleted. Every record from Steps 2 and 3 remains
searchable until its retention period ends, and cleanup itself creates more:

| Cleanup action | Typical new records |
| --- | --- |
| Removing the share | `SharingRevoked`, or `SecureLinkDeleted` if a link was removed |
| Deleting the files | `FileRecycled`; `FileDeletedFirstStageRecycleBin` if you also delete the individual lab files from the first-stage recycle bin |
| Deleting search jobs | `AuditSearchDeleted` |

Record this residual data in your evidence instead of promising complete
erasure.

> 🔍 **Prove it to yourself** Audit searches in the portal are audited too,
> under the `SecurityComplianceCenter` workload. After ingestion, create a
> narrow search for operation `AuditSearchCreated` and user `<audit-reviewer>`
> over your lab window. You should find a record for each search you ran.
> Delete this extra job afterwards. Searches made with `Search-UnifiedAuditLog`
> are not audited this way.

---
## 4.4 Record the outcome and where to go next

Update your private evidence record with the test date, the ground-truth and
expected-versus-observed tables, any waits or gaps and the cleanup outcome.
If you propose an update to this lab, include only a sanitized summary. The
lab remains `draft` until an authorized run and its cleanup are recorded and
the repository's review requirements are met.

You have practiced the core of an audit investigation: a **narrow question**,
**least-privilege access**, **known ground truth**, a **scoped search**,
**evidence you can parse** and an **honest account of gaps and retention**.

Audit answers *who did what, and when*. To collect and review the **content**
itself, continue with
[eDiscovery case from search to export](../../Purview%20eDiscovery/eDiscovery%20case%20from%20search%20to%20export/README.md).
For more audit exercises, return to the [Purview Audit module](../README.md).
Reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before starting another lab.

---
## ✅ What you took away

- [ ] I can explain how long Audit (Standard) and Audit (Premium) keep records and what changes that.
- [ ] I deleted my exports, local copies, search jobs, share and synthetic files.
- [ ] The reviewer's temporary Audit Reader access is removed or has expired.
- [ ] My evidence records that audit records persist and that cleanup created new ones.

---
## References

- [Manage audit log retention policies](https://learn.microsoft.com/en-us/purview/audit-log-retention-policies).
- [Auditing solutions in Microsoft Purview: Standard and Premium](https://learn.microsoft.com/en-us/purview/audit-solutions-overview).
- [Search the audit log: search jobs and deletion](https://learn.microsoft.com/en-us/purview/audit-search).
- [Audit log activities, including Audit solution activities](https://learn.microsoft.com/en-us/purview/audit-log-activities).
- [Microsoft Purview service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

➡️ **Continue:** Return to the [Audit search for an investigation](README.md) landing page.
