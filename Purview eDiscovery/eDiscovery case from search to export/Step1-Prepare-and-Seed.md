# Step 1 — Prepare access and seed test content

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Give the operator time-boxed, least-privilege eDiscovery access, choose a unique marker, and create a known set of marker and control items for the case to find.

---
## Table of Contents

- [1.1 Confirm the boundary and roles](#11-confirm-the-boundary-and-roles)
- [1.2 Assign least-privilege eDiscovery access](#12-assign-least-privilege-ediscovery-access)
- [1.3 Choose a unique marker](#13-choose-a-unique-marker)
- [1.4 Seed marker and control items](#14-seed-marker-and-control-items)
- [1.5 Record the seed plan and wait for indexing](#15-record-the-seed-plan-and-wait-for-indexing)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Confirm the boundary and roles

Before you touch the portal, write down who is allowed to do what. Keep this
record in your approved private evidence location.

| Role in this lab | Account | Responsibility |
| --- | --- | --- |
| Approver | A named tenant owner | Authorizes the search and export of the two test users' content |
| Role administrator | Organization Management or Role Management | Adds and later removes the operator's eDiscovery membership |
| Operator | `<your-handle>` | Creates the case, searches, reviews, exports and cleans up |
| Data sources | `<test-user-1>`, `<test-user-2>` | Create the synthetic items; never run eDiscovery |

Confirm that both test users have signed in to Outlook on the web, Teams and
OneDrive at least once, and that they hold the licences listed on the
[landing page](README.md). An unprovisioned OneDrive or mailbox cannot be added
as a data source.

> ⚠️ **Watch out** eDiscovery can search any mailbox, chat or site that the
> operator chooses. The safety boundary in this lab is procedural: the
> operator adds **only** the two test users as data sources and never searches
> the whole organization. If you are not in an isolated test tenant, stop.

---
## 1.2 Assign least-privilege eDiscovery access

The **eDiscovery Manager** role group has two subgroups:

| Subgroup | Can access | Use in this lab |
| --- | --- | --- |
| **eDiscovery Manager** | Only the cases they create or are a member of | Yes — this is enough for every task here |
| **eDiscovery Administrator** | All cases in the organization | No — broader than the task needs |

The role group includes the Case Management, Compliance Search, Custodian,
Export, Manage Review Set Tags, Preview and Review roles that this lab uses. It
also includes Hold and RMS Decrypt, which this lab does not use.

Ask the role administrator to:

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com).
2. Go to **Settings** > **Role groups** and select **eDiscovery Manager**.
3. Check whether `<your-handle>` already belongs to the **eDiscovery Manager**
   subgroup. If so, record that access as pre-existing and leave it unchanged.
   Otherwise, select **Edit** > **eDiscovery Manager** > **Choose users**,
   add only `<your-handle>` and complete the wizard.
4. For a new assignment, record the grant time and planned removal date in
   your cleanup inventory. Step 5 removes only access granted for this run.

Role changes can take time to apply. If the eDiscovery solution or a case
action is unavailable later, the operator can open **Help** in the portal and
run the **eDiscovery RBAC Check** diagnostic (`Diag:edisRBACdiag`) for their own
account.

> 💡 **Why** Adding the operator to an existing role group, rather than editing
> the roles inside it, keeps the change small and reversible. Learn warns that
> adding or removing roles on a role group removes that group from the cases it
> belongs to, so leave the built-in role list alone.

> ⚠️ **Watch out** Do not use a Global Administrator, Organization Management
> or eDiscovery Administrator account as the operator. Those roles can see far
> more than this lab needs, and a mistake would not stay inside the test scope.

---
## 1.3 Choose a unique marker

Every positive item carries one made-up marker word so that a single keyword
finds all of them and nothing else. Use only uppercase letters and digits.

On your own workstation, generate a marker and a near-miss value in PowerShell:

```powershell
$chars = [char[]]'ABCDEFGHJKLMNPQRSTUVWXYZ23456789'
$marker = 'CONTOSOTTT' + -join (1..6 | ForEach-Object { $chars | Get-Random })
$nearMiss = 'CONTOSOTTT' + -join (1..6 | ForEach-Object { $chars | Get-Random })
"Marker:    $marker"
"Near miss: $nearMiss"
```

Run it again if the two values happen to match. The rest of this lab writes
the marker as `<marker>` and the near-miss value as `<near-miss>`. For example,
a marker might look like `CONTOSOTTT4F7Q2K`.

> 💡 **Why** Learn lists characters that the search condition builder does not
> index, including `-`, `_`, `:`, `#` and `@`. A marker such as
> `CONTOSO-TTT-4F7Q` could be split into separate words and match unrelated
> content. A single run of letters and digits stays one searchable term, and
> the random suffix makes collisions with real content very unlikely.

> ⚠️ **Watch out** Never search for a wildcard such as `CONTOSOTTT*`. It would
> match the near-miss control, and possibly other learners' markers in a shared
> tenant.

---
## 1.4 Seed marker and control items

Create each item exactly as listed. Keep the text short and obviously
synthetic. Do not attach files to emails or share files in chat; attachments
and cloud attachments add extra items that make the reconciliation harder.

| ID | Created by | Where | Content | Should the search find it? |
| --- | --- | --- | --- | --- |
| P1 | `<test-user-1>` | Email to `<test-user-2>` | Subject `Lab P1 <marker>`; body `Synthetic test message P1 <marker>.` | Yes |
| P2 | `<test-user-2>` | Reply to P1 | Body `Synthetic reply P2 <marker>.` | Yes |
| P3 | `<test-user-1>` | Teams 1:1 chat with `<test-user-2>` | `Synthetic chat P3 <marker>` | Yes |
| P4 | `<test-user-1>` | New Word document `Lab-P4.docx` in their OneDrive | `Synthetic document P4 <marker>.` | Yes |
| C1 | `<test-user-1>` | Email to `<test-user-2>` | Subject `Lab C1 control`; body `Synthetic control C1 without the marker.` | No |
| C2 | `<test-user-1>` | Same Teams 1:1 chat | `Synthetic chat C2 without the marker` | No |
| C3 | `<test-user-1>` | New Word document `Lab-C3.docx` in their OneDrive | `Synthetic control document C3.` | No |
| C4 | `<test-user-1>` | Email to `<test-user-2>` | Subject `Lab C4 <near-miss>`; body `Synthetic near-miss C4 <near-miss>.` | No |

Seed in this order:

1. As `<test-user-1>`, in Outlook on the web, send P1, C1 and C4.
2. As `<test-user-2>`, open P1 and reply with the P2 body. Leave the subject as
   the default reply subject.
3. As `<test-user-1>`, in Teams, start a 1:1 chat with `<test-user-2>` and send
   P3, then C2 as a separate message.
4. As `<test-user-1>`, in OneDrive, create and save `Lab-P4.docx` and
   `Lab-C3.docx` in **My files**. If either name already exists, create a new
   private run folder and save both there; don't replace any existing file.
   Do not share them.
5. Record the paths, subjects, test accounts and UTC send or creation times
   in your seed table. You'll use these to identify only this run's items in Step 5.

> 💡 **Why** Each control item tests something different. C1, C2 and C3 prove
> that the search does not simply return everything in the two users' data
> sources. C4 proves that the keyword matches whole terms, not just a shared
> prefix.

> 🔍 **Prove it to yourself** *Optional location control (C5).* If you have an
> authorized test SharePoint site, upload a Word document containing
> `<marker>` there and **do not** add that site to the case. The search should
> not find it, which proves that data-source scope limits the results. Add the
> file to your cleanup inventory.

---
## 1.5 Record the seed plan and wait for indexing

Copy the seed table into your private evidence record and add the expected
location of each copy. Learn states that 1:1 chat messages are stored in the
mailbox of **every** chat participant. An email normally exists in both the
sender's **Sent Items** and the recipient's mailbox.

| ID | Expected copies in the test users' data sources |
| --- | --- |
| P1, P2 | One in each user's mailbox |
| P3 | One in each user's mailbox |
| P4 | One in `<test-user-1>`'s OneDrive |

That means statistics may count roughly **seven** matching items for four
distinct seeded items. Treat this as an expectation to check in Step 2, not a
documented exact count.

New items must be indexed before a search can find them. This lab does not
rely on a documented indexing time. Take a break of an hour or more, then use
the sample gate in Step 2. If the marker items are still missing, wait longer
before changing anything.

> ⚠️ **Watch out** Do not delete or edit seeded items until Step 5. Changing
> them mid-lab invalidates the expected-versus-observed record.

---
## ✅ What you built

- [ ] The operator uses the **eDiscovery Manager** subgroup; the inventory identifies existing access or a removal date for a new grant.
- [ ] I have a unique marker and a different near-miss value, both made only of letters and digits.
- [ ] Items P1–P4 and C1–C4 exist, and I recorded the seeding time in UTC.
- [ ] My private record lists every lab-created item for cleanup, including the optional C5.

---
## References

- [Assign permissions in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-permissions).
- [Get started with eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-get-started).
- [Search condition builder and unsupported characters](https://learn.microsoft.com/en-us/purview/edisc-condition-builder).
- [Search for Teams content and where it is stored](https://learn.microsoft.com/en-us/purview/edisc-search-teams).

➡️ **Continue:** [Step 2 — Create the case and search](Step2-Create-Case-and-Search.md)
