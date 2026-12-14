# Step 1 — Prepare the test scope and baseline

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Confirm the existing SIT, licences and access, prepare a lab group and test site that limit the policy to two test users, and record how content behaves before the lab policy exists.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Confirm the detection prerequisite](#12-confirm-the-detection-prerequisite)
- [1.3 Confirm licences and access](#13-confirm-licences-and-access)
- [1.4 Prepare the lab group and test site](#14-prepare-the-lab-group-and-test-site)
- [1.5 Record a baseline](#15-record-a-baseline)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant, the two test users and the test site before making changes.

In a private working note, record the test users, the test site URL, licence
entitlements, assigned roles and any DLP policies that already exist in the
tenant. Use aliases such as `<test-user-1>`, `<test-user-2>` and
`https://<tenant>.sharepoint.com/sites/<test-site>` in any summary intended
for the repository.

Use the following object names. If they already exist, choose a new suffix
such as `<your-handle>` and use it consistently; do not overwrite someone
else's objects.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Existing SIT | Record the selected name privately | Prerequisite; do not modify or delete |
| Prepared positive and control content | Keep the originals unchanged | Preserve the originals; delete only lab copies |
| Lab group | TTT Cloud DLP pilot | Delete only if you created it for this lab |
| Test SharePoint site | Existing site; record its URL privately | Preserve the site; delete only lab files |
| DLP policy | TTT Cloud DLP - lab01 | Turn off, prove rollback, then delete |
| DLP rule | Block lab SIT matches | Removed with the policy |
| File, email and chat copies | Names starting `ttt-` or subjects starting `TTT` | Delete after the lab |

> ⚠️ **Watch out** A narrow scope in a production tenant is still a
> production change. Existing DLP policies also apply to your test users and
> can change what you observe, so record them before you start.

---
## 1.2 Confirm the detection prerequisite

Record the existing SIT's exact name, the confidence level and the instance
count you will use. Confirm that the SIT can be selected in a policy rule
under **Content contains > Sensitive info types**. Do not create, clone or
tune a SIT in this lab.

Prepare four synthetic items, each already verified against that SIT:

| Item | Use | Content |
| --- | --- | --- |
| Positive snippet | Email body and Teams chat | Short text containing a synthetic value your SIT is verified to match |
| Control snippet | Email body and Teams chat | The same text with that value removed or altered so it does not match |
| Positive file | SharePoint and OneDrive | A file containing the verified positive content |
| Control file | SharePoint and OneDrive | A file of the **same format** without the matching value |

Use a format that opens in Office for the web, such as `.docx`, so you can
see policy tips in the browser. Keep the originals unchanged and upload
renamed copies for each phase, for example `ttt-positive-sim.docx` and
`ttt-control-sim.docx`.

> ⚠️ **Watch out** Many SITs need supporting keywords near the value to
> reach a given confidence level. A short Teams message can lack them even
> when the full file matches. Verify the snippet **on its own** at the
> confidence level you will use, or the email and Teams tests can fail for
> reasons unrelated to the policy.

---
## 1.3 Confirm licences and access

Check both test users' licence assignments against the
[service description](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description):

| Location | What to confirm |
| --- | --- |
| Exchange, SharePoint and OneDrive | A plan that includes DLP for these services, such as Microsoft 365 E3 or E5, Office 365 E3 or E5, or Microsoft 365 Business Premium. |
| Teams chat and channel messages | A plan that includes DLP for Teams, such as Microsoft 365 E5 or Office 365 E5, with the **Microsoft Communications DLP** service plan enabled for the user. An E3-level plan covers files shared through Teams, because those files live in SharePoint and OneDrive, but not chat messages. |
| Outlook policy tips | Some Outlook for Microsoft 365 tip experiences, such as the oversharing dialog, are listed separately with E5-level licences. This lab does not depend on them. |

If Teams DLP is not licensed, leave the Teams location out in Step 2 and
record Teams as **not tested**. Do not assign extra licences just to complete
the table unless the tenant owner approves the cost.

Ask an authorized role administrator to prepare access for the lab period
only. Do not grant yourself Global Administrator to work around a missing
permission.

| Task | Access to arrange |
| --- | --- |
| Create, edit, turn on, turn off and delete the policy | A role group that includes the **DLP Compliance Management** role, such as **Compliance Data Administrator** or **Information Protection Admins**. |
| Open the policy's simulation results | Usually the same assignment as the policy author. If the simulation view is unavailable, check for the **Information Protection Admin** permission that the simulation guidance lists. |
| Review DLP alerts | A reviewer with **Manage alerts** plus **DLP Compliance Management** or **View-Only DLP Compliance Management**, for example through **Information Protection Analysts**. |
| Review Activity explorer | A supported role group such as **Information Protection Analysts** or **Information Protection Investigators**. |
| Search the audit log | A role group that includes **View-Only Audit Logs** or **Audit Logs**. |
| Create the lab group | An authorized Microsoft 365 administrator for groups. |
| Send, share and open test content | `<test-user-1>` and `<test-user-2>`, with no administrative roles. |

Record each temporary assignment and who will remove it in Step 4. Viewing
file content inside an alert needs an extra content-viewer role; this lab
does not need it.

---
## 1.4 Prepare the lab group and test site

Three of the four locations are scoped by group in Step 2. The group type
matters, because each location supports different scope objects:

| Location | Why a group, and which type |
| --- | --- |
| Exchange email | Rule evaluation supports mail-enabled security groups, distribution groups and Microsoft 365 groups. Non-mail-enabled security groups are not supported during rule evaluation. The policy applies when the **sender** is in scope. |
| OneDrive accounts | Mixing individual users and groups in one scope gives you their **intersection**, which can silently drop users. Use the group alone. |
| Teams chat and channel messages | Individual user accounts cover 1:1 and group chats only. Groups cover both chats and channel messages. |

A **Microsoft 365 group** satisfies all three. If you do not already have a
lab-only group:

1. In the Microsoft 365 admin center, go to **Teams & groups > Active teams &
   groups** and select **Add Microsoft 365 group**.
2. Name it `TTT Cloud DLP pilot` and describe it as lab-only.
3. Choose an owner your process requires, and add only `<test-user-1>` and
   `<test-user-2>` as **members**.
4. On the **Settings** page, do not add Microsoft Teams. Record the group's
   email address.
5. Confirm that the member list contains only the two test users.

> 💡 **Why** A dedicated group keeps the scope the same in three locations and
> means cleanup is one deletion. Microsoft 365 group scoping uses the group's
> **members**, not the group as an entity.

For the test site, confirm that `<test-user-1>` can upload files and that
`<test-user-2>` is a site **member** who is **not** a site owner or site
admin. When access is blocked for everyone, the file owner, the last person
to modify the file and the site admin keep access. If `<test-user-2>` holds
one of those roles, the block will not be visible.

---
## 1.5 Record a baseline

Before creating the lab policy, sign in as `<test-user-1>` in a private
browser window and send or share test content to `<test-user-2>`:

| Baseline check | Expected before the lab policy | Observed |
| --- | --- | --- |
| Outlook on the web: email with the control snippet, subject `TTT base control` | Delivered; no policy tip | Not run |
| Outlook on the web: email with the positive snippet, subject `TTT base positive` | Delivered; record any tip from an **existing** policy | Not run |
| Teams 1:1 chat: control snippet, then positive snippet | Both delivered; record any existing policy notice | Not run |
| Test site: upload `ttt-control-base.docx`; open it as `<test-user-2>` | Opens for `<test-user-2>` | Not run |

If an existing policy already shows a tip or blocks the positive snippet,
record its name and ask its owner how it will affect your results. Do not
turn off or edit existing policies to get a cleaner test.

> 🔍 **Prove it to yourself** The baseline shows that delivery, chat and site
> access work for this pair of users. Without it, a later block could come
> from broken membership or another policy rather than from your rule.

---
## ✅ What you built

- [ ] I recorded the test users, test site, existing SIT settings and existing policies privately.
- [ ] My positive and control snippets and files were verified against the SIT.
- [ ] Licences and least-privilege role assignments are confirmed and recorded for removal.
- [ ] A lab group contains only the two test users, and `<test-user-2>` is a site member but not an owner or admin.
- [ ] I recorded baseline results before the lab policy existed.

---
## References

- [DLP policy reference: location scoping](https://learn.microsoft.com/en-us/purview/dlp-policy-reference).
- [DLP permissions and policy states](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [DLP for Microsoft Teams: licensing and scope](https://learn.microsoft.com/en-us/purview/dlp-microsoft-teams).
- [Create a Microsoft 365 group in the admin center](https://learn.microsoft.com/en-us/microsoft-365/admin/create-groups/create-groups).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

➡️ **Continue:** [Step 2 — Create the policy and run a simulation](Step2-Create-and-Simulate-Policy.md)
