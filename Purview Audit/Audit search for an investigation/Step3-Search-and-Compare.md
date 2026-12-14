# Step 3 — Search, compare and export

> **Duration:** 20 minutes | **Mode:** Hands-on
>
> **Goal:** Run a scoped Audit search, read the record details, export and parse the results, and compare every record with your ground truth.

---
## Table of Contents

- [3.1 Build the scoped search](#31-build-the-scoped-search)
- [3.2 Read the results and the details](#32-read-the-results-and-the-details)
- [3.3 Compare with the ground truth](#33-compare-with-the-ground-truth)
- [3.4 Export and parse the CSV](#34-export-and-parse-the-csv)
- [3.5 Diagnose differences without widening scope](#35-diagnose-differences-without-widening-scope)
- [3.6 Optional: automation and DLP pointers](#36-optional-automation-and-dlp-pointers)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Build the scoped search

Start only when the readiness search in [Step 2](Step2-Generate-Known-Activity.md)
returned the upload records. As `<audit-reviewer>`, open **Audit > Search** in
the Microsoft Purview portal and fill in only these fields:

| Field | Value | Why |
| --- | --- | --- |
| Date and time range (UTC) | 15 minutes before A1 to 30 minutes after A5 | The range is in UTC. Converting from local time is the most common cause of empty results. |
| Activities - operations names | `FileUploaded,FileAccessed,FilePreviewed,FileDownloaded,FileRenamed,SharingSet,SecureLinkCreated,AddedToSecureLink,FileDeleted,FileRecycled` | Exact operation names, separated by commas. The last two test the "no deletion" expectation. |
| Users | `<test-user-1>` | Limits the results to the acting user. |
| Search name | `TTT Audit lab01 - <your-handle>` | Makes the job easy to find and delete later. |

Leave **Keyword Search**, **Admin Units**, **Activities - friendly names**,
**Record types**, **File, folder, or site** and **Workloads** empty for this
first search. Select **Search**.

The job appears in the dashboard as **Queued**, then **In Progress**, then
**Completed**. It continues running if you close the browser. Each user can
run up to 10 search jobs at once.

> 💡 **Why** Search filters combine: a record must match **all** of them.
> Starting with the fewest filters that still answer the question avoids
> hiding records because one extra filter was wrong.

When the first job completes, select it and use **Copy this search** to build a
second job that tests the record type filter:

- Clear **Activities - operations names**.
- Set **Record types** to `SharePointSharingOperation`.
- Keep the same date range and user. Name it
  `TTT Audit lab01 sharing - <your-handle>`.

Add both jobs to your cleanup inventory.

---
## 3.2 Read the results and the details

Open the completed first job. The details page lists one row per record with
**Date (UTC)**, **IP Address**, **User**, **Record type**, **Activity**,
**Item**, **Admin Units** and **Details**.

Select each row to open its detail fly-out and check these properties:

| Property | What it tells you |
| --- | --- |
| `CreationTime` | When the record was generated, in UTC |
| `Operation` | The operation name, for example `FileDownloaded` |
| `UserId` | Who performed the action |
| `Workload` | The service: `OneDrive` or `SharePoint` here |
| `ObjectId` | The full URL of the file or folder |
| `SiteUrl`, `SourceRelativeUrl`, `SourceFileName` | The parts that make up that URL |
| `ClientIP`, `UserAgent` | The device's IP address and browser information |
| `TargetUserOrGroupName`, `TargetUserOrGroupType` | Sharing records only: who received access, and whether the target is, for example, a member, a guest or a group |

For the rename record, note which file name the record shows. For the sharing
records, confirm that the recipient is `<test-user-2>`.

> ⚠️ **Watch out** IP addresses, user agents and user names are personal data.
> Keep them in your private evidence record only. A published summary should
> use the placeholders from Step 1.

---
## 3.3 Compare with the ground truth

Copy this table into your private evidence record. Replace **Not run** only
after checking; keep mismatches.

| Check | Expected | Observed |
| --- | --- | --- |
| A1 upload | Two `FileUploaded` records, one per file, close to A1's time | Not run |
| A2 view | At least one `FileAccessed` (and possibly `FilePreviewed`) for the report | Not run |
| A3 download | One `FileDownloaded` for the report | Not run |
| A4 rename | One `FileRenamed` for the report | Not run |
| A5 share | `SharingSet`, or `SecureLinkCreated` and `AddedToSecureLink`, naming `<test-user-2>` | Not run |
| C1 control | Only `FileUploaded` for the control file | Not run |
| No deletion | No `FileDeleted` or `FileRecycled` for `TTT-Audit-lab01` files | Not run |
| Actor | Every record has `UserId` = `<test-user-1>` | Not run |
| Sharing-only search | Only A5's sharing records appear | Not run |
| Timing | Each record within a few minutes of its ground-truth time | Not run |

A difference of seconds or a few minutes between your recorded time and
`CreationTime` is normal. A difference of whole hours almost always means a
time-zone conversion error in your notes.

> 🔍 **Prove it to yourself** The strongest evidence is a complete match in
> both directions: every ground-truth action has a record, and every record
> maps to a ground-truth action. Write down any record you cannot map.

---
## 3.4 Export and parse the CSV

On the first job's details page, select **Export**. The download is a CSV
file containing up to 50,000 rows with Audit (Standard), or up to
1,000,000 with Audit (Premium). If the download is blocked, your network may
need to allow `azurefd.net`. Save the file only in your private evidence
location and add it to your cleanup inventory.

Each row has an **AuditData** column holding the full record as JSON. Parse it
with PowerShell:

```powershell
$csvPath = '<path-to-your-export>.csv'
$records = Import-Csv -Path $csvPath | ForEach-Object {
    $data = $_.AuditData | ConvertFrom-Json
    [pscustomobject]@{
        TimeUtc    = $data.CreationTime
        Operation  = $data.Operation
        User       = $data.UserId
        Workload   = $data.Workload
        RecordType = $data.RecordType
        File       = $data.SourceFileName
        SharedWith = $data.TargetUserOrGroupName
    }
}
$records | Sort-Object TimeUtc | Format-Table -AutoSize
$records | Group-Object Operation | Select-Object Name, Count
```

Check that the parsed table tells the same story as the portal view.
`RecordType` inside AuditData is a number: `6` is `SharePointFileOperation`
and `14` is `SharePointSharingOperation`.

If `AuditData` comes back empty, list the CSV's actual column names with
`(Import-Csv -Path $csvPath | Select-Object -First 1).PSObject.Properties.Name`
and adjust the property name. Excel's Power Query JSON transform is a
no-code alternative.

> 💡 **Why** The portal view is convenient, but an export is what you attach
> to an investigation record. Parsing AuditData yourself shows exactly which
> fields support each conclusion.

---
## 3.5 Diagnose differences without widening scope

| Symptom | Check before retrying |
| --- | --- |
| No results at all | Auditing status from Step 1; UTC date range; ingestion time; exact UPN; exact operation spelling. Rerun with **Copy this search**. |
| Upload found but later actions missing | Latency varies by record. Wait, then copy and rerun the same search. |
| Only one `FileAccessed` after opening the file twice | Expected: `FileAccessed` is not logged again for the same user and file within five minutes. |
| Extra `FilePreviewed` or `FileAccessedExtended` | Both are documented. `FileAccessedExtended` is logged when the same person keeps accessing a file for an extended period, to reduce repeated `FileAccessed` records. |
| The share appears as a different operation | Check `TargetUserOrGroupName`. Sharing directly and sharing through a specific-people link log different operations. |
| The sharing-only search is empty | The record type filter hides records whose type differs. Compare the **Record type** column of A5's records in the first search. |
| The control file shows activity | Read `UserId`, `ClientIP` and `UserAgent`. Something other than your script touched it, perhaps a sync client or another session. Record it; do not discard it. |
| Records outside your action times | Check whether an earlier run reused the same file prefix and date range. |
| The reviewer sees fewer records than expected | Check for administrative-unit restrictions on the reviewer's role assignment. |
| **Keyword Search** finds nothing in AuditData | Expected: keyword search covers indexed common-schema fields only, not AuditData. |

Keep the lab marked `draft` if the expected sequence cannot be demonstrated.
Do not add broader roles, remove the user filter or search all users to make
the table look complete.

---
## 3.6 Optional: automation and DLP pointers

These are pointers, not lab steps. Each needs its own authorization.

- **`Search-UnifiedAuditLog`** runs the same audit search from Exchange Online
  PowerShell. It needs the Audit Logs or View-Only Audit Logs role assigned in
  the Exchange admin center, returns up to 100 records by default, and its
  `-RecordType` parameter accepts one value. For programmatic download,
  Microsoft Learn recommends the Office 365 Management Activity API instead.
  When this lab's references were checked on 2026-12-08, the cmdlet's Learn
  reference page showed no retirement notice. Check the **Message center** in
  your tenant's Microsoft 365 admin center for current service announcements
  before building new automation on it.
- **Microsoft Graph `auditLogQuery`** (the Audit Search Graph API) is
  documented in the Microsoft Graph **v1.0** reference (checked 2026-12-08).
  You create a query with `POST /security/auditLog/queries`, wait for its
  status to reach `succeeded`, then list its records. It needs Graph
  permissions such as `AuditLogsQuery-SharePoint.Read.All` or
  `AuditLogsQuery.Read.All` and an app registration with consent, which is
  outside this lab.
- **DLP rule matches.** If you completed the Cloud DLP lab linked in the
  Prerequisites, copy your search, set the date range to that lab's test
  window and use the operation name `DlpRuleMatch`. DLP records are
  generated by the DLP service, so if the user filter returns nothing, keep the
  narrow date range and operation name and remove only the user filter.

---
## ✅ What you built

- [ ] I ran a search filtered by UTC date range, user and exact operation names, and a second search by record type.
- [ ] I read the detail fly-out for each record, including the sharing recipient.
- [ ] My expected-versus-observed table maps every action to a record and every record to an action, or explains the gap.
- [ ] I exported the CSV and parsed AuditData with PowerShell.
- [ ] My cleanup inventory lists both search jobs and the export.

---
## References

- [Search the audit log: fields, limits and export](https://learn.microsoft.com/en-us/purview/audit-search).
- [Detailed properties in the audit log](https://learn.microsoft.com/en-us/purview/audit-log-detailed-properties).
- [Export, configure and view audit log records](https://learn.microsoft.com/en-us/purview/audit-log-export-records).
- [Office 365 Management Activity API schema, including record types and DLP events](https://learn.microsoft.com/en-us/office/office-365-management-api/office-365-management-activity-api-schema).
- [Search-UnifiedAuditLog cmdlet reference](https://learn.microsoft.com/en-us/powershell/module/exchangepowershell/search-unifiedauditlog?view=exchange-ps).
- [auditLogQuery resource type, Microsoft Graph v1.0](https://learn.microsoft.com/en-us/graph/api/resources/security-auditlogquery?view=graph-rest-1.0).
- [Create auditLogQuery and its permissions](https://learn.microsoft.com/en-us/graph/api/security-auditcoreroot-post-auditlogqueries?view=graph-rest-1.0).

➡️ **Continue:** [Step 4 — Review retention and clean up](Step4-Retention-and-Cleanup.md)
