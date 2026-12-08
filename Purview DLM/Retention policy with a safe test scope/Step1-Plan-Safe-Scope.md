# Step 1 — Plan a safe retention scope

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Choose a retention design that can't delete content or escape its test site, confirm least-privilege access, and prepare one new site with synthetic files before any policy exists.

---
## Table of Contents

- [1.1 Choose a retention policy, not a label](#11-choose-a-retention-policy-not-a-label)
- [1.2 Choose a static scope of one site](#12-choose-a-static-scope-of-one-site)
- [1.3 Know what wins and what this lab avoids](#13-know-what-wins-and-what-this-lab-avoids)
- [1.4 Record names and confirm access](#14-record-names-and-confirm-access)
- [1.5 Create the test site](#15-create-the-test-site)
- [1.6 Seed synthetic files and record a baseline](#16-seed-synthetic-files-and-record-a-baseline)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Choose a retention policy, not a label

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant before making changes.

Microsoft Purview offers two ways to apply retention settings. This lab uses
the first one.

| | Retention policy | Retention label |
| --- | --- | --- |
| Applies to | Locations (containers) such as SharePoint sites, mailboxes and OneDrive accounts | Individual items, such as one document or email |
| Travels with the content | No; it's tied to the location | Yes; it stays with the item within Microsoft 365 |
| SharePoint behavior when users act | Editing or deleting a file keeps a copy | A standard label keeps a copy only when the file is deleted |
| Good first test because… | One setting, one location, no per-item decisions | Needs a label, a label policy and item-level choices |

> 💡 **Why** A retention policy on one site has the smallest number of moving
> parts. You can predict which files it affects, and you release it by
> deleting the policy. Labels are a sensible later topic once you have seen
> how retained copies behave.

---
## 1.2 Choose a static scope of one site

A retention policy's scope is either **static** or **adaptive**:

- A **static** scope uses locations you choose. For SharePoint, you can keep
  **All sites** or list specific sites to include. Static policies that list
  specific sites have per-policy limits.
- An **adaptive** scope uses a query, such as a site property or user
  attribute. The query is re-evaluated daily, so membership changes over time.
  Adaptive scopes need E5-class licences and can be limited to administrative
  units.

This lab uses a **static** scope with **one included site**. You can read the
complete scope on the policy itself, and it can't grow because a directory
attribute changed. Treat adaptive scopes as concept-only here.

> ⚠️ **Watch out** In a static policy, the default for the SharePoint location
> is **All sites**. Step 2 changes that to one site. A policy left at the
> default would cover every classic and communication site in the tenant.

---
## 1.3 Know what wins and what this lab avoids

Several retention settings can apply to the same item. Learn's
[principles of retention](https://learn.microsoft.com/en-us/purview/retention#the-principles-of-retention-or-what-takes-precedence)
resolve conflicts in this order:

1. Retention wins over deletion.
2. The longest retention period wins.
3. Explicit wins over implicit for deletion.
4. The shortest deletion period wins.

Priority cleanup is the exception: it is designed to supersede these
principles. Because retention wins over deletion, an existing
organization-wide policy can keep copies longer than your lab policy does.
Section 1.6 checks for that before you start.

This lab deliberately does **not** use the following settings:

| Setting | Why it's excluded |
| --- | --- |
| **Preservation Lock** (restrictive policy) | After a policy is locked, no one, including a global administrator, can turn it off or delete it. Locations can be added but not removed, and the retention period can be extended but not shortened. A lab must be releasable. |
| **Delete-only** or **retain then delete** | These actions remove content automatically. If a delete policy's single included site were ever removed, the location would revert to all sites and the deletion would apply tenant-wide. |
| **Retain forever** | Retained copies would never age out, so the cleanup could never finish. |
| **Archive retained items** | This option uses Microsoft 365 Archive, needs E5 licensing plus pay-as-you-go billing and isn't enabled by default. It adds cost without adding to this test. |
| **Priority cleanup** | It deliberately overrides retention and eDiscovery holds to delete content. It needs its own Priority Cleanup Admin role and approvals. |
| **Adaptive scopes** | Concept only, as explained in section 1.2. |

> ⚠️ **Watch out** If a portal page or script suggests a lock, a delete action
> or a broader location to "make the test work", stop. Ask the tenant owner
> instead of widening the blast radius.

---
## 1.4 Record names and confirm access

Use the following new object names. If they already exist, choose a new
suffix and use it consistently; don't overwrite someone else's objects. Keep
real URLs and account names in a private working note.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| Retention role group | TTT Retention Managers - lab01 (custom, **Retention Management** role only) | Remove members; delete it if it was created for this lab |
| SharePoint site | TTT Retention Lab 01 at `https://<tenant>.sharepoint.com/sites/ttt-retention-lab01` | Delete only after retention is released (Step 4) |
| Synthetic files | `TTT-Retention-A-Edit.docx`, `TTT-Retention-B-Delete.docx`, `TTT-Retention-C-Control.docx` | Delete after the policy is released |
| Retention policy | TTT DLM retain-only - lab01 | Delete in Step 4 |
| Test user | `<test-user-1>`, a Member of the site | Remove from the site; preserve the account if it existed before |

Confirm the access you actually need:

1. The retention administrator is in a custom role group that holds the
   **Retention Management** role. Learn also lists the broader Compliance
   Administrator role group; prefer the narrower one. A reviewer who only
   reads policies needs **View-Only Retention Management**.
2. The retention administrator is **not** restricted to an administrative
   unit. Restricted administrators can't configure policies that include
   SharePoint sites.
3. Nobody in the lab holds **Priority Cleanup Admin**.
4. A SharePoint Administrator is available to create the site in section 1.5.
   The retention administrator doesn't need access to the site's content to
   create the policy.

> 💡 **Why** Least privilege limits what a mistake can do. The Retention
> Management role can create and delete retention policies; it doesn't grant
> priority cleanup or SharePoint administration.

---
## 1.5 Create the test site

As a SharePoint Administrator, sign in to the SharePoint admin center. On the
**Active sites** page, select **Create**, then **Communication site**. Use the
site name and address from section 1.4, choose a language and make a lab
administrator the owner.

Then, as the site owner:

1. Add `<test-user-1>` to the site's **Members** group so they can edit and
   delete files. A licence is needed for owners and members.
2. Open the settings for the **Documents** library and confirm that
   versioning is on. Learn states that versioning is on by default for
   libraries, with at least 500 major versions.
3. Leave the site's search indexing on. Learn notes that retention depends on
   sites being indexed.

> 💡 **Why** A communication site isn't connected to a Microsoft 365 group,
> so it belongs to the **SharePoint classic and communication sites**
> location. A group-connected team site would need the **Microsoft 365 Group
> mailboxes & sites** location instead, which also covers the group mailbox.
> A brand-new site has no history, so every retained copy is one you created.

---
## 1.6 Seed synthetic files and record a baseline

Before any lab policy exists, create three Word documents in the site's
**Documents** library. Give each one a single line of fictional text, for
example:

```text
Contoso synthetic retention test file A. Not real data. Will be edited.
Contoso synthetic retention test file B. Not real data. Will be deleted.
Contoso synthetic retention test file C. Not real data. Control; leave as is.
```

Record each file's name and creation time.

> 💡 **Why** Learn notes that new content isn't copied to the Preservation
> Hold library the first time it's edited. Files that already exist when the
> policy applies give a cleaner edit test. Step 2 starts the retention period
> from when items were created, so these times matter.

Now record which retention settings already apply to the site:

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com) as
   the retention administrator.
2. Open **Solutions** > **Data Lifecycle Management** and find
   [Policy lookup](https://learn.microsoft.com/en-us/purview/retention#policy-lookup).
3. Choose the option for sites, enter the **exact** site URL (wildcards
   aren't supported) and record every policy listed.

> 🔍 **Prove it to yourself** A new site would usually show no retention
> policies, or only organization-wide policies. If an organization-wide
> SharePoint policy is listed, it also retains your files and may keep
> copies after this lab ends. Record it, and don't change it.

---
## ✅ What you built

- [ ] I can explain why this lab uses a retention policy rather than a label.
- [ ] I can explain why the scope is static and contains one site.
- [ ] I can name the settings this lab avoids and why each is risky.
- [ ] I recorded the lab object names and confirmed least-privilege access.
- [ ] The new communication site exists, `<test-user-1>` is a Member and versioning is on.
- [ ] Three synthetic files exist, created before any lab policy, with recorded creation times.
- [ ] I recorded the Policy lookup baseline for the exact site URL.

---
## References

- [Learn about retention policies and retention labels](https://learn.microsoft.com/en-us/purview/retention).
- [Adaptive or static policy scopes](https://learn.microsoft.com/en-us/purview/retention#adaptive-or-static-policy-scopes-for-retention).
- [Learn about adaptive scopes](https://learn.microsoft.com/en-us/purview/purview-adaptive-scopes).
- [Use Preservation Lock to restrict changes](https://learn.microsoft.com/en-us/purview/retention-preservation-lock).
- [Priority cleanup for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/priority-cleanup-onedrive-sharepoint).
- [Permissions for data lifecycle management](https://learn.microsoft.com/en-us/purview/get-started-with-data-lifecycle-management).
- [Create a SharePoint site](https://learn.microsoft.com/en-us/sharepoint/create-site-collection).
- [Learn about retention for SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/retention-policies-sharepoint).

➡️ **Continue:** [Step 2 — Create a retain-only policy](Step2-Create-Retain-Only-Policy.md)
