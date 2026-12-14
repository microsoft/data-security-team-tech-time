# Step 1 — Prepare least-privilege review access

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Give one dedicated reviewer the smallest Insider Risk Management role group that can triage the test alert and create a case, then confirm the alert exists and usernames stay pseudonymized.

---
## Table of Contents

- [1.1 Record the test boundary](#11-record-the-test-boundary)
- [1.2 Choose the smallest role group](#12-choose-the-smallest-role-group)
- [1.3 Assign temporary membership](#13-assign-temporary-membership)
- [1.4 Confirm the alert and pseudonymization](#14-confirm-the-alert-and-pseudonymization)
- [1.5 Start the evidence record](#15-start-the-evidence-record)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 1.1 Record the test boundary

Read the [landing prerequisites](README.md#prerequisites) and
[Lab Foundations](../../Lab%20Foundations/README.md). Obtain authorization for
the tenant before making changes.

In a private working note, record the facts the prerequisite policy lab gave
you. You will need them to recognize the alert, because the user is shown as a
pseudonym rather than a name:

- The policy name, written here as `<lab-policy-name>`. The recommended policy
  lab names it `TTT IRM data leaks - <your-handle>`.
- The test user, `<test-user-1>@<tenant>.onmicrosoft.com`, and confirmation
  that it is a dedicated test identity with no administrator roles and no
  Insider Risk Management role groups.
- The synthetic activity the test user performed, with approximate dates and
  times, so you can judge whether the alert matches it.
- The reviewer account for this lab, `<irm-reviewer>@<tenant>.onmicrosoft.com`,
  which must be a different account from the test user.

> ⚠️ **Watch out** This lab never creates insider risk activity. If the policy
> lab did not produce an alert, stop and return to it. Do not perform risky
> activity as a real person, do not widen the policy's scope to other users and
> do not fabricate events to get an alert.

---
## 1.2 Choose the smallest role group

Microsoft Learn lists six Insider Risk Management role groups. The ones that
matter here, summarized from the
[permissions guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions)
and the
[alert guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities),
are:

| Role group | Review and dismiss alerts | Create a case | Content explorer | Change policies and settings |
| --- | --- | --- | --- | --- |
| Insider Risk Management | Yes | Yes | Yes | Yes |
| Insider Risk Management Admins | No | No | No | Yes |
| Insider Risk Management Analysts | Yes | No | No | No |
| Insider Risk Management Investigators | Yes | Yes | Yes | No |
| Insider Risk Management Auditors or Approvers | No | No | No | No |

The lab path needs to triage an alert, confirm it into a case and open the case
Content explorer, so **Insider Risk Management Investigators** is the smallest
single group that covers it. The full **Insider Risk Management** group would
also work, but it adds policy and settings rights the reviewer does not need.

> 💡 **Why** Separating duties is the point of least privilege. The person who
> configured the policy (an Admins role) cannot read the alerts, and the person
> reviewing alerts (Analysts or Investigators) cannot change the policy or the
> privacy setting. Keep those as different people or accounts.

Optional: if you have a second reviewer account, `<irm-analyst>`, you can place
it in **Insider Risk Management Analysts** to observe the boundary between
triage and case creation. Learn states that creating a case requires the
Insider Risk Management or Investigators role group; record what the Analysts
account actually sees rather than assuming a specific message.

---
## 1.3 Assign temporary membership

Ask a role-group administrator to add the reviewer, following the
[permissions guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions):

1. In the Microsoft Purview portal, open **Settings** > **Roles and groups** >
   **Role groups**.
2. Select **Insider Risk Management Investigators**, choose **Edit** and add
   only `<irm-reviewer>`. Add `<irm-analyst>` to **Insider Risk Management
   Analysts** only if you chose the optional comparison.
3. Save, and record the date, time and who made each change.

Learn states that role-group changes can take up to 30 minutes to apply. Wait
before you conclude that access is missing.

> ⚠️ **Watch out** Investigators membership is tenant-wide in this lab: the
> reviewer can see every Insider Risk Management alert and case, plus content
> copied into cases. That is acceptable only in an isolated test tenant with no
> real alerts or cases. Do not give the reviewer Role Management rights, and do
> not add the test user to any Insider Risk Management role group.

Learn's permissions page does not describe a built-in expiry for this
membership, so Step 4 removes it manually. Keep a note of exactly what you
added.

---
## 1.4 Confirm the alert and pseudonymization

Sign in to the Microsoft Purview portal as `<irm-reviewer>` and open
**Solutions** > **Insider Risk Management** > **Alerts**. If your tenant shows
**Alerts (preview)**, the unified alert experience, use it: Learn states that
the classic and unified experiences run side by side for a period and that
only the unified experience is supported after August 31.

**Readiness gate:**

- At least one alert from `<lab-policy-name>` shows **Needs review**.
- Wherever the alert identifies the user, it shows a pseudonym in the form
  Learn documents, for example `AnonIS8-988`, rather than the test user's name.
- No alerts appear from other policies or about other users. If they do, stop
  and do not open them.

If no alert appears after role propagation, stop. Return to the policy lab
rather than changing its scope or timing.

The privacy setting **Show anonymized versions of usernames** is on by default,
and changing it needs a settings-capable role group, which the reviewer does
not hold. Seeing a pseudonym is therefore your evidence that it is still on.
Learn's
[username privacy guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy)
also lists what anonymization does **not** cover:

- Names that appear inside activity or file metadata, and inside content in
  Content explorer.
- Exports to eDiscovery or through the API.
- The Triage Agent dashboard.

> 🔍 **Prove it to yourself** Record the pseudonym, the alert ID and the
> policy name in your private note. You will match the pseudonym against the
> case in Step 3.

---
## 1.5 Start the evidence record

Copy this template into your private evidence location and fill in the first
rows now. Use placeholders in anything intended for the repository.

```text
Lab: Alert triage and case investigation
Tenant:           <tenant>.onmicrosoft.com (isolated, authorized)
Policy:           <lab-policy-name>
Test user:        <test-user-1> (no admin roles, no IRM role groups)
Reviewer:         <irm-reviewer> in IRM Investigators, added <date/time> by <who>
Optional analyst: <irm-analyst> in IRM Analysts, added <date/time> by <who>
Alert ID:         <alert-id>   Pseudonym: <AnonXXX-000>
Anonymization:    pseudonym observed (yes/no)
Other alerts:     none visible (yes/no)
```

---
## ✅ What you built

- [ ] I recorded the policy name, the test user and the synthetic activity from the prerequisite lab.
- [ ] My reviewer holds only Insider Risk Management Investigators, and the test user holds no admin or IRM roles.
- [ ] I saw a Needs review alert from `<lab-policy-name>` and no alerts from other policies or users.
- [ ] The alert shows a pseudonym, so anonymized usernames are still on.
- [ ] I started a private evidence record with each role change and who made it.

---
## References

- [Assign permissions in Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).
- [Investigate Insider Risk Management alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Manage username privacy](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy).
- [Get started with Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-configure).

➡️ **Continue:** [Step 2 — Triage the test alert](Step2-Triage-The-Alert.md)
