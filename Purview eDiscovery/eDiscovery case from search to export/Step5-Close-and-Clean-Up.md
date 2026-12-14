# Step 5 — Close out and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Understand how holds would change cleanup, then delete the local export, the case, the seeded items and the temporary access, and record what persists.

---
## Table of Contents

- [5.1 Understand holds before deleting anything](#51-understand-holds-before-deleting-anything)
- [5.2 Delete the local export](#52-delete-the-local-export)
- [5.3 Delete the export and the case](#53-delete-the-export-and-the-case)
- [5.4 Remove seeded items and temporary access](#54-remove-seeded-items-and-temporary-access)
- [5.5 Record what persists and where to go next](#55-record-what-persists-and-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 5.1 Understand holds before deleting anything

Complete this cleanup even if a check in
[Step 4](Step4-Export-and-Verify.md) failed. Your evidence record should
already hold the results.

This lab deliberately placed **no** hold. In a real case, an eDiscovery hold
is often the first action, so it is worth knowing how it would change cleanup:

| Hold fact from Learn | What it means for cleanup |
| --- | --- |
| A hold preserves content in the held locations until you remove the location or release the hold | Held content is preserved even if a user deletes it, so deleting an item no longer removes the content |
| A new hold can take up to 24 hours to take effect | Content deleted before the hold applies may not be preserved |
| Removing a mailbox, OneDrive or site from a hold applies a 30-day **delay hold** | Preserved content stays for at least another 30 days after release |
| Closing or deleting a case turns off its holds, which might cause data loss | You must disable or delete hold policies before closing a case, and delete **all** hold policies, including ones that are off, before deleting it |
| eDiscovery holds are for investigations | Learn recommends retention policies and labels, not eDiscovery holds, for long-term retention |

Before deleting the case, open its **Hold policies** tab and confirm that it
is empty.

> ⚠️ **Watch out** If a hold policy appears that you did not create, stop. A
> hold you did not place belongs to someone else's investigation or was created
> by mistake. Ask the approver before changing it, and expect the 30-day delay
> hold if it is removed.

---
## 5.2 Delete the local export

1. In File Explorer, open the **exact path recorded in Step 4**. Show hidden
   items. Match the packages and extracted folders to this run's inventory.
   If you didn't create a folder, skip this part. If the path is uncertain
   or you see anything unexpected, stop; don't guess from the folder prefix.
2. Close any open exports. Delete only the verified packages and their
   extracted contents, then delete the **now-empty** run folder. Leave its
   parent and any previous runs untouched.
3. If Windows moved those items to the Recycle Bin, use **Original location**
   to identify this run's entries and delete only those. Check the browser's
   download history for extra copies of the named packages. Don't empty the
   Recycle Bin or clear Downloads.

Confirm the recorded folder no longer exists. Deletion is not a secure erase;
use the managed, encrypted device specified in the prerequisites.

---
## 5.3 Delete the export and the case

Your private evidence record is now the only place the results should live.

1. Match the case name against your record. In that case, open the **Exports**
   tab. If this run's `TTT export` offers a delete
   option, select the ellipsis, then **Delete**, and confirm. Deleting an
   export removes its package, not the original data.
2. Confirm again that the **Hold policies** tab is empty.
3. Select **Case settings** > **Actions** > **Delete case** and confirm.
4. Return to **Cases** and confirm that the case shows **Pending delete** or no
   longer appears.

Deleting a case removes its searches, review sets, exports and other case
data, and **cannot be undone**. It is also the step that removes the review
set copy from Microsoft-managed storage.

| Action | What happens | Use when |
| --- | --- | --- |
| Close case | Holds must already be off; the case keeps its details, searches and members and can be reopened; reopening does not restore holds. Closing can take up to 60 minutes | You may need the case again |
| Delete case | All hold policies must already be deleted; searches, review sets and exports are removed permanently | The work is finished, as in this lab |

---
## 5.4 Remove seeded items and temporary access

Use the subjects, filenames, send times and test accounts in your Step 1
inventory to identify individual items. Never empty **Deleted Items** or a
OneDrive or SharePoint recycle bin.

| Item | Cleanup |
| --- | --- |
| P1, P2, C1 and C4 | As each test user, delete just these messages from **Inbox** and **Sent Items**. In **Deleted Items**, select and delete only the matching lab messages. |
| P3 and C2 | As `<test-user-1>`, delete both chat messages in Teams |
| P4 and C3 | As `<test-user-1>`, delete the two lab documents in OneDrive. In its recycle bin, select and delete only those two entries. |
| C5 (optional) | If you created the location control, delete only that document from the test site and its matching entry from the site's recycle bin. |

Deleted items can still be recoverable for a period through Recoverable Items
and recycle bins. If a retention policy, retention label or hold covers the
test users, the service can keep copies even after you delete those items. That
is expected behavior, not a cleanup failure; record it instead of trying to
work around it.

After the case is deleted, check the Step 1 role inventory. If membership
was granted for this run, ask the role administrator to remove `<your-handle>`
from the **eDiscovery Manager** subgroup (**Settings** > **Role groups** >
**eDiscovery Manager** > **Edit**) and record the time. Leave pre-existing
access unchanged. Remove temporary access last so you can delete the case.

---
## 5.5 Record what persists and where to go next

Update your private record with the cleanup outcome. Be honest about what
remains:

- **Audit records.** The audit log records eDiscovery activities such as
  creating cases and searches, generating statistics and samples, exporting,
  and creating review sets. Deleting the case does not delete those records;
  they remain for the audit retention period.
- **File access events.** Learn notes that adding SharePoint or OneDrive items
  to a review set or exporting them can record a **FileAccessed** event, so P4
  may show access by the eDiscovery service.
- **Retained copies.** Any retention policy or label on the test users may keep
  the seeded items after deletion.
- **Your evidence record.** Keep only the approved private record and a
  sanitized summary. Never commit the export, process reports or screenshots
  that show real identifiers.

> 🔍 **Prove it to yourself** Search the audit log for eDiscovery activities by
> `<your-handle>` during the lab window. You should see your own case, search,
> review set and export actions. The
> [Audit search for an investigation](../../Purview%20Audit/Audit%20search%20for%20an%20investigation/README.md)
> lab shows how.

If you later want to automate this workflow, Microsoft Graph offers eDiscovery
APIs for cases, searches, review sets and exports. Learn states that premium
operations and app-only access need E5-level licensing and that some E3
operations depend on pay-as-you-go billing. Automation is outside this lab.

**Where to go next:** eDiscovery finds content; retention decides how long it
stays. Try
[Retention policy with a safe test scope](../../Purview%20DLM/Retention%20policy%20with%20a%20safe%20test%20scope/README.md)
to see how retention keeps or removes the kind of content you searched for
here. Browse the [Purview eDiscovery module](../README.md) for related labs,
and reuse the [Lab Foundations checklist](../../Lab%20Foundations/README.md)
before your next exercise.

---
## ✅ What you took away

- [ ] I can explain how a hold preserves content and why it blocks simple deletion and case deletion.
- [ ] The local export, the export package and the case are deleted, and the review set went with the case.
- [ ] The seeded items and the temporary eDiscovery membership are removed.
- [ ] My record lists what persists: audit records, possible retained copies and my private evidence.

---
## References

- [Case settings: close and delete a case](https://learn.microsoft.com/en-us/purview/edisc-settings-cases).
- [Create an eDiscovery hold](https://learn.microsoft.com/en-us/purview/edisc-hold-create).
- [Manage eDiscovery holds](https://learn.microsoft.com/en-us/purview/edisc-hold-manage).
- [Export search results and delete exports](https://learn.microsoft.com/en-us/purview/edisc-search-export).
- [Audit log activities: eDiscovery](https://learn.microsoft.com/en-us/purview/audit-log-activities#ediscovery-activities).
- [Microsoft Graph eDiscovery API overview](https://learn.microsoft.com/en-us/graph/api/resources/security-ediscovery-apioverview?view=graph-rest-1.0).

➡️ **Continue:** Return to the [eDiscovery case from search to export](README.md) landing page.
