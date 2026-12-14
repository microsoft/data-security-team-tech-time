# Step 1 — Create a lab-only sensitivity label

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Record the existing labeling baseline, confirm least-privilege access and create one files-only, non-encrypting lab label without changing any existing label.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Confirm the access you actually need](#12-confirm-the-access-you-actually-need)
- [1.3 Create the lab label](#13-create-the-lab-label)
- [1.4 Check its priority without reordering other labels](#14-check-its-priority-without-reordering-other-labels)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant, the test user and the Windows device before making changes.

In a private working note, record the tenant, the admin and test accounts,
their licences and role assignments, and the Windows device with its Microsoft
365 Apps version and update channel. Use aliases such as `<test-user-1>` and
`lab-device` in any summary intended for the repository.

Use the following new object names. If an object with the same name already
exists, choose a new suffix and use it consistently; do not edit or reuse
someone else's objects.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Sensitivity label | TTT Lab - Confidential Test | Created here; kept, or unpublished and optionally deleted, in Step 4 |
| Label policy | TTT Lab - Label policy - test user | Created in Step 2; kept or deleted in Step 4 |
| Working folder | A new run folder under the test user's profile | Record its full path in Step 3; remove only the lab files you create |
| Labeled and control files | `ttt-label-positive.docx` and `ttt-label-control.docx` | Created in Step 3; kept for a follow-on lab or deleted in Step 4 |
| Existing labels, label groups, label policies, accounts, licences and device | Record privately | Preserve; do not modify |

Next, take an inventory of what already exists:

1. In the [Microsoft Purview portal](https://purview.microsoft.com), go to
   **Solutions** > **Information Protection** > **Sensitivity labels**.
2. Record each existing label, label group or parent label, and its position in
   the list. Note whether a message bar confirms that the tenant uses the
   **modern label scheme** with label groups. Learn says this scheme applies to
   tenants created from October 1, 2025, and to tenants that have migrated.
3. Open **Publishing policies** > **Label policies**. For each existing policy,
   record its name, its order, the labels it publishes, the users or groups it
   targets, and whether it sets a default label or requires users to apply a
   label.
4. Note whether any existing policy already includes your test user, for
   example by publishing to all users.

Learn explains that eligible new tenants can receive
[default labels and a default label policy](https://learn.microsoft.com/en-us/purview/default-sensitivity-labels-policies)
automatically. That default policy publishes to all users, applies a default
label and requires justification to remove or lower a label. If your tenant has
it, your test user already sees those labels. Leave the default policy alone;
Step 3 explains how to record its effects.

> ⚠️ **Watch out** Don't migrate the label scheme, edit an existing label, or
> change an existing label policy as part of this lab. Each of those is a
> tenant-level or shared change outside the lab boundary.

---
## 1.2 Confirm the access you actually need

Ask an authorized role administrator to prepare access. Do not grant yourself
Global Administrator to work around missing permissions.

| Task | Access to arrange |
| --- | --- |
| Create the label and the label policy | Membership of the **Information Protection Admins** role group, which can create, edit and delete sensitivity labels and their policies. A narrower alternative is a custom role group with the **Sensitivity Label Administrator** role. Learn also lists broader roles, such as Compliance Administrator; they grant more than this lab needs. |
| Optional: review Activity explorer in Step 3 | A separate **Information Protection Analysts** assignment for the reviewer, or another documented supported assignment |
| Optional: search the audit log in Step 3 | The **Audit Reader** role group or another assignment with the **View-Only Audit Logs** role |
| Apply the label in Word | The licensed test user's ordinary account. Applying a label needs no Purview role; the user only needs to be in the label policy. |

The admin account also needs a licence to manage sensitivity labels. Before
continuing, confirm that you can open **Information Protection** >
**Sensitivity labels** and **Publishing policies** in the Purview portal. If
a page is unavailable, resolve the licence or role issue first.

> ⚠️ **Watch out** The test user must not hold any administrator role. An
> ordinary account shows what users actually experience, and a mistake made
> while signed in as the test user can't change tenant settings.

---
## 1.3 Create the lab label

1. On the **Sensitivity labels** page, create a label:
   - Modern label scheme: select **+ Create** > **Label**.
   - Classic label scheme: select **+ Create a label**.
2. Create it as a standalone label. If the wizard offers a label group or
   parent label, don't add the lab label to an existing one; that would mix a
   test label into a production label set.
3. Enter the name and descriptions:

   | Field | Value |
   | --- | --- |
   | Name and display name | `TTT Lab - Confidential Test` |
   | Description for users | `Lab-only label for synthetic test files. Do not use for real content.` |
   | Description for admins | `Team Tech Time lab label created by <your-handle>; no encryption; published to one test user only.` |

4. On the scope page, select **Files & other data assets** only. Clear
   **Emails**, **Meetings**, and any option for groups, sites or other
   containers.
5. On the protection settings page, select only the option that applies
   **content marking**. Leave access control (encryption) off.
6. Turn on content marking and add a **header** with this text:

   ```text
   TTT LAB - CONFIDENTIAL TEST - SYNTHETIC DATA ONLY
   ```

   Leave the footer and watermark off unless you want extra visual cues.
7. Leave auto-labeling for files and emails off.
8. Review the summary and create the label. If the final page offers to
   publish the label or create a label policy now, decline. Step 2 creates a
   dedicated policy.

> 💡 **Why** Learn explains that scoping a label to **Files & other data
> assets** without **Emails** limits it to documents such as Word, Excel and
> PowerPoint files. Meetings scope would require both files and emails. The
> follow-on labs use files, so an email scope would only add surface area.

> 💡 **Why** Content marking in Word is applied immediately, so the header is
> visible evidence that doesn't depend on reporting delays. The label itself
> is metadata saved with the file; the header is only a visible cue.

> ⚠️ **Watch out** Encryption changes who can open a file and makes cleanup
> harder. The Endpoint DLP lab also expects a non-encrypting label. If you
> enabled access control by mistake, edit the lab label to remove it before
> publishing.

---
## 1.4 Check its priority without reordering other labels

The order of labels in the list sets their priority. Learn states that the
least restrictive label should be at the **top** (lowest priority) and the
most restrictive at the **bottom** (highest priority). Priority influences,
for example, whether users must justify replacing a label with a lower one,
which label auto-labeling chooses, and which label is inherited from
attachments or by Copilot.

1. Find the lab label in the list and record its position relative to your
   inventory.
2. If it sits below your organization's restrictive labels, it now outranks
   them. In a dedicated test tenant, consider moving **only the lab label**
   up with its **Actions** (**...**) menu and **Move up**, so a test label
   never outranks a production label.
3. Do not move, rename or regroup any other label. In a shared tenant, record
   the position and agree any move with the label owners.

> 💡 **Why** Your test user may also see default labels from an existing
> policy. If that policy requires justification for lowering a label, the lab
> label's priority decides whether Step 3 prompts the test user for a reason.
> Record the order now so that a prompt later has an explanation.

> 🔍 **Prove it to yourself** Open the lab label's details and confirm: files
> scope only, the header text, no access control, and no auto-labeling.
> Compare the label list with your inventory: one new label, nothing else
> changed.

---
## ✅ What you built

- [ ] I recorded authorization, licences, roles, the label scheme and the existing labels and label policies.
- [ ] My admin access is no broader than this lab needs, and the test user has no admin role.
- [ ] The lab label is scoped to files, adds a header, and has no encryption or auto-labeling.
- [ ] I recorded the lab label's priority and changed no existing label.
- [ ] I have not published the lab label yet.

---
## References

- [Create and configure sensitivity labels](https://learn.microsoft.com/en-us/purview/create-sensitivity-labels).
- [Permissions and licences for sensitivity labels](https://learn.microsoft.com/en-us/purview/get-started-with-sensitivity-labels).
- [Purview role groups and roles](https://learn.microsoft.com/en-us/defender-office-365/scc-permissions).
- [Label priority](https://learn.microsoft.com/en-us/purview/sensitivity-labels).
- [Scope labels to Office files and apply content marking](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [Default labels and policies](https://learn.microsoft.com/en-us/purview/default-sensitivity-labels-policies).
- [Label groups and the modern label scheme](https://learn.microsoft.com/en-us/purview/migrate-sensitivity-label-scheme).

➡️ **Continue:** [Step 2 — Publish the label to one test user](Step2-Publish-Scoped-Policy.md)
