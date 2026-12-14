# Step 1 — Prepare the test site and files

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Confirm the consumed prerequisites and least-privilege access, then place two unlabeled positive files and one unlabeled control file in a single dedicated SharePoint test site.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Confirm the consumed prerequisites](#12-confirm-the-consumed-prerequisites)
- [1.3 Confirm the access you actually need](#13-confirm-the-access-you-actually-need)
- [1.4 Create the synthetic files](#14-create-the-synthetic-files)
- [1.5 Upload the files and record a baseline](#15-upload-the-files-and-record-a-baseline)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant and the test site before making changes.

In a private working note, record the tenant (as `<tenant>.onmicrosoft.com`
in anything you share), the test site URL, the test user alias
(`<test-user-1>`), licence entitlement, assigned roles and their expiry, and
the exact names of the existing SIT and label you will consume.

Use the following object names. If they already exist, choose a new suffix and
use it consistently; don't overwrite someone else's objects.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Existing SIT | Record the selected name privately | Prerequisite; don't modify or delete |
| Existing published sensitivity label and its label policy | Record the selected names privately | Prerequisite; don't modify or delete |
| Auto-labeling policy | TTT SPO auto-label - lab01 | Turn off, then delete in Step 4 |
| Test folder | TTT-autolabel-lab01 in the test site's document library | Delete with its files in Step 4 |
| Positive files | `ttt-positive-01.docx` and `ttt-positive-02.xlsx` | Delete in Step 4 |
| Control file | `ttt-control-01.docx` | Delete in Step 4 |
| Test site, test user and licences | Record the existing or new status privately | Preserve anything that existed before this lab |

> ⚠️ **Watch out** A dedicated site in a production tenant still shares that
> tenant's other label, auto-labeling and data loss prevention policies. Check
> what else already applies to the site before you attribute any label to this
> lab.

---
## 1.2 Confirm the consumed prerequisites

These checks are read-only. If any one fails, stop and resolve it with its
owner; Learn notes that a missing prerequisite typically causes a policy to
run without labeling any files, with no error surfaced in the portal.

| Prerequisite | Readiness check |
| --- | --- |
| Existing SIT | Its owner has verified that it matches your synthetic positive content and doesn't match the control, at a recorded confidence level and instance count. If it's a custom SIT that was recently changed, use freshly created files; changing a SIT doesn't reclassify unchanged files. |
| Existing label | In **Information Protection** > **Sensitivity labels**, the label is listed, isn't a parent label, includes **Files & other data assets** in its scope and doesn't apply encryption. Record its position in the priority order. |
| Label publishing | A published label policy includes the label and the test user. Opening Word as the test user shows the label among the available labels. |
| SharePoint and OneDrive labeling | The **Sensitivity labels** page shows no message to turn on the ability to process content in Office online files. If it shows that message with a **Turn on now** button, the tenant setting is off: stop and escalate. |
| Auditing | Your tenant owner confirms that Microsoft 365 auditing is on. Learn notes that it's on by default for Microsoft 365 organizations, but not for small and medium business licences or unmanaged free-trial tenants. |
| Region | **Information Protection** > **Policies** > **Auto-labeling policies** is visible in `https://purview.microsoft.com`. |
| Other policies | No existing auto-labeling policy already targets all SharePoint sites with conditions your synthetic content could match. Record any that might, and don't edit them. |
| Test library | The library has no default sensitivity label, doesn't require check-out, and the test user is a site member. |

> 💡 **Why** A non-encrypting, file-scoped label keeps this lab focused on
> simulation and enforcement. Learn lists extra requirements for labels that
> apply encryption to SharePoint or OneDrive content, and a parent label can't
> be applied to content at all.

---
## 1.3 Confirm the access you actually need

Ask an authorized role administrator to prepare access. Prefer Microsoft
Purview role group assignments with an expiry date: Learn describes temporary
assignments that are removed automatically when they expire.

| Task | Access to arrange |
| --- | --- |
| Create, simulate, turn on, turn off and delete the policy | **Compliance Data Administrator** or **Compliance Administrator**. Learn requires one of these to move a policy from **Ready to turn on** to **On**; without it, **Turn on policy** appears greyed out. |
| Read matched file content in simulation results (optional) | The **Data Classification Content Viewer** role, included in the **Content Explorer Content Viewer** role group. Global admins don't have it by default. You can complete the lab from counts and file names without it. |
| Review the auto-labeling review pages | One of **Compliance Administrator**, **Compliance Data Administrator**, **Information Protection Admin** or **Information Protection Analyst**. |
| Review Activity explorer | A supported role such as **Information Protection Analyst**, ideally held by a separate reviewer. |
| Upload and delete the test files; remove their individual recycle-bin entries if required | Owner of the **test site only**. Don't request SharePoint Administrator for this. |
| Open the files and observe labels | The licensed test user's ordinary account as a site member, with no administrative role. |

> 💡 **Why** Splitting policy authoring, evidence review and file activity
> across separate assignments keeps the evidence attributable and limits what
> a mistake in any one role can change.

---
## 1.4 Create the synthetic files

Create three files on your own device, outside any synchronized folder:

| File | Content | Expected match |
| --- | --- | --- |
| `ttt-positive-01.docx` | A short fictional Contoso memo containing a synthetic value that your existing SIT is verified to match, with any supporting keywords and instance count the SIT needs at your recorded confidence level | Matches |
| `ttt-positive-02.xlsx` | A small fictional Fabrikam table containing the same kind of synthetic value, meeting the same thresholds | Matches |
| `ttt-control-01.docx` | A similar fictional memo of the same length with no value the SIT can match | Doesn't match |

Each file must be:

- **Unlabeled.** If Word or Excel forces you to choose a label before saving
  because of mandatory labeling, stop. A manually applied label won't be
  replaced by this policy, so the test would be invalid. Ask the label owner
  for a test user outside that requirement rather than choosing a label.
- **Not empty and not password-protected.** Learn notes that zero-byte files
  may not be labeled and that password-protected documents can't be read.
- **A supported type.** This lab uses `.docx` and `.xlsx`. It avoids PDFs,
  which are labeled only when the tenant has enabled PDF auto-labeling.

> ⚠️ **Watch out** Never paste real identifiers, customer records or values
> copied from production systems. If you aren't certain that a value is
> synthetic, don't use it.

---
## 1.5 Upload the files and record a baseline

Use the site owner account for uploading, or the test user if you prefer the
files to show that user as the author.

1. Open the test site's document library and create the folder
   **TTT-autolabel-lab01**.
2. Upload the three files into that folder. Close any app that still has them
   open, and confirm that none is checked out.
3. In the library view, show the **Sensitivity** column if it isn't already
   visible. Confirm that it's blank for all three files.
4. Open the details pane for each file. Record **Modified** and **Modified By**
   so that you can compare them after labeling.
5. Record the upload time. Upload the files **before** you create the policy
   so that classification has a chance to complete first.

> 🔍 **Prove it to yourself** The useful baseline is three files, all closed,
> checked in and unlabeled, with recorded modification details. Without this
> baseline, you can't prove later that the policy, and not something else,
> applied a label.

Keep the original files on your device until Step 4; you may need to upload
fresh copies if one is accidentally opened or edited during simulation.

---
## ✅ What you built

- [ ] I recorded the test boundary, object names and the existing SIT and label names.
- [ ] I confirmed every prerequisite with read-only checks, without changing tenant settings.
- [ ] I have only the temporary roles this lab needs and site ownership of the test site.
- [ ] Two unlabeled positive files and one unlabeled control file are in the test folder.
- [ ] I recorded a baseline with a blank Sensitivity column and the original modification details.

---
## References

- [Auto-labeling pre-flight checklist](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#pre-flight-checklist).
- [Auto-labeling for SharePoint and OneDrive, including supported files](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#auto-labeling-for-sharepoint-and-onedrive).
- [Auto-labeling classification and simulation concepts](https://learn.microsoft.com/en-us/purview/auto-label-classification-simulation).
- [Enable sensitivity labels for Office files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files).
- [Turn audit log search on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).
- [Temporary Microsoft Purview permissions](https://learn.microsoft.com/en-us/purview/purview-permissions#temporary-permissions).

➡️ **Continue:** [Step 2 — Create the policy in simulation](Step2-Create-Simulation-Policy.md)
