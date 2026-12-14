# Step 1 — Prepare the test site and access

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Establish an authorized test boundary, confirm least-privilege access and DSPM readiness without changing tenant settings, and seed one test site with synthetic files and one deliberately overshared link.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Confirm the access you actually need](#12-confirm-the-access-you-actually-need)
- [1.3 Check DSPM readiness without changing it](#13-check-dspm-readiness-without-changing-it)
- [1.4 Seed the test site with synthetic files](#14-seed-the-test-site-with-synthetic-files)
- [1.5 Create one deliberately overshared link](#15-create-one-deliberately-overshared-link)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant and the test site before making changes.

In a private working note, record the test account, its role assignments, the
licence entitlement your licensing owner confirmed, and whether DSPM and
auditing were already set up before this lab. Use aliases such as `lab-user`
and `lab-site` in any summary intended for the repository.

Use the following object names. If they already exist, choose a new suffix and
use it consistently; don't reuse or overwrite someone else's objects.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Test SharePoint site | TTT-DSPM-Lab | Delete in Step 4 only if it was created solely for this lab and its owner agrees; otherwise remove only the lab files |
| Overshared synthetic file | TTT-DSPM-shared.docx | Remove its link in Step 4, then delete the file |
| Control synthetic file | TTT-DSPM-control.docx | Never shared; delete in Step 4 |
| Optional owner-verified SIT sample | Record the file name privately | Delete in Step 4; never share it |
| Test sharing link | One link on TTT-DSPM-shared.docx | Remove in Step 4 and verify it no longer appears |
| Custom data risk assessments | TTT DSPM - lab01 and its duplicate | Delete in Step 4 if the portal offers it; otherwise record their 30-day expiry |
| Optional Entra app registration | TTT DSPM item-level scan | Delete the secret and app in Step 4, or hand both to a named owner |
| DSPM setup, auditing and analytics | Record the existing status privately | Preserve; tenant-wide settings aren't lab objects |

> ⚠️ **Watch out** A test site inside a production tenant isn't an isolated
> lab. DSPM pages summarize data, sharing and AI activity from the whole
> tenant, so even a read-only tour can show real users' information. Use a
> tenant whose owner has authorized this exercise.

---
## 1.2 Confirm the access you actually need

Ask an authorized role administrator to prepare access. Don't grant yourself
Global Administrator to work around missing permissions; Learn recommends the
roles with the fewest permissions.

| Task | Access to arrange |
| --- | --- |
| Tour DSPM pages and view assessments (Steps 2 and 4) | A view-only assignment is enough: the **Microsoft Purview Security Reader** role group or the **Data Security Viewers** role group. |
| Create the custom assessment (Step 3) | The **Microsoft Purview Compliance Administrator** role group or the Microsoft Entra **Compliance Administrator** role. View-only roles can't create assessments. |
| See file details in assessment results | An additional **Content Explorer List Viewer** role group assignment. Learn lists **Content Explorer Content Viewer** as an alternative, but it grants more access than this lab needs. |
| Create the site, upload files and create the link | Ordinary SharePoint site-owner permissions on the test site. No SharePoint administrator role is needed. |
| Optional item-level scanning (Step 3) | A separate, owner-approved administrator holding one of the Microsoft Entra roles Learn lists for creating the app registration, and an owner decision about granting tenant-wide admin consent. |
| Turn on auditing or accept DSPM's first-run setup | Not part of this lab. These belong to the tenant owner; Learn notes that the audit setup task needs Exchange Online roles beyond the Compliance Administrator role group. |

> 💡 **Why** Separating the read-only reviewer from the assessment creator
> shows how little privilege most of DSPM needs. If one account holds both
> roles in your test tenant, record that in your private note.

---
## 1.3 Check DSPM readiness without changing it

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com)
   and select **Solutions** > **DSPM**. Don't confuse it with the previous
   versions, now named **DSPM (classic)** and **DSPM for AI (classic)**.
2. If DSPM prompts you to accept the initial setup task, **Auditing and
   analytics**, stop. That prompt means DSPM hasn't been set up in this tenant.
   Ask the tenant owner to decide whether to accept it. Record who accepted it
   and when, then allow "a day or so" for data to appear, as Learn advises,
   before you continue.
3. Open **DSPM** > **Actions** > **Setup tasks**. Read each task's status,
   estimated time and impact. Don't select any task; some create preconfigured
   one-click policies with the `DSPM for AI` prefix, and some options require
   pay-as-you-go billing.
4. Open **Solutions** > **Audit**. If a banner prompts you to start recording
   user and admin activity, auditing is off. Don't select it. Ask the tenant
   owner; turning auditing on is a tenant-wide change that can take up to 60
   minutes to take effect.
5. Record the observed status of setup and auditing in your private note.

> ⚠️ **Watch out** Learn notes that Microsoft pauses background processing of
> Microsoft 365 data in DSPM when a tenant hasn't accessed the solution for
> more than 60 days. In a rarely used test tenant, empty posture metrics can
> mean "paused" or "still processing", not "no risk". Record what you see
> rather than forcing a refresh by changing settings.

---
## 1.4 Seed the test site with synthetic files

1. Open the test site **TTT-DSPM-Lab** that you own. If you need a new site
   and your tenant restricts site creation, ask the site-creation owner
   instead of changing that setting.
2. Create two Word documents locally, each containing only the synthetic text
   below, and save them as `TTT-DSPM-shared.docx` and `TTT-DSPM-control.docx`.
   Change the first line of the control file to read `Control file`.
3. Upload both files to the site's **Documents** library.
4. Optionally, upload one synthetic file that the owner of an existing
   sensitive information type (SIT) has verified as a positive match. Don't
   invent identifiers to force a match, and never share this file.

```text
Contoso Ltd. — Team Tech Time synthetic file
This document is fictional and contains no real customer, employee or
financial data. It exists only to test a data risk assessment in an
authorized test tenant.
```

> 💡 **Why** Assessment results summarize the items found, the sensitive data
> detected and how items are shared. Synthetic files let you predict every
> count for this site, so a surprising result points to the product or the
> setup, not to unknown content.

---
## 1.5 Create one deliberately overshared link

Create exactly **one** link, on `TTT-DSPM-shared.docx` only, using a link type
that the site **already** permits. Never change site or organization sharing
settings to make a link type available; that needs a SharePoint Administrator
and affects other content.

1. In the library, select `TTT-DSPM-shared.docx` > **Share**.
2. Create one link with the audience from the route table below and set the
   permission to **Can view**. The sharing dialog shows the file's main
   (hero) link under **File link settings**; select its current audience text
   to change it. A link created with an expiration date appears under
   **Other links** instead.
3. Apply the settings and copy the link if your portal requires it to create
   the link. Don't send, post or store the link URL anywhere.

| Route | When to use it | Link to create | What the assessment can show |
| --- | --- | --- | --- |
| A | The site already allows **Anyone with the link** | An **Anyone** link, **Can view**, with an expiry of about seven days so it outlives the first assessment but not a forgotten cleanup | Learn says site-level results count links sharing data with anyone, and the optional item-level scan flags items with links for anonymous or external users. |
| B | Anyone links aren't available on this site | A **People in your organization** link, **Can view** | The site's **Monitor** tab counts items shared with everyone in the organization. Learn doesn't say the item-level scan flags organization links, so expect site-level evidence only. |

> ⚠️ **Watch out** An Anyone link gives access to whoever holds the URL,
> without sign-in. Use it only on the synthetic file, keep the expiry short,
> and treat the URL as a secret. If the maximum expiry your tenant enforces is
> shorter than the 48-hour assessment wait, use Route B instead.

Leave `TTT-DSPM-control.docx` (and any optional SIT sample) unshared: its main
link stays at **Only people added** and it has no **Other links**, so access
stays limited to people who already have access to the site.

> 🔍 **Prove it to yourself** For each file, open **Manage access** (or the
> file's sharing details). The shared file should show exactly one link with
> your chosen audience and **Can view**; the control file should show no link
> broader than **Only people added**. Record the route, audience, permission,
> expiry and creation time (UTC) as your baseline. Don't record the URL.

---
## ✅ What you built

- [ ] I recorded the authorized test boundary and the object names I'll clean up.
- [ ] I confirmed least-privilege roles for viewing and for creating an assessment.
- [ ] I recorded DSPM setup and auditing status without changing either.
- [ ] I uploaded synthetic files to one test site that I own.
- [ ] I created exactly one test link on the shared file and recorded its baseline.

---
## References

- [Learn about Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about).
- [Setup tasks for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-setup).
- [Permissions for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions).
- [Considerations and prerequisites for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-considerations).
- [Turn auditing on or off](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).
- [How shareable links work in OneDrive and SharePoint](https://learn.microsoft.com/en-us/sharepoint/shareable-links-anyone-specific-people-organization).
- [Change the sharing settings for a site](https://learn.microsoft.com/en-us/sharepoint/change-external-sharing-site).

➡️ **Continue:** [Step 2 — Tour the posture pages read-only](Step2-Tour-Posture-Pages.md)
