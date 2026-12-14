# Step 1 — Prepare access and verify auditing

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Define a narrow test boundary, give the reviewer search-only access and confirm, without changing anything, that auditing is already on.

---
## Table of Contents

- [1.1 Set the test boundary](#11-set-the-test-boundary)
- [1.2 Arrange least-privilege access](#12-arrange-least-privilege-access)
- [1.3 Verify that auditing is on](#13-verify-that-auditing-is-on)
- [1.4 Open the Audit search page as the reviewer](#14-open-the-audit-search-page-as-the-reviewer)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Set the test boundary

An investigation starts with a question and a scope. Write yours down before
you generate any activity, in your private evidence record:

| Item | Lab value |
| --- | --- |
| Tenant | `<tenant>.onmicrosoft.com`, authorized for testing |
| Acting user | `<test-user-1>@<tenant>.onmicrosoft.com` |
| Share recipient | `<test-user-2>@<tenant>.onmicrosoft.com` |
| Reviewer | `<audit-reviewer>@<tenant>.onmicrosoft.com` |
| Test location | `<test-user-1>`'s OneDrive, or one lab site such as `https://<tenant>.sharepoint.com/sites/<your-handle>-audit-lab` |
| File name prefix | `TTT-Audit-lab01` |
| Question | "Which file and sharing actions did `<test-user-1>` perform on `TTT-Audit-lab01` files, and when?" |

Start a **cleanup inventory** in the same record. Add a row every time you
create something: a file, a share, a role assignment, a search job, an export.

> 💡 **Why** A unique file prefix and a single acting user let you search
> narrowly. A narrow search returns quickly, exposes less unrelated user
> activity to the reviewer, and makes gaps easy to explain.

---
## 1.2 Arrange least-privilege access

Separate the people and permissions. No one in this lab needs to be a Global
Administrator.

| Task | Who | Access needed |
| --- | --- | --- |
| Search and export the audit log | `<audit-reviewer>` | Member of the **Audit Reader** role group in the Microsoft Purview portal. It contains the View-Only Audit Logs role: search and export only. |
| Add the reviewer to Audit Reader | An authorized role administrator | The **Role management** role in Microsoft Purview |
| Check the auditing status | An authorized Exchange administrator | Permission to run `Get-AdminAuditLogConfig` in Exchange Online PowerShell |
| Perform the test actions | `<test-user-1>` | Ordinary user access to the test location; no admin roles |
| Turn auditing on or off | Not in this lab | The Audit Logs role in Exchange Online; a tenant-wide decision for the tenant owner |

Ask the role administrator to add the reviewer:

1. In the [Microsoft Purview portal](https://purview.microsoft.com), go to
   **Settings > Roles and scopes > Role groups**.
2. Select **Audit Reader**, then **Edit**.
3. **Choose users**, select `<audit-reviewer>`, then **Select**.
4. Select the reviewer and use **Edit expiration** to set an end date a few
   days after your planned test. The minimum is one day.
5. Do **not** assign administrative units for this lab. Select **Next**,
   **Save** and **Done**.
6. Add the assignment and its expiry date to your cleanup inventory.

> ⚠️ **Watch out** **Audit Manager** also contains the Audit Logs role, which
> can change audit settings. You only need **Audit Reader**. Do not add the
> reviewer to broader groups to "make the search work".

> 💡 **Why** A reviewer restricted to administrative units sees only
> user-generated records for users in those units. Keeping this assignment
> organization-wide avoids a confusing partial result. If your organization
> requires scoped reviewers, make sure both test users are in scope and note it
> as a deviation.

Expiring assignments are removed automatically, with no warning beforehand.
Removing the assignment yourself in Step 4 is still the expected cleanup.

---
## 1.3 Verify that auditing is on

Auditing is on by default for enterprise organizations. It is **not** on by
default for Microsoft 365 Business Basic, Standard or Premium tenants, or for
unmanaged tenants on free trials of enterprise licences. When auditing is
off, every search returns nothing, so check first.

Have the authorized Exchange administrator run this **read-only** check in
[Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell):

```powershell
Connect-ExchangeOnline -UserPrincipalName <exchange-admin>@<tenant>.onmicrosoft.com
Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
Disconnect-ExchangeOnline -Confirm:$false
```

| Result | Meaning | What you do |
| --- | --- | --- |
| `UnifiedAuditLogIngestionEnabled : True` | Auditing is on | Record the check time (UTC) and continue. |
| `UnifiedAuditLogIngestionEnabled : False` | Auditing is off | **Stop.** Do not continue the lab. |

> ⚠️ **Watch out** Run the command in **Exchange Online PowerShell**. The same
> cmdlet exists in Security & Compliance PowerShell, but there the property
> is always `False` and tells you nothing.

> ⚠️ **Watch out** If auditing is off, turning it on is a **tenant-wide**
> change made with `Set-AdminAuditLogConfig` by someone with the Audit Logs
> role. Only the tenant owner can authorize it. Records then start to flow
> after up to 60 minutes, and changes to the auditing status are themselves
> audited. This lab does not make that change for you.

If no Exchange administrator is available, the reviewer can use the portal
check in 1.4 instead. Record which check you used.

---
## 1.4 Open the Audit search page as the reviewer

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com)
   as `<audit-reviewer>`, ideally in a separate browser profile from the test
   user.
2. Select the **Audit** solution card. If it is not shown, select
   **View all solutions** and choose **Audit** under **Core**.
3. Confirm that the **Search** page opens and shows the search fields and the
   search-job dashboard.
4. Look for a banner prompting you to start recording user and admin activity.
   Such a banner means auditing is **off**. Do not select it; stop, as in 1.3.

> 🔍 **Prove it to yourself** You can open the Search page as the reviewer,
> there is no recording banner, and the reviewer's role is Audit Reader, not an
> administrator role. Record all three facts and the time you checked.

If the Audit page does not open, wait for the role assignment to apply, sign
out and in again, and recheck the role group membership. Do not grant a
broader role as a shortcut.

---
## ✅ What you built

- [ ] I recorded the tenant, users, location, file prefix and question.
- [ ] `<audit-reviewer>` is in **Audit Reader** only, with an expiry date, and is not a Global Administrator.
- [ ] I confirmed read-only that auditing is on, or stopped because it is off.
- [ ] The reviewer can open the Audit **Search** page.
- [ ] My cleanup inventory lists the role assignment.

---
## References

- [Get started with auditing: role groups and Audit Reader](https://learn.microsoft.com/en-us/purview/audit-get-started).
- [Verify and change the auditing status](https://learn.microsoft.com/en-us/purview/audit-log-enable-disable).
- [Permissions in the Microsoft Purview portal, including expiring assignments](https://learn.microsoft.com/en-us/purview/purview-permissions).
- [Connect to Exchange Online PowerShell](https://learn.microsoft.com/en-us/powershell/exchange/connect-to-exchange-online-powershell).
- [Find the permissions required to run any Exchange cmdlet](https://learn.microsoft.com/en-us/powershell/exchange/find-exchange-cmdlet-permissions).

➡️ **Continue:** [Step 2 — Generate known file activity](Step2-Generate-Known-Activity.md)
