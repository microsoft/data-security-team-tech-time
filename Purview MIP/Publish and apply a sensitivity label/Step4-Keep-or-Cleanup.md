# Step 4 — Keep or clean up the lab label

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Either hand the label, policy and files to a follow-on lab, or unpublish the label and remove only lab-created items while preserving every existing label and label policy.

---
## Table of Contents

- [4.1 Choose to keep or remove](#41-choose-to-keep-or-remove)
- [4.2 Keep path: hand off to a follow-on lab](#42-keep-path-hand-off-to-a-follow-on-lab)
- [4.3 Remove path: unpublish the lab label](#43-remove-path-unpublish-the-lab-label)
- [4.4 Decide whether to delete the label](#44-decide-whether-to-delete-the-label)
- [4.5 Clean up files, access and evidence](#45-clean-up-files-access-and-evidence)
- [4.6 Record the outcome and where to go next](#46-record-the-outcome-and-where-to-go-next)
- [✅ What you took away](#-what-you-took-away)
- [References](#references)

---
## 4.1 Choose to keep or remove

Use your evidence record from [Step 3](Step3-Apply-and-Verify.md) and your
inventory from [Step 1](Step1-Create-Lab-Label.md#11-record-the-test-boundary).

| If you will… | Path |
| --- | --- |
| Run the Endpoint DLP lab with the **Existing sensitivity label** route | Keep: follow [4.2](#42-keep-path-hand-off-to-a-follow-on-lab) |
| Run the SharePoint auto-labeling lab with this label | Keep: follow [4.2](#42-keep-path-hand-off-to-a-follow-on-lab) |
| Stop here | Remove: follow [4.3](#43-remove-path-unpublish-the-lab-label) to [4.5](#45-clean-up-files-access-and-evidence) |

Record the decision. For anything you keep, record an owner and the date you
will return to this step to remove it.

---
## 4.2 Keep path: hand off to a follow-on lab

Keep the lab label, the lab policy, the test user and both files exactly as
they are:

- Don't rename the label, add encryption or change its scope. The Endpoint DLP
  lab expects a published, non-encrypting file label, and edits to a published
  label can take up to 24 hours to reach apps.
- Don't open and resave the positive or control file. Make working copies in
  the follow-on lab instead.
- Don't add users to the lab policy for convenience.

When the follow-on lab is finished, return here and complete the remove path.

---
## 4.3 Remove path: unpublish the lab label

Learn states that you can't delete a label while it's included in a label
policy, and that removing a label from its policies is less risky than
deleting it. Unpublish first:

1. Using your Step 1 inventory, confirm that no other policy publishes the lab
   label. If one does by mistake, edit **only that policy** to remove the lab
   label; change nothing else.
2. Go to **Information Protection** > **Publishing policies** >
   **Label policies** and select `TTT Lab - Label policy - test user`.
3. Delete that policy. Because it publishes only the lab label to only the
   test user, deleting it removes the lab label from the test user without
   touching any other policy.
4. Readiness check: after replication, the lab label is no longer listed in
   the test user's Sensitivity menu in desktop Word. Learn notes that this
   change also takes time to reach users and services.

Don't delete, edit or reorder any other label policy, including a default
policy that existed before this lab.

| Action | Effect on content that already has the lab label |
| --- | --- |
| Remove the label from its policies (unpublish) | Users can no longer select it, but files keep the label. Desktop apps still show the label name. Reversible by publishing it again. |
| Delete the label | Files keep the label metadata, but apps can no longer map it to a name, so no label name is shown. Reports may show the label as a GUID. No restore is documented, so treat deletion as permanent. |

---
## 4.4 Decide whether to delete the label

The lowest-risk choice is to leave the lab label **unpublished**. It's no
longer visible to users, it can be republished for a later lab, and Learn
notes that deleting a label in a production environment is very rare.

If your tenant owner wants the label deleted:

1. Wait until the unpublish readiness check in
   [4.3](#43-remove-path-unpublish-the-lab-label) passes.
2. Confirm again that no label policy includes the lab label.
3. On the **Sensitivity labels** page, select **only**
   `TTT Lab - Confidential Test` and delete it.
4. Confirm that every other label and label group still matches your Step 1
   inventory.

> ⚠️ **Watch out** Deletion isn't reversible. Deleting the label doesn't
> remove it from files that already carry it. A positive file labeled with a
> deleted label no longer fits the Endpoint DLP label route.

---
## 4.5 Clean up files, access and evidence

| Item | Cleanup |
| --- | --- |
| `ttt-label-positive.docx` and `ttt-label-control.docx` | On the remove path, use the exact folder recorded in Step 3. Delete only these two files, then the empty run folder. |
| Any copies you uploaded, emailed or synchronized by mistake | Delete only the lab copies; their recycle bins and version history can retain them for a while |
| Lab label policy | Deleted in [4.3](#43-remove-path-unpublish-the-lab-label) |
| Lab label | Unpublished; deleted only if you chose to in [4.4](#44-decide-whether-to-delete-the-label) |
| Role assignments made only for this lab | Remove them through your normal access process; preserve assignments that existed before |
| Test user, licence and device | Preserve anything that existed before; follow your organization's process for anything created for this lab |
| Existing labels, label groups and label policies | Compare with your Step 1 inventory; they should be unchanged |
| Evidence | Keep private records in the approved location; publish only a sanitized summary |

> ⚠️ **Watch out** Audit records and Activity explorer events created during
> this lab remain for their retention period. Activity explorer reports up to
> 30 days of activity. This lab doesn't delete those records; describe them as
> residual data in your evidence.

---
## 4.6 Record the outcome and where to go next

Record whether you kept or removed the lab objects, what you deleted, what
remains, who owns it, and the residual records you expect. Keep the lab marked
`draft` until a run has been recorded and reviewed.

**Where to go next:**

- [Endpoint DLP from audit to block](../../Purview%20DLP/Endpoint%20DLP%20from%20audit%20to%20block/README.md):
  choose the **Existing sensitivity label** route and use your
  labeled/control pair. Keep the lab label published to the test user and both
  files unchanged.
- [SharePoint auto-labeling from simulation to enforcement](../../Purview%20MIP/SharePoint%20auto-labeling%20from%20simulation%20to%20enforcement/README.md):
  auto-labeling policies need a file label that's created and published to at
  least one user. This lab label meets that requirement. Check that lab's own
  prerequisites before you start.

---
## ✅ What you took away

- [ ] I chose to keep or remove deliberately and recorded an owner for anything kept.
- [ ] I can explain the difference between unpublishing a label and deleting it.
- [ ] I know that deleting a label is permanent and doesn't remove it from labeled files.
- [ ] Existing labels, label groups and label policies still match my Step 1 inventory.
- [ ] I know which follow-on labs can reuse my labeled/control pair.

---
## References

- [Remove and delete sensitivity labels](https://learn.microsoft.com/en-us/purview/create-sensitivity-labels).
- [What happens to content when labels change](https://learn.microsoft.com/en-us/purview/sensitivity-labels).
- [Sensitivity labels for Office files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files).
- [Auto-labeling prerequisites](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically).
- [Activity explorer data retention](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).

➡️ **Continue:** Return to the [Publish and apply a sensitivity label](README.md) landing page.
