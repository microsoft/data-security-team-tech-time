# Step 1 — Prepare roles and review settings

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Arrange expiring least-privilege access, record a baseline of the tenant-wide settings you will touch, keep pseudonymization on and enable only the indicators the test needs.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Arrange least-privilege roles](#12-arrange-least-privilege-roles)
- [1.3 Confirm auditing is on](#13-confirm-auditing-is-on)
- [1.4 Record the settings baseline](#14-record-the-settings-baseline)
- [1.5 Keep privacy pseudonymization on](#15-keep-privacy-pseudonymization-on)
- [1.6 Enable only the indicators you need](#16-enable-only-the-indicators-you-need)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain written
authorization from the tenant's IRM owner before changing anything. Tell them
which settings you plan to review and which indicator you plan to enable.

In a private working note, record the test user, the external test mailbox,
licence entitlement, the role assignments you request and the time you start.
Use aliases such as `<test-user-1>` and `<external-test-recipient>` in any
summary intended for the repository.

Use the following object names. If a policy with this name already exists,
choose a new suffix and use it consistently; don't edit someone else's policy.

| Object | Lab name | Cleanup ownership |
| --- | --- | --- |
| IRM policy | `TTT IRM data leaks - <your-handle>` | Keep for the triage lab, or delete in Step 4 |
| Synthetic attachment | `contoso-irm-lab-test.txt` | Delete the local copy and test messages in Step 4 if you own them |
| Policy indicators and other IRM settings | Recorded in [1.4](#14-record-the-settings-baseline) | Restore only what this lab changed |
| Role assignments | Recorded in [1.2](#12-arrange-least-privilege-roles) | Remove, or let the approved expiry remove them |
| Test user, mailboxes and licences | Record the actual existing/new status privately | Preserve anything that existed before this lab |

> ⚠️ **Watch out** IRM settings are tenant-wide. Privacy, policy indicators,
> policy timeframes, intelligent detections and analytics apply to every IRM
> policy, not only to the one you create here. A narrowly scoped policy does
> not make a settings change narrow.

---
## 1.2 Arrange least-privilege roles

Ask an authorized role administrator to add the assignments below in the
[Microsoft Purview portal](https://purview.microsoft.com) under **Settings** >
**Roles and scopes** > **Role groups**. Don't grant yourself Global
Administrator or the broad **Insider Risk Management** role group to work
around a missing permission.

| Task | Role group to arrange | Why this one |
| --- | --- | --- |
| Review settings, change indicators and create the policy | **Insider Risk Management Admins** | Configures policies and settings, but can't access alerts or cases. |
| Check users in scope and look for alerts | **Insider Risk Management Analysts** | Can access alerts and cases without the content and forensic access that **Insider Risk Management Investigators** adds. |
| Confirm auditing | The tenant's existing audit owner | Don't add a role only for a one-line check. |
| Send the test message | None | `<test-user-1>` performs ordinary mail actions and should hold no IRM role. |

Use two administrative accounts, one for each IRM role group, if your
organization separates duties. If one person must do both tasks, add that
account to both role groups temporarily rather than to the broad role group.

When adding each member, use **Edit expiration** to set an end date that
covers your observation window. Choose a longer window, approved by the
owner, if you plan to continue to the triage lab. Expiry removes access
automatically and doesn't notify the member. Privileged Identity Management
for Groups is another supported option if your tenant already uses it.

Role changes can take up to 30 minutes to apply. Sign out and back in before
deciding that an assignment failed.

> ⚠️ **Watch out** Keep at least one existing user in the **Insider Risk
> Management** or **Insider Risk Management Admins** role group. Don't remove
> or replace other people's assignments while preparing this lab.

---
## 1.3 Confirm auditing is on

IRM relies on audit data for the activities it detects. Auditing is on by
default for Microsoft 365 organizations, but confirm it rather than assume it.
Ask the audit owner to run this check in an Exchange Online PowerShell session:

```powershell
Get-AdminAuditLogConfig | Format-List UnifiedAuditLogIngestionEnabled
```

The expected value is `True`. If it is `False`, stop and ask the owner to
follow the linked audit guidance. Turning on auditing is a tenant-wide
decision and is not a step in this lab.

---
## 1.4 Record the settings baseline

In the [Microsoft Purview portal](https://purview.microsoft.com), open
**Settings** > **Insider Risk Management**, or select **Settings** at the top
of an IRM page. As the IRM Admins account, record the current value of each
row below **before** changing anything.

Copy this table into your approved private record. Replace **Not recorded**
with the values you actually observe.

| Setting | Before | Lab value | After cleanup |
| --- | --- | --- | --- |
| **Privacy** | Not recorded | Unchanged: keep anonymized usernames | Not recorded |
| **Policy indicators** > Office indicators | Not recorded; list every selected indicator | Add only the email indicator in [1.6](#16-enable-only-the-indicators-you-need) if it is not already on | Not recorded |
| **Policy indicators** > other indicator groups, sequence detection, cumulative exfiltration detection and risk score boosters | Not recorded | Unchanged | Not recorded |
| **Policy timeframes** | Not recorded; activation window and past activity detection | Unchanged | Not recorded |
| **Intelligent detections** | Not recorded; alert volume and other values | Unchanged | Not recorded |
| **Analytics** | Not recorded | Unchanged; analytics is optional for this lab | Not recorded |
| **Admin notifications** | Not recorded; first-alert option and recipients | Unchanged, or the owner-approved value | Not recorded |

The optional first-alert notification sends an email when a new policy
generates its first alert, and it is checked every 24 hours. Recipients must
be individuals who belong to an IRM role group. Turn it on only if the owner
approves, and record the before and after values.

> 💡 **Why** Insider Risk Management has no per-policy copy of these settings.
> A precise baseline is the only reliable way to restore the tenant later
> without guessing, and it shows reviewers exactly what the lab changed.

---
## 1.5 Keep privacy pseudonymization on

Open **Privacy** and confirm that **Show anonymized versions of usernames** is
selected. If the tenant shows usernames instead, record that value and don't
change it without the owner's approval.

> 💡 **Why** Pseudonymized usernames help reviewers judge activity on its own
> merits and reduce bias. The setting applies to all policies and to current
> and past matches, so switching it off for one test exposes every user in
> every IRM policy.

Know what pseudonymization does and doesn't hide before you test:

- Alerts and cases show a pseudonym instead of the user's name, and some
  user-profile details aren't available while it is on.
- Usernames still appear when you add users to a policy, and names inside
  activity or file metadata aren't anonymized.
- Some exports and other experiences can show usernames. Treat every export
  and screenshot as personal data.

Because only `<test-user-1>` is included in your policy, you can correlate
results by **policy name** in Step 3 without revealing usernames.

---
## 1.6 Enable only the indicators you need

Open **Policy indicators** and review **Built-in indicators**. Learn states
that global indicators are off by default and that a policy can only use the
indicators turned on here.

1. Under **Office indicators**, find **Sending email with attachments to
   recipients outside the organization**. If it is already selected, change
   nothing. Otherwise, select it and save.
2. Record the exact portal label and whether you changed it. Labels can be
   worded differently in your tenant; choose the indicator that matches this
   activity and note the difference.
3. Leave every other indicator group, booster and detection option at its
   recorded value.

| Indicator family | Decision for this lab |
| --- | --- |
| Office email indicator above | Required for the recommended trigger and test signal |
| **Sharing SharePoint files with people outside the organization** | Optional. Use it only if external sharing is already allowed for a test site; don't change sharing settings for this lab |
| Device indicators | Optional and not used. They need onboarded Windows or macOS devices |
| Cloud storage, cloud service, network, Fabric and some generative AI indicators | Not used. Learn lists these as requiring pay-as-you-go billing |
| Cumulative exfiltration detection | Leave at its recorded value; it uses organization data from Microsoft Entra ID |
| **Analytics** | Optional and not required. Its first results can take up to 48 hours |

> 💡 **Why** Learn separates three ideas: a **triggering event** brings a user
> into a policy's scope; a **global indicator** turns on signal collection for
> the tenant; and a **policy indicator** scores activity only after a user is in
> scope. Turning on one well-understood indicator keeps the test explainable.

> ⚠️ **Watch out** Demo walkthroughs often select every indicator. In a shared
> tenant, that collects far more signal for every IRM policy than this test
> needs. Don't use **Select all** here.

---
## ✅ What you built

- [ ] The IRM owner authorized the lab and the settings I planned to change.
- [ ] Expiring IRM Admins and IRM Analysts assignments exist; the test user holds no IRM role.
- [ ] The audit owner confirmed that audit ingestion is on.
- [ ] My private record contains the **Before** value of every setting row.
- [ ] Pseudonymization is still on, and I changed only the email indicator if it was off.

---
## References

- [Insider Risk Management permissions and role groups](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Purview role groups and expiring assignments](https://learn.microsoft.com/en-us/purview/purview-permissions).
- [Search the audit log, including the audit status check](https://learn.microsoft.com/en-us/purview/audit-search).
- [Insider Risk Management settings overview](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings).
- [Privacy settings and pseudonymization](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy).
- [Policy indicators](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-indicators).
- [Policy timeframes](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-timeframes).
- [Intelligent detections](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-intelligent-detections).
- [Analytics](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-analytics).
- [Admin notifications](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-admin-notifications).

➡️ **Continue:** [Step 2 — Create a Data leaks policy for the test user](Step2-Create-Data-Leaks-Policy.md)
