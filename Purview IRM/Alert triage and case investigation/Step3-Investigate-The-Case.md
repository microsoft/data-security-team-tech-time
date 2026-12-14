# Step 3 — Confirm the alert and investigate the case

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Confirm the test alert into one lab case, review each case tab with a clear question in mind, add a case note and understand the optional actions without sending anything to a person.

---
## Table of Contents

- [3.1 Confirm the alert and create the case](#31-confirm-the-alert-and-create-the-case)
- [3.2 Walk through the case tabs](#32-walk-through-the-case-tabs)
- [3.3 Add a case note](#33-add-a-case-note)
- [3.4 Understand the optional case actions](#34-understand-the-optional-case-actions)
- [3.5 Optional extension: the Triage Agent](#35-optional-extension-the-triage-agent)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Confirm the alert and create the case

Complete [Step 2](Step2-Triage-The-Alert.md) first, with a triage note whose
decision is **confirm and create a case**. Sign in as `<irm-reviewer>`.

Following the
[alert guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities):

1. In **Insider Risk Management** > **Alerts**, select the alert from
   `<lab-policy-name>`.
2. In the alert details pane, select **Actions** > **Confirm alerts & create
   case**.
3. In the **Confirm alert and create insider risk case** dialog box, enter the
   case name `TTT IRM triage - <your-handle>`. If that name exists, add a
   suffix.
4. Leave contributors empty.
5. In the comments field, paste a short synthetic summary of your triage note.
   Learn states that these comments are added to the case as a case note.
6. Leave **Create case with content download on (preview)** unselected, and
   confirm.

> 💡 **Why** Content download copies the files into the case. Leaving it off
> keeps the case smaller and lets you decide in Content explorer whether you
> need copies at all. You can still select **Add content** later.

**Expected:** the alert status changes to **Confirmed**, and the case appears
under **Cases** with status **Active**. Record the case ID.

> 🔍 **Prove it to yourself** Open **Cases**, find
> `TTT IRM triage - <your-handle>` and check that the user is shown with the
> same pseudonym you recorded in Step 1.

---
## 3.2 Walk through the case tabs

Open the case and review each tab against the question in the table. Learn's
[case guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-cases)
describes these tabs; record any that differ in your tenant.

| Tab | Question to answer | Lab note |
| --- | --- | --- |
| Case overview | What is the case ID, status, creation time and user risk score? | Learn states that the user's risk score is recalculated every 24 hours, so it may not change during the lab. |
| Alerts | Is the confirmed lab alert the only alert in the case? | A second alert would need its own triage. |
| User activity | Does the chronology match the synthetic activity? | Same view you used in Step 2, now in case context. |
| Activity explorer (preview) | Do the case activities match the alert activities you reviewed? | Filter to the case's alerts. |
| Forensic evidence | Not used. | Forensic evidence is a separately configured, paid capability and is outside this lab. |
| Content explorer | Does the content match the synthetic sample? | Select **Add content** because download was left off. Learn states that it usually populates in about an hour for a new case. |
| Case notes | Is your triage comment present? | You add another note in 3.3. |
| Contributors | Who else can see this case? | Learn states that all Investigators and Insider Risk Management members appear by default. |

For Content explorer, the
[Content explorer guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-content-explorer)
lists limits worth recording: it covers Microsoft 365 service files such as
SharePoint, Exchange and OneDrive; documents from device indicators aren't
included; content protected with rights management keeps its permissions, so
the reviewer needs those rights to open it; and the explorer stops updating
after a case has been active for 30 days. If it has not populated before your
15 minutes end, record that and continue. Do not leave the case open for days
just to wait for it.

> ⚠️ **Watch out** Learn states that names in content shown in Content
> explorer, and in activity or file metadata, are not anonymized. That is
> another reason the test user's files must contain only synthetic data.

Do not add contributors. Learn states that adding contributors requires the
Role Management role, which the reviewer does not hold, and that analysts can't
be added as contributors.

---
## 3.3 Add a case note

Select the **Case notes** tab, then **Add case note**. Enter a short synthetic
note, for example:

```text
Lab case review. Alert matches the planned synthetic activity for the dedicated
test user. Content checked in Content explorer: <populated / not yet populated>.
Planned resolution: Benign. No notice sent; no escalation.
```

Select **Save**.

> ⚠️ **Watch out** Learn states that case notes are permanent: you can't edit
> or delete them after saving. Read the note before you save it.

---
## 3.4 Understand the optional case actions

Learn describes the following case actions. **None of them is part of the timed
path.** Read when each is appropriate, then move on.

| Action | What it does | When it fits | In this lab |
| --- | --- | --- | --- |
| Send email notice | Sends a notice from a notice template to the case user's email address and adds it to the case notes. It does not close the case. | A reminder of policy or training, often for inadvertent activity. | Optional only if a template exists and the recipient is the synthetic test mailbox. Otherwise explain only. |
| Escalate for investigation | Opens a new eDiscovery (Premium) case for legal review. | Activity needs preservation, legal hold or formal investigation. | Explain only. It creates a separate case that needs its own cleanup. |
| Automate | Runs a Power Automate flow for the case. | Repeatable follow-up such as a ticket or notification. | Explain only. |
| Teams | Creates a Microsoft Teams team for the case. | Collaborating with HR, legal or other investigators. | Explain only. It creates a team with members. |
| Share | Shares the case with ServiceNow or an email recipient. | Handing off to another process. | Explain only. |

If you choose to try **Send email notice**, Learn's
[notice guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-notices)
requires a notice template first. In **Insider Risk Management** >
**Notification templates**, select **Create notification template** and fill
in the template name, sender, subject and a synthetic message body. Learn lists
Insider Risk Management, Analysts and Investigators as role groups that can
configure templates. Then send it from the case and record it as a case note
that Learn says is added automatically. Delete the template in Step 4.

> ⚠️ **Watch out** A notice goes to the user assigned to the case. Send one only
> if that user is `<test-user-1>` and its mailbox is a synthetic test mailbox
> that you control. Never send a notice to a real person from a lab.

Microsoft Defender integration is also explain-only. Learn's
[Defender guidance](https://learn.microsoft.com/en-us/defender-xdr/irm-investigate-alerts-defender)
states that, when an admin turns on the data sharing setting **Share user risk
details with other security solutions**, Insider Risk Management alerts appear
in the Defender portal's incidents and alerts, with status mapped between the
two portals. Some of that page describes prerelease functionality. Do not
change data sharing settings for this lab.

---
## 3.5 Optional extension: the Triage Agent

Learn describes a
[Triage Agent in Insider Risk Management](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started)
that categorizes alerts, for example as **Needs attention** or **Less urgent**,
to help reviewers prioritize. **It is never required for this lab.** Consider it
only with the tenant owner's approval:

- **Cost:** Learn states that it requires the standard per-seat licensing and
  the pay-as-you-go billing model, and consumes provisioned Security Compute
  Units (SCUs) depending on the number and type of alerts processed. Security
  Copilot's
  [Microsoft 365 E5 inclusion](https://learn.microsoft.com/en-us/copilot/security/security-copilot-inclusion)
  describes an SCU allowance for eligible E5 customers; confirm it applies to
  your tenant before assuming no extra cost.
- **Status, as of 2026-12-08:** the
  [Purview agents overview](https://learn.microsoft.com/en-us/purview/copilot-in-purview-agents-overview)
  lists the Insider Risk Management triage agent, but the get-started page
  (last updated 2026-06-26) still contains preview wording. Check the current
  pages before relying on either.
- **Operation:** Learn states that the agent runs in the security context of
  the last user who saved its configuration, that this authentication lasts 90
  days, and that initial triage can take up to 2 hours.
- **Privacy:** Learn's
  [username privacy guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy)
  states that names are not anonymized in the Triage Agent dashboard.

If you do enable it, scope it to `<lab-policy-name>` only and record the
deactivation in Step 4. Treat its categorization as a second opinion to compare
with your own triage note, not a substitute for it.

---
## ✅ What you built

- [ ] I confirmed the test alert into one case named `TTT IRM triage - <your-handle>`, with content download off and no contributors.
- [ ] The case shows the same pseudonym as the alert, and its status is Active.
- [ ] I reviewed each case tab against a specific question and recorded what differed.
- [ ] I added one synthetic case note and understood that it is permanent.
- [ ] I can explain each optional case action, and I sent nothing to a real person.

---
## References

- [Manage Insider Risk Management cases](https://learn.microsoft.com/en-us/purview/insider-risk-management-cases).
- [Investigate Insider Risk Management alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Review data with the Insider Risk Management Content explorer](https://learn.microsoft.com/en-us/purview/insider-risk-management-content-explorer).
- [Create notice templates](https://learn.microsoft.com/en-us/purview/insider-risk-management-notices).
- [Learn about eDiscovery](https://learn.microsoft.com/en-us/purview/edisc).
- [Investigate insider risk alerts in the Microsoft Defender portal](https://learn.microsoft.com/en-us/defender-xdr/irm-investigate-alerts-defender).
- [Get started with the Triage Agent in Insider Risk Management](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started).
- [Security Copilot agents in Microsoft Purview](https://learn.microsoft.com/en-us/purview/copilot-in-purview-agents-overview).

➡️ **Continue:** [Step 4 — Resolve the case and clean up](Step4-Resolve-And-Clean-Up.md)
