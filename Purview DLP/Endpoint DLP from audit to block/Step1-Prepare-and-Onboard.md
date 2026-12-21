# Step 1 — Prepare and onboard the test device

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Establish an authorized test boundary and a healthy Windows endpoint without changing production enrollment or default policies.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Confirm the existing detection prerequisites](#12-confirm-the-existing-detection-prerequisites)
- [1.3 Confirm the access you actually need](#13-confirm-the-access-you-actually-need)
- [1.4 Prepare Windows](#14-prepare-windows)
- [1.5 Onboard only the test device](#15-onboard-only-the-test-device)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant and device before making changes.

In a private working note, record the test account and device, Windows and
Defender versions, licence entitlement, assigned roles, and whether the device
was already onboarded. Use aliases such as `lab-user` and `lab-device` in any
summary intended for the repository.

Use the following new object names. If they already exist, choose a new suffix
and use it consistently; do not overwrite someone else's objects.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Existing SIT or sensitivity label | Record the selected name privately | Prerequisite; do not modify or delete |
| DLP policy | TTT Endpoint DLP - lab01 | Turn off, verify rollback, then delete |
| DLP rule | Restrict printing of lab files | Removed with the policy |
| Working folder | TTT-Endpoint-DLP under the test user's profile | Remove only the lab files you create |
| Device onboarding, accounts and licences | Record the actual existing/new status privately | Preserve anything that existed before this lab |

> ⚠️ **Watch out** An isolated VM connected to a production tenant is not an
> isolated lab. Device monitoring and existing policies can affect more than
> the new policy you create.

---
## 1.2 Confirm the existing detection prerequisites

Choose **one** route from the [prerequisite table](README.md#prerequisites).
Record the following before creating any endpoint policy:

| Route | Readiness check |
| --- | --- |
| SIT | The existing SIT is available for selection in a Devices policy. Its owner has verified a synthetic positive file and a negative control at the agreed confidence and occurrence threshold. Record those settings; do not create or tune the SIT here. |
| Sensitivity label | The existing file label is published to the test user and visible in desktop Word. The prepared positive `.docx` carries that exact label; the control does not. Both files use non-encrypting test labels, and both can be printed before this lab policy is enabled. |

For either route, use two prepared synthetic files of the **same format**.
Refer to them as the **positive file** and **control file** throughout this lab.
Keep the originals unchanged and use local working copies. For the label route,
copy the whole documents so label metadata is preserved; copying their text into
Notepad does not preserve the label.

> ⚠️ **Watch out** A label from another tenant or a label that applies only to
> sites/groups is not a suitable file-label prerequisite. If a positive/control
> pair has not been verified, stop and complete preparation separately rather
> than adding classifier or label setup to this lab.

---
## 1.3 Confirm the access you actually need

Ask an authorized role administrator to prepare access. Do not grant yourself
Global Administrator to work around missing permissions.

| Task | Access to arrange |
| --- | --- |
| Enable device onboarding and download onboarding or offboarding packages | A Microsoft Entra **Security Administrator** or **Compliance Administrator** performs this setup and any later offboarding. Purview-only role assignments, including the read-only roles below, do not satisfy these device-management permissions. |
| View the test device's details and policy sync status | Where the read-only preview is available: the Purview **View-Only Device Management** role for device details, plus DLP policy-read permission, such as **View-Only DLP Compliance Management**, for policy sync. Otherwise, the authorized setup administrator reads the status for you. |
| Create the Endpoint DLP policy | An authorized policy author with **DLP Compliance Management** through an appropriately scoped role group, or an approved **Information Protection Admins** assignment. Classifier creation and label publishing permissions are not required tasks in this lab. |
| Inspect Activity explorer | Use a separate **Information Protection Analysts** assignment for the reviewer, or another documented supported assignment. Policy authoring access alone is not proof of explorer access. |
| Run the onboarding package | Local administrator on the test device, only for setup and later authorized offboarding. |
| Open and print the samples | The licensed test user's ordinary Windows session, with no administrative role needed for the file operations. |

On 8 December 2026 Microsoft
[announced read-only device visibility in Microsoft Purview](https://techcommunity.microsoft.com/blog/microsoft-security-blog/least-privilege-device-visibility-in-microsoft-purview/4579218)
as a preview, with wider availability over the following weeks. It lets the
existing Purview **View-Only Device Management** role view the list under
**Settings > Device onboarding > Devices** and open device details. That role
alone does not show policy sync information; the account also needs DLP
policy-read permission, such as **View-Only DLP Compliance Management**. The
read-only roles do not onboard or offboard devices, change device monitoring,
or create or edit DLP policies, and this lab does not rely on them for
Activity explorer. The
[device onboarding permissions](https://learn.microsoft.com/en-us/purview/device-onboarding-overview#permissions)
on Microsoft Learn still state that device management supports only Microsoft
Entra roles, so keep the setup route above for every change.

Before requesting anything new, ask the role administrator to check your
existing effective access in the Purview portal under **Settings > Roles and
scopes > Role groups**. The announcement lists both read-only roles in the
default **Compliance Administrator**, **Compliance Data Administrator**,
**Global Reader**, **Organization Management**, **Security Administrator**,
**Security Operator** and **Security Reader** Purview role groups, provided the
group still contains both roles. These are Purview role groups, not the
similarly named Microsoft Entra roles. If something is missing, request a
custom Purview role group with only the read-only roles you lack. Do not join a
broader role group or request a Microsoft Entra role just to read device status.

Before continuing, confirm that you can open **Data loss prevention > Policies** and
**Data loss prevention > Activity explorer** in the
[Microsoft Purview portal](https://purview.microsoft.com).
If a page is unavailable, resolve the entitlement or role issue first.
If you will read device status yourself, also confirm that **Settings > Device
onboarding > Devices** opens. Otherwise, record that the setup administrator
will read it for you.

---
## 1.4 Prepare Windows

Use an existing disposable Windows 11 lab device, or prepare a VM before the
timed exercise. The [Hyper-V creation guide](https://learn.microsoft.com/en-us/windows-server/virtualization/hyper-v/get-started/create-a-virtual-machine-in-hyper-v)
is an option for an authorized host with Hyper-V available. For a Windows 11
guest, use Generation 2, Secure Boot and a virtual TPM, and meet the current
Windows 11 hardware requirements. Do not bypass installation checks or assume
a demo tenant activates Windows for you.

1. Install current supported Windows and Defender updates. Confirm Defender
   real-time protection and behavior monitoring meet the
   [onboarding prerequisites](https://learn.microsoft.com/en-us/purview/device-onboarding-overview).
   Do not disable existing security controls.
2. Confirm that the device is joined, hybrid joined or registered to the
   **test tenant**. Use its licensed test user for the exercise.
3. Install or update licensed Microsoft 365 Apps as required by the onboarding
   guidance. Intune app deployment is not required for this single-device route.
4. Confirm connectivity to the documented Endpoint DLP service endpoints.
   Resolve proxy/firewall requirements through the device owner, not by
   disabling the firewall.
5. In File Explorer, open `%USERPROFILE%` and create `TTT-Endpoint-DLP`.
   Use a new suffix if that folder already contains someone else's work.
   Ensure it is local, not synchronized, and not covered by an existing
   Endpoint DLP file-path exclusion.
6. Copy the prepared positive and control files into that folder. Open `.txt`
   files in Notepad or `.docx` files in desktop Word. For the label route,
   confirm each document's label using Word's **Sensitivity** display.
7. Before creating the lab policy, print both working copies to **Microsoft
   Print to PDF**, saving `positive-baseline.pdf` and `control-baseline.pdf`
   in the same folder. Open both PDFs and confirm their expected text.

If either baseline fails, resolve the printer/app setup, label rights or
existing policy conflict with its owner before continuing. Do not weaken
existing protections. Use the guest's own printer, not a redirected host printer.

> 💡 **Why** A working baseline separates an enforcement result from a broken
> print driver, an unsaved file or an unrelated policy.

---
## 1.5 Onboard only the test device

Device onboarding is shared with Microsoft Defender for Endpoint. If your
device is already onboarded to this tenant, skip the package deployment and
verify its status instead.

1. As the authorized setup administrator, open **Settings > Device onboarding >
   Devices** in Purview. If onboarding is not enabled, confirm the tenant-wide
   impact with the lab owner before selecting **Turn on device onboarding**.
   Existing Defender-onboarded devices can appear automatically.
2. For a new device, open the **Onboarding** page and choose the Windows
   platform and **Local Script** deployment method.
3. Download the package from **your test tenant**. Transfer it only to the
   authorized test device, extract it, and run the supplied onboarding `.cmd`
   in an elevated Command Prompt as described in the
   [local-script instructions](https://learn.microsoft.com/en-us/purview/device-onboarding-script).
   Do not put this tenant-specific package in the repository.
4. Keep the device online. Return to **Devices** and open its details.
   Confirm it appears in the correct tenant, has a recent **Last seen** value,
   and has **Configuration status: Updated**.
5. Record whether onboarding was new or pre-existing. Remove your temporary
   package copies after successful setup.

**Policy sync status** may be **Not available** before any Endpoint DLP policy
exists. That is not an enforcement test. After Step 2 creates the policy, require
an updated sync status and current sync time before testing.

> 🔍 **Prove it to yourself** Record the device's healthy configuration and the
> successful baseline print. A script exit alone does not prove that the portal
> received the device or that a policy reached it.

If onboarding or configuration remains unhealthy, follow the
[configuration and sync troubleshooting guide](https://learn.microsoft.com/en-us/purview/dlp-edlp-tshoot-sync).
Do not continue by broadening permissions or enrolling all devices.

---
## ✅ What you built

- [ ] I recorded authorization, licensing, roles and existing versus new resources.
- [ ] I have a ready-to-use SIT or published file label, with prepared positive/control files.
- [ ] Both local working copies printed successfully before the new DLP policy.
- [ ] My test device appears in the correct tenant with healthy configuration.
- [ ] I did not change tenant-wide Intune assignments or a default DLP policy.

---
## References

- [Windows device onboarding and permissions](https://learn.microsoft.com/en-us/purview/device-onboarding-overview).
- [Local-script onboarding and offboarding](https://learn.microsoft.com/en-us/purview/device-onboarding-script).
- [DLP authoring permissions](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy#permissions).
- [Sensitivity labels in Office apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [Activity explorer permissions](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer#permissions).
- [Device configuration and policy sync](https://learn.microsoft.com/en-us/purview/dlp-edlp-tshoot-sync).

➡️ **Continue:** [Step 2 — Create a narrowly scoped policy](Step2-Create-Scoped-Policy.md)
