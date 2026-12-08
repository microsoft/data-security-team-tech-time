# Step 3 — Edit, delete and verify retention

> **Duration:** 13 minutes | **Mode:** Hands-on
>
> **Goal:** Act as an ordinary site member to edit one file and delete another, then compare the preserved copies you observe with what the policy should produce.

---
## Table of Contents

- [3.1 Act as the test user](#31-act-as-the-test-user)
- [3.2 Look for the Preservation Hold library](#32-look-for-the-preservation-hold-library)
- [3.3 Check the Recycle Bin and version history](#33-check-the-recycle-bin-and-version-history)
- [3.4 Compare expected and observed results](#34-compare-expected-and-observed-results)
- [3.5 Diagnose an unexpected result](#35-diagnose-an-unexpected-result)
- [3.6 Note recent changes this lab doesn't test](#36-note-recent-changes-this-lab-doesnt-test)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Act as the test user

Start only after the readiness gate in
[Step 2 — Create a retain-only policy](Step2-Create-Retain-Only-Policy.md)
has passed. Confirm that fewer than about three weeks have passed since you
seeded the files.

In a separate browser profile or private window, sign in as `<test-user-1>`
and open the test site's **Documents** library:

1. Open `TTT-Retention-A-Edit.docx` in Word for the web. Add a line such as
   `Edited by the test user during the retention lab.` and close the file.
2. Delete `TTT-Retention-B-Delete.docx`.
3. Don't open or change `TTT-Retention-C-Control.docx`.

Record the time of each action.

> 💡 **Why** Retention doesn't stop users from working. The test user can
> still edit and delete files as normal; the policy keeps copies in the
> background. Using an ordinary member, not an administrator, shows what a
> real user would experience.

---
## 3.2 Look for the Preservation Hold library

For SharePoint, Learn describes the **Preservation Hold library** as a hidden
system location that's created when needed, if one doesn't already exist for
the site. Under a retention policy, editing or deleting a file that is being
retained puts a copy there. Since July 2022, all versions of a retained file
are kept together in a single file in that library.

As the site owner, open **Site contents** for the test site and look for the
**Preservation Hold Library**:

- If it's visible, open it read-only and look for copies of files A and B.
- If it isn't visible, record that. The Learn pages reviewed for this lab
  don't state when, or to whom, the library appears in **Site contents**.
  Look again later in the session or the next day.

> ⚠️ **Watch out** Don't edit, delete, move or rename anything in the
> Preservation Hold library, and don't change its permissions. Learn states
> that it isn't designed to be used interactively and that directly editing,
> deleting or moving retained files is unsupported. Use eDiscovery tools to
> find or retrieve retained content.

> 💡 **Why** The library counts toward the site's storage quota. A busy site
> under a broad retention policy can grow much faster than its visible
> libraries suggest.

---
## 3.3 Check the Recycle Bin and version history

As the test user or site owner, open the site's **Recycle Bin**. File B should
appear there after the delete. Don't restore it or empty the Recycle Bin.

The retention copy and the Recycle Bin item are separate: the Recycle Bin
follows normal SharePoint behavior, while the retained copy is kept for the
policy's retention period.

> 🔍 **Prove it to yourself** As the test user, open the version history of
> file A and try to delete an older version. Learn states that users can't
> delete versions while content is under a retention policy. Microsoft's
> troubleshooting article quotes this message:
> `Versions of this item cannot be deleted because it is on hold or retention policy.`
> Record the exact message you see. This optional check doesn't change the
> file.

---
## 3.4 Compare expected and observed results

Record observations without overwriting the expected results.

| Test | Action | Expected result | Observed result | Pass? |
| --- | --- | --- | --- | --- |
| Readiness | Read the policy status and Policy lookup | Status **Success**; lab policy listed for the exact site URL | | |
| A: edit | Test user edits file A | File A shows the new line in **Documents**; a copy of the earlier content is retained in the Preservation Hold library | | |
| B: delete | Test user deletes file B | File B is gone from **Documents** and is in the Recycle Bin; a copy is retained in the Preservation Hold library | | |
| C: control | No action | File C is unchanged and has no copy in the Preservation Hold library | | |
| Versions (optional) | Test user tries to delete an older version of A | The delete is blocked with a retention message | | |
| Library visibility | Site owner opens **Site contents** | Not documented; record whether and when it appears | | |
| Live files deleted by the policy | None expected | No file disappears unless a user deleted it | | |

> 🔍 **Prove it to yourself** The pattern is the evidence: A and B leave
> retained copies, C doesn't, and nothing is deleted by the policy itself.

---
## 3.5 Diagnose an unexpected result

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| Policy status shows an error | Distribution failed | Retry distribution as shown in Step 2, then wait for **Success** before repeating the test |
| Policy lookup doesn't list the lab policy | Wrong URL, or distribution isn't finished | Enter the exact site URL with no wildcards; recheck the status |
| No Preservation Hold library is visible | It's a hidden system location, it hasn't been created yet, or the policy hadn't applied when the user acted | Record the result; recheck later. Don't change site permissions to reveal it |
| A copy of B exists but not of A | File A was treated as new content (no copy on first edit), or the edit came before the policy applied | Compare file A's creation time with the policy's creation time and record the gap |
| A copy of C exists | Someone edited C, or another policy applies | Check C's version history and the Policy lookup baseline from Step 1 |
| No copies at all, days after **Success** | The files' retention period has expired, or the site isn't indexed | Check the creation times against the 30-day period and confirm search indexing is on |
| The site is connected to a Microsoft 365 group | Wrong site type for this location | Stop; release the policy in Step 4 and recreate the lab on a communication site |

Never widen the scope, add a delete action or create a second policy to make
a result appear.

---
## 3.6 Note recent changes this lab doesn't test

These retention changes appear in Learn's
[policy creation guidance](https://learn.microsoft.com/en-us/purview/create-retention-policies),
reviewed on 2026-12-08. They are context only, not steps:

- **Teams call logs:** from late April 2026, retention policies support newly
  created Teams call logs. That separate policy is created and modified only
  with PowerShell and is read-only in the portal.
- **Copilot interactions:** beginning 15 January 2027, policies for the
  legacy **Teams chats and Copilot interactions** location are treated as
  Teams-only. Microsoft 365 Copilot interactions need their own retention
  policy.
- **Archive and priority cleanup:** both are explained in Step 1. Neither
  belongs in a retain-only test.

---
## ✅ What you built

- [ ] `<test-user-1>` edited file A and deleted file B, and left file C untouched.
- [ ] I recorded whether the Preservation Hold library appeared and which copies it held.
- [ ] I recorded the Recycle Bin result for file B.
- [ ] I completed the expected-versus-observed table with actual observations.
- [ ] I didn't edit, delete or move anything in the Preservation Hold library.

---
## References

- [Learn about retention for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint).
- [How retention works for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint#how-retention-works-for-sharepoint-and-onedrive).
- [Common settings for retaining and deleting content](https://learn.microsoft.com/en-us/purview/retention-settings).
- [Create and configure retention policies](https://learn.microsoft.com/en-us/purview/create-retention-policies).
- [Compliance policy blocking deletion of site or versions](https://learn.microsoft.com/en-us/troubleshoot/sharepoint/sites/compliance-policy-blocking-site-deletion).

➡️ **Continue:** [Step 4 — Release the policy and clean up](Step4-Release-and-Clean-Up.md)
