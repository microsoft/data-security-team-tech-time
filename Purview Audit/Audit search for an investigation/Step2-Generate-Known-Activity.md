# Step 2 — Generate known file activity

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Perform five timed actions as the test user on synthetic files, record them as ground truth in UTC and wait for the records to arrive.

---
## Table of Contents

- [2.1 Create the synthetic files](#21-create-the-synthetic-files)
- [2.2 Perform the five actions](#22-perform-the-five-actions)
- [2.3 Record the ground truth](#23-record-the-ground-truth)
- [2.4 Wait for ingestion with a readiness check](#24-wait-for-ingestion-with-a-readiness-check)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Create the synthetic files

Complete [Step 1](Step1-Prepare-and-Verify.md) first, including the auditing
check. On the workstation you will use as `<test-user-1>`, create two small
text files containing obviously synthetic content:

```powershell
$runName = 'TTT-Audit-' + [guid]::NewGuid().ToString('N')
$dir = (New-Item -Path $HOME -Name $runName -ItemType Directory -ErrorAction Stop).FullName
'Synthetic Contoso lab file for an audit search exercise. No real data.' |
    Set-Content -Path (Join-Path $dir 'TTT-Audit-lab01-report.txt')
'Synthetic control file. Uploaded once; never opened, shared or renamed.' |
    Set-Content -Path (Join-Path $dir 'TTT-Audit-lab01-control.txt')
Get-ChildItem $dir
```

Record the full path (`$dir`) in your cleanup inventory. Use only a test
location without these filenames in A1; never accept an overwrite prompt.

> 💡 **Why** The **control** file is uploaded but then left alone. If the
> search later shows it being opened, downloaded or shared, something other
> than your script of actions touched it, and you need to explain that before
> trusting the rest of the evidence.

---
## 2.2 Perform the five actions

Sign in to the test location in a browser as `<test-user-1>`, using a
different browser profile from the reviewer. Use only the browser: the
OneDrive sync app produces its own, different activity records.

Keep a PowerShell window open and capture the UTC time immediately after each
action:

```powershell
(Get-Date).ToUniversalTime().ToString('yyyy-MM-dd HH:mm:ss')
```

Leave about a minute between actions so their order is unambiguous.

| # | Action as `<test-user-1>` | How |
| --- | --- | --- |
| A1 | Upload both files | Upload `TTT-Audit-lab01-report.txt` and `TTT-Audit-lab01-control.txt` to the test location. |
| A2 | View the report | Open `TTT-Audit-lab01-report.txt` in the browser, read it, then close it. |
| A3 | Download the report | Download `TTT-Audit-lab01-report.txt`. Note where the browser saved it. |
| A4 | Rename the report | Rename it to `TTT-Audit-lab01-report-v2.txt`. |
| A5 | Share internally | Share `TTT-Audit-lab01-report-v2.txt` with `<test-user-2>` only, with view access. Do not create an "Anyone" link. |

Add the downloaded copy and the share to your cleanup inventory.

> ⚠️ **Watch out** Do not share with anyone outside the test tenant, and do
> not use a real person's account as the recipient. The sharing notification
> goes to `<test-user-2>`; that mailbox should belong to the test tenant.

---
## 2.3 Record the ground truth

Copy this table into your private evidence record and fill in the times. The
**Expected** columns are hypotheses based on the documented operation names;
Step 3 tests them.

| # | Action | File | Time (UTC) | Expected operation(s) | Expected record type |
| --- | --- | --- | --- | --- | --- |
| A1 | Upload | report and control | Not run | `FileUploaded`, one per file | `SharePointFileOperation` |
| A2 | View | report | Not run | `FileAccessed`; a preview may also log `FilePreviewed` | `SharePointFileOperation` |
| A3 | Download | report | Not run | `FileDownloaded` | `SharePointFileOperation` |
| A4 | Rename | report → report-v2 | Not run | `FileRenamed` | `SharePointFileOperation` |
| A5 | Share with `<test-user-2>` | report-v2 | Not run | `SharingSet`, or `SecureLinkCreated` followed by `AddedToSecureLink` | `SharePointSharingOperation` |
| C1 | No action | control | n/a | No operation other than A1's `FileUploaded` | n/a |

Three documented behaviors shape these expectations:

- After a user accesses a file, `FileAccessed` is not logged again for the same
  user and file for five minutes. Opening the file twice in quick succession
  produces one record, not two.
- Sharing with someone already in your directory is typically recorded as
  `SharingSet`, often accompanied by a second event such as `AddedToGroup`.
  Sharing through a "specific people" link is recorded as `SecureLinkCreated`
  plus `AddedToSecureLink`, which names the recipient. Which you see depends on
  how the share was made.
- The **Workload** field reads `OneDrive` or `SharePoint` depending on where
  the files live.

> 💡 **Why** Ground truth recorded **before** you search is what makes this
> an investigation exercise rather than a tour of whatever the log contains. It
> lets you prove both that the expected records exist and that nothing
> unexpected is there.

---
## 2.4 Wait for ingestion with a readiness check

Microsoft does not guarantee how quickly audit records become searchable. For
core services, including SharePoint and OneDrive, records are typically
available **60–90 minutes** after the event, and some take longer. This wait
is excluded from the lab's active time.

After about 60 minutes, as `<audit-reviewer>`, run a tiny readiness search on
the Audit **Search** page:

1. **Date and time range (UTC):** 10 minutes before A1 to 10 minutes after A1.
2. **Activities - operations names:** `FileUploaded`
3. **Users:** `<test-user-1>`
4. **Search name:** `TTT Audit lab01 readiness - <your-handle>`

| Readiness result | What you do |
| --- | --- |
| Two `FileUploaded` records, one per file | Continue to Step 3. |
| No results yet | Wait another 30 minutes. Select the job and use **Copy this search** to rerun it unchanged. |
| Still nothing after several hours | Go to Step 3's diagnosis table before widening anything. |

Add each readiness search job to your cleanup inventory.

> ⚠️ **Watch out** Resist removing the user or date filters to "see if anything
> is there". An unfiltered search shows the reviewer other people's activity and
> does not tell you whether *your* records have arrived.

---
## ✅ What you built

- [ ] I created two synthetic files with a unique `TTT-Audit-lab01` prefix.
- [ ] I performed A1–A5 as `<test-user-1>` in the browser and left the control file alone.
- [ ] My ground-truth table has a UTC time for every action.
- [ ] A narrow readiness search returned the upload records, or I recorded how long I waited.
- [ ] My cleanup inventory lists the local folder, the downloaded copy, the share and the readiness search jobs.

---
## References

- [File, page and sharing operations in the audit log](https://learn.microsoft.com/en-us/purview/audit-log-activities).
- [Use sharing auditing in the audit log](https://learn.microsoft.com/en-us/purview/audit-log-sharing).
- [Search the audit log: latency and search fields](https://learn.microsoft.com/en-us/purview/audit-search).

➡️ **Continue:** [Step 3 — Search, compare and export](Step3-Search-and-Compare.md)
