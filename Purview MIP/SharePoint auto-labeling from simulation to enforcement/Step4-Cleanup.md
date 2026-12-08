# Step 4 — Turn off and clean up

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Turn off and delete only the lab policy, remove the synthetic files, and record honestly what remains, including labels already applied.

---
## Table of Contents

- [4.1 Review the cleanup inventory](#41-review-the-cleanup-inventory)
- [4.2 Turn off the policy, then delete it](#42-turn-off-the-policy-then-delete-it)
- [4.3 Be clear about labels that remain](#43-be-clear-about-labels-that-remain)
- [4.4 Delete the synthetic test files](#44-delete-the-synthetic-test-files)
- [4.5 Confirm that nothing else changed](#45-confirm-that-nothing-else-changed)
- [4.6 Record the outcome and where to go next](#46-record-the-outcome-and-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Review the cleanup inventory

Use the object names from Step 1 and the evidence from the
[Step 3 record](Step3-Verify-Labels.md). Complete your evidence first:
Learn notes that deleted or recycled files can reduce the policy's progress
counts. Perform this cleanup even if a test failed.

| Item | Cleanup and verification |
| --- | --- |
| **TTT SPO auto-label - lab01** | Turn off, then delete. Confirm that it no longer appears in **Auto-labeling policies**. |
| Labels the policy applied | Expected to stay on the files; removed from the tenant only when the files are deleted (see 4.3). |
| Test files and the **TTT-autolabel-lab01** folder | Delete, then remove from both recycle bin stages if your process requires it. |
| Local copies of the synthetic files | Delete from your device after the site copies are removed. |
| Existing SIT, label and label policy | Preserve them unchanged. They are prerequisites, not resources created by this lab. |
| Tenant settings: SharePoint and OneDrive labeling, auditing | Leave unchanged. This lab never changed them. |
| Other auto-labeling, label and DLP policies | Leave unchanged. |
| Audit records and Activity explorer history | Remain; you can't delete them from this lab. |
| Evidence | Keep only the approved private record and any sanitized summary required for review. Don't commit raw exports, identifiers or screenshots. |
| Temporary roles | Let the approved expiry remove them, or ask the role administrator to remove only the lab assignments. |
| Test site and test user | Keep for later labs, or ask their owner to decide. Don't delete a site or account that existed before this lab. |

---
## 4.2 Turn off the policy, then delete it

1. In `https://purview.microsoft.com`, go to **Solutions** > **Information
   Protection** > **Policies** > **Auto-labeling policies**.
2. Select **TTT SPO auto-label - lab01** and use the policy's option to turn
   it off. Learn doesn't document the exact control for an active policy, and
   the wording can vary by portal experience. If you can't find one, use the
   PowerShell commands below. Don't touch other policies.
3. Confirm that the policy now shows as off, and record the time.
4. Select the policy again, select **Delete** and confirm the deletion.
5. Refresh the list and confirm that the policy no longer appears. Allow some
   time: the PowerShell mode values include a pending-deletion state.

As a fallback, an authorized administrator can use Security & Compliance
PowerShell after connecting with `Connect-IPPSSession`. `Disable` turns the
policy off; `Remove-AutoSensitivityLabelPolicy` deletes it:

```powershell
Set-AutoSensitivityLabelPolicy -Identity "TTT SPO auto-label - lab01" -Mode Disable
Get-AutoSensitivityLabelPolicy -Identity "TTT SPO auto-label - lab01" | Format-List Name,Mode
Remove-AutoSensitivityLabelPolicy -Identity "TTT SPO auto-label - lab01"
```

If **Edit** or **Delete** is unavailable, Learn advises checking the current
policy status and your permissions, as you did for **Turn on policy** in
Step 3.

> 💡 **Why** Turning the policy off first stops it from labeling any new or
> modified file while you finish cleanup. Learn notes that auto-labeling
> policies run continuously until they're deleted.

---
## 4.3 Be clear about labels that remain

Deleting the policy stops future evaluation. Learn doesn't describe deletion
as an undo, and it doesn't state what happens to labels a deleted policy
already applied. A sensitivity label is stored in each file's metadata and
stays with the content, so expect the labels on your positive files to remain
after the policy is deleted. Treat this as an expectation to verify, not a
documented guarantee.

🔍 **Prove it to yourself** Before you delete the files, refresh the library.
Record whether the positive files still show the label after the policy is
gone. This is a useful observation for the lab's evidence record.

This lab doesn't remove labels. Because the files are synthetic, deleting them
is the cleanup. Removing labels from real content would need a separate,
authorized process, such as a remove-label auto-labeling policy, which is out
of scope here.

---
## 4.4 Delete the synthetic test files

As the site owner:

1. Delete the three files and the **TTT-autolabel-lab01** folder from the
   document library.
2. Open the site's **Recycle bin**. Deleted items go there first.
3. If your process requires removing them from the site entirely, delete them
   from the first-stage recycle bin. They then move to the second-stage,
   site collection recycle bin, which needs owner or admin permissions to
   empty.
4. Record what you deleted and when.

Learn notes that SharePoint keeps deleted items for 93 days from the original
deletion, across both stages, unless they're removed sooner. If a retention
policy or hold applies to the site, SharePoint can keep copies in the hidden
Preservation Hold library, which you can't edit or delete yourself. Don't try
to bypass retention; record it as residual data.

Finally, delete the local copies of the synthetic files from your device.

> ⚠️ **Watch out** Delete only the lab folder and its files. Don't empty the
> whole recycle bin if it holds other people's items, and don't delete the
> test site to make cleanup look complete.

---
## 4.5 Confirm that nothing else changed

Check these items and record the result:

- The existing SIT, label and label policy are still present and unchanged.
- The **Sensitivity labels** page still shows no message to turn on the
  ability to process content in Office online files. The lab didn't change it.
- No other auto-labeling policy was edited, turned on or deleted.
- Temporary role assignments have expired or have been removed.

Historical activity and audit records don't disappear when you delete the
policy or files. They remain subject to the service's retention. Record this
residual data instead of promising complete erasure.

---
## 4.6 Record the outcome and where to go next

Update the private test record with the actual test date, the simulation and
labeling waits, expected-versus-observed results, failures and the cleanup
outcome. If proposing a repository evidence update, use a sanitized summary
and keep untested claims explicit. The lab remains `draft` until authorized
execution and cleanup are recorded and the repository's review requirements
are met.

You've practiced consuming an **existing SIT and label**, then applying
**narrow scope**, **simulation**, **enforcement** and **evidence** to
service-side labeling. A broader rollout would need representative data,
review of more sites and the tenant-wide labeling volume; this one-site test
doesn't establish production readiness.

For further exercises, return to the [Purview MIP module](../README.md). If
you've finished with the test label, follow the cleanup path in
[Publish and apply a sensitivity label](../../Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md)
to remove the label and label policy that lab created. Reuse the
[Lab Foundations checklist](../../Lab%20Foundations/README.md) before
expanding to another workload.

---
## ✅ What you took away

- [ ] I turned off, then deleted, only the lab auto-labeling policy.
- [ ] I recorded whether labels stayed on the files after the policy was deleted.
- [ ] I deleted the synthetic files and noted recycle bin and retention behavior.
- [ ] I preserved the existing SIT, label, label policy and tenant settings.
- [ ] My evidence records actual results without claiming unperformed product tests.

---
## References

- [Auto-labeling policies run until they're deleted](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#creating-an-auto-labeling-policy).
- [Set-AutoSensitivityLabelPolicy](https://learn.microsoft.com/en-us/powershell/module/exchange/set-autosensitivitylabelpolicy).
- [Get-AutoSensitivityLabelPolicy](https://learn.microsoft.com/en-us/powershell/module/exchange/get-autosensitivitylabelpolicy).
- [Remove-AutoSensitivityLabelPolicy](https://learn.microsoft.com/en-us/powershell/module/exchange/remove-autosensitivitylabelpolicy).
- [Connect to Security & Compliance PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-scc-powershell).
- [Restore deleted items from the site collection recycle bin](https://learn.microsoft.com/en-us/sharepoint/restore-deleted-items-from-site-collection-recycle-bin).
- [Learn about retention for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint).
- [Learn about sensitivity labels](https://learn.microsoft.com/en-us/purview/sensitivity-labels).

➡️ **Continue:** Return to the [SharePoint auto-labeling from simulation to enforcement](README.md) landing page.
