# Step 3 — Apply the label and collect evidence

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** As the test user, save one labeled synthetic document and one unlabeled control in a local folder, observe the label and its header, and record expected versus observed results.

---
## Table of Contents

- [3.1 Prepare a local working folder](#31-prepare-a-local-working-folder)
- [3.2 Save the labeled file](#32-save-the-labeled-file)
- [3.3 Save the control file](#33-save-the-control-file)
- [3.4 Optional: check the reporting trail](#34-optional-check-the-reporting-trail)
- [3.5 Record what actually happened](#35-record-what-actually-happened)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Prepare a local working folder

Continue only after the readiness checks in
[Step 2](Step2-Publish-Scoped-Policy.md) pass: the lab label must be listed in
the test user's desktop Word.
Sign in to the Windows device as the test user. If you plan to run the
Endpoint DLP lab next, use the device you will onboard there.

Create a working folder directly under the test user's profile, not under
Documents or Desktop, which OneDrive can redirect:

```powershell
$runName = 'TTT-Label-Lab-' + [guid]::NewGuid().ToString('N')
$lab = (New-Item -Path $env:USERPROFILE -Name $runName -ItemType Directory -ErrorAction Stop).FullName
$lab
```

Record the printed path. Confirm it is empty, local and not synchronized
before saving either file.

> ⚠️ **Watch out** Keep these lab files out of OneDrive, SharePoint, email and
> shared folders. The follow-on Endpoint DLP lab expects local originals that
> stay unchanged.

---
## 3.2 Save the labeled file

1. In desktop Word, create a new blank document and type this synthetic text:

   ```text
   TTT label lab positive sample. Synthetic text only; contains no real data.
   ```

2. Select the sensitivity bar next to the file name at the top of the window,
   or select **Home** > **Sensitivity**. Choose **TTT Lab - Confidential Test**.
3. Observe that the header `TTT LAB - CONFIDENTIAL TEST - SYNTHETIC DATA ONLY`
   appears straight away, and that the window shows the label name.
4. If Word asks for a justification, an existing policy requires one for
   removing or lowering a label. Record the prompt, give a short test reason,
   and check the label order that you recorded in
   [Step 1](Step1-Create-Lab-Label.md#14-check-its-priority-without-reordering-other-labels).
5. Save the document as a Word document (`.docx`) named
   `ttt-label-positive.docx` in the new folder whose path you recorded.
6. Close Word, reopen the file, and confirm that the lab label and the header
   are still present.

> 💡 **Why** Reopening the file proves that the label was saved with the
> document. A label shown only during the editing session isn't evidence that a
> follow-on lab can rely on.

---
## 3.3 Save the control file

1. Create a **new blank document**. Don't use **Save As** on the positive
   file; a copy of a labeled file keeps its label.
2. Type this synthetic text:

   ```text
   TTT label lab control sample. Synthetic text only; no lab label.
   ```

3. Don't select the lab label. If the sensitivity bar shows **No label**, leave
   it as it is.
4. If an existing policy applies its own default label, leave that label and
   record its name. The control only has to be **without the lab label**.
5. Save as `ttt-label-control.docx` in the same folder. Close and reopen it,
   then confirm that it has no lab label and no lab header.

> ⚠️ **Watch out** Typing the header text into a document doesn't apply a
> sensitivity label. Only the label selected from the Sensitivity menu writes
> label metadata to the file.

This pair satisfies the **Existing sensitivity label** route of the
[Endpoint DLP lab](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md#prerequisites):
a same-tenant, file-scoped, non-encrypting label published to the test user
and visible in desktop Word; a positive `.docx` carrying that exact label; a
control `.docx` in the same format without it; and both stored locally. Keep
both files unchanged as originals. That lab makes its own working copies.

---
## 3.4 Optional: check the reporting trail

The document is the primary evidence. Reporting is a useful second view, but
it arrives later and isn't guaranteed to be quick.

> 🔍 **Prove it to yourself** After at least 60–90 minutes, a reviewer with
> Activity explorer access can open Activity explorer in the Purview portal.
> Filter for the **Sensitivity labels applied, changed, or removed** activity
> set or the **Label applied** activity, the test user and the time range.
> Learn lists **Sensitivity label applied** as captured when a labeled
> document is saved in native Office apps, including Word.

> 🔍 **Prove it to yourself** A reviewer with an audit role can search the
> audit log for **Applied sensitivity label to file**. Learn lists the
> operation as `SensitivityLabelApplied` for Microsoft 365 Apps and
> `FileSensitivityLabelApplied` for Office for the web.

Activity explorer gets its data from the audit log. Learn states that events
from core services typically appear 60–90 minutes later and other services can
take longer, with no guaranteed time. If auditing is off in your tenant, skip
this check rather than changing a tenant-wide setting for this lab.

---
## 3.5 Record what actually happened

Copy this table into your approved private evidence record. Replace **Not run**
only after testing; keep failures and delays.

| Check | Expected | Observed |
| --- | --- | --- |
| Lab label visible to the test user | Listed in desktop Word after propagation | Not run |
| Header after applying the label | Lab header appears immediately | Not run |
| Positive file after reopening | Lab label name shown; header present | Not run |
| Control file after reopening | No lab label (no label or an existing default label); no lab header | Not run |
| Optional second user | The lab label isn't listed | Not run |
| Optional Activity explorer or audit | A label-applied record for the positive file after the reporting delay | Not run |
| Existing labels and label policies | Unchanged from the Step 1 inventory | Not run |

Also record the Word version and channel, the label scheme, the policy
publication time, the time the label first appeared, any justification prompt
or default label, and the reporting delay you saw. Keep actual identifiers and
raw records private. A repository summary should use synthetic aliases and
state exactly which checks succeeded or failed.

| Symptom | Check before retrying |
| --- | --- |
| The lab label isn't in Word | Wait for propagation; confirm the test user is the account signed in to Word and is the only user in the lab policy; check the licence, subscription edition and Office version. Don't publish more widely. |
| No sensitivity bar or Sensitivity button | Confirm the file is a `.docx` and the Word build supports the sensitivity bar; check for the retired add-in setting described in Step 2 |
| The header doesn't appear | Confirm that the label was actually applied and that content marking is set on the lab label; edits to a published label can take up to 24 hours to apply |
| The control has the lab label | Check whether it was created from the positive file and whether the lab policy sets a default label; recreate the control from a blank document |
| The control has another label | An existing policy applies a default label. That is acceptable; record it. |
| A justification prompt appears | An existing policy requires justification; compare the label order from Step 1 |
| No reporting record | Check the time range, filters, reviewer role and reporting delay; the labeled file remains the primary evidence |

Keep the lab marked `draft` if the intended sequence cannot be demonstrated.
Do not record an unrelated earlier event as evidence for your current test.

---
## ✅ What you built

- [ ] As the test user, I applied the lab label in desktop Word and saw the header.
- [ ] `ttt-label-positive.docx` reopens with the lab label and the header.
- [ ] `ttt-label-control.docx` reopens without the lab label.
- [ ] Both files are in a local, non-synchronized folder, unchanged since saving.
- [ ] My evidence record separates observed results from untested assumptions.

---
## References

- [Apply sensitivity labels to your files (end-user guidance)](https://support.microsoft.com/topic/apply-sensitivity-labels-to-your-files-and-email-in-office-2f96e7cd-d5a4-403b-8bd7-4cc636bae0f9).
- [Sensitivity bar and content marking in Office apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [Activity explorer, permissions and event timing](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Labeling events available in Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer-available-events).
- [Sensitivity label audit activities](https://learn.microsoft.com/en-us/purview/audit-log-activities).
- [Search the audit log](https://learn.microsoft.com/en-us/purview/audit-search).

➡️ **Continue:** [Step 4 — Keep or clean up the lab label](Step4-Keep-or-Cleanup.md)
