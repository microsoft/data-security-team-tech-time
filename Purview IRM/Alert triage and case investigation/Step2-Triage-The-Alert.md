# Step 2 — Triage the test alert

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Read one test alert end to end, review the activity behind it, write a structured triage note and decide whether to dismiss it or confirm it into a case.

---
## Table of Contents

- [2.1 Open the alert queue](#21-open-the-alert-queue)
- [2.2 Read the alert summary](#22-read-the-alert-summary)
- [2.3 Review the activity behind the alert](#23-review-the-activity-behind-the-alert)
- [2.4 Write a structured triage note](#24-write-a-structured-triage-note)
- [2.5 Decide: dismiss or confirm](#25-decide-dismiss-or-confirm)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Open the alert queue

Complete [Step 1](Step1-Prepare-Review-Access.md) first. Sign in as
`<irm-reviewer>` and open **Insider Risk Management** > **Alerts**, or
**Alerts (preview)** if your tenant shows the unified experience.

The [alert guidance](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities)
recommends a simple triage order, which you apply here to a queue of one:

1. Filter on **Status** = **Needs review**.
2. Start with the highest **Severity**: **High**, **Medium** or **Low**.
3. Select the alert to open its details.

Filter or sort by policy so that only `<lab-policy-name>` is in view. Note the
severity you see now; Learn states that an untriaged alert's severity can
increase or decrease over time.

> 💡 **Why** In a real queue, a consistent order (status, then severity) stops
> reviewers from cherry-picking interesting alerts and leaving high-severity
> ones untouched. Practicing it on one alert builds the habit.

---
## 2.2 Read the alert summary

In the alert details, read the summary before any graph or chart. Learn
describes these items:

| Item | What to look for |
| --- | --- |
| Policy | Confirm it is `<lab-policy-name>`. If not, close the alert. |
| Activity that generated this alert | The top potentially risky activity and the policy match that led to the alert. |
| Triggering event | The most recent event that made the policy start assigning risk scores to this user. |
| User details | General information about the user. With anonymization on, username, email address, alias and organization are anonymized. |
| User alert history | Alerts for this user in the last 30 days. For a dedicated test user, expect only alerts from this lab series. |
| Status and severity | Expect **Needs review** and whichever severity the service calculated. |

Then open the **All risk factors** tab. It summarizes risk factors such as top
exfiltration activities, unusual activity for this user, sequences of
activities and priority content. Learn notes that an alert's activity might not
fall into any of these categories, so an empty-looking summary is not by itself
a reason to dismiss.

> ⚠️ **Watch out** **Summarize with Copilot** is a Security Copilot capability
> embedded in Microsoft Purview, available when the tenant has signed up for
> [Security Copilot](https://learn.microsoft.com/en-us/purview/copilot-in-purview-overview).
> It is optional and not part of the timed path. If you use it, treat the
> summary as a draft and check each claim against the alert's own evidence.

---
## 2.3 Review the activity behind the alert

Open the **Activity explorer** tab. Set the filters so you review only what
this alert contains:

- **Activity scope**: **Only scored activity in this alert**.
- **Review status**: **Not yet reviewed**, if available.

For each event, compare what you see with the activity the prerequisite lab
told the test user to perform: activity type, time, file or destination and
count.

If **Content preview (preview)** is available, you can open the relevant file
from SharePoint, OneDrive or Exchange to confirm that the content is the
synthetic sample you expect. Learn lists content preview for those locations
only, so endpoint activity will not offer it.

Then open the **User activity** tab. Learn describes it as a timeline of the
user's alerts, the current risk score and the sequence of risk events. For a
dedicated test user, it should contain only the lab activity.

> ⚠️ **Watch out** Skip the **Data risk graph** tab. Learn states that it is
> being retired on November 24, 2026, and that it can't be used while anonymized
> usernames are on. Do not turn anonymization off to see it.

> 🔍 **Prove it to yourself** Record how many events the alert contains, the
> activity types and the time range. A mismatch with what the test user did is
> a finding, not something to explain away.

---
## 2.4 Write a structured triage note

A good triage note is short, factual and reproducible by another reviewer. Use
this structure in your private record:

```text
Alert:       <alert-id>   Policy: <lab-policy-name>   Severity: <H/M/L>
User:        <AnonXXX-000> (pseudonym; dedicated test user)
1. What happened:   <activity type, count, time range, location>
2. Indicator:       <risk factor or indicator that scored the activity>
3. Expected?        <expected / unexpected>, compared with the lab's planned
                    synthetic activity
4. Decision:        <dismiss / confirm and create case>
5. Justification:   <one or two sentences tied to items 1-3>
Reviewer:           <irm-reviewer>   Date/time: <date/time>
```

If your tenant shows a **Notes** tab on the alert, Learn describes manual alert
notes as a preview feature. You can add a one-line synthetic summary there,
such as `Lab test alert; activity matches planned synthetic activity;
confirming to case for training.`

> ⚠️ **Watch out** Learn states that alert and case notes can't be edited or
> deleted, with a limit of 50 manual notes per alert or case. Never put real
> names, personal opinions or speculation in a note. Write as if the user will
> read it.

---
## 2.5 Decide: dismiss or confirm

Learn describes three triage outcomes from the alert details: confirm and
create a new case, confirm and add to an existing case, or dismiss.

**Dismiss** when the evidence explains itself and needs no investigation. Learn
lists these dismissal reasons:

| Reason | When it fits |
| --- | --- |
| Activity is expected for this user | The activity is part of the user's job or an approved process. |
| Activity is impactful enough for me to investigate further | Learn lists this as a dismissal reason. Record why you dismissed rather than confirmed. |
| Alerts for this user contain too much activity | The alert is noisy and the policy may need tuning, which is a policy-owner action. |

Dismissed alerts keep the reason and notes in the user's alert history. Learn
also offers **Dismiss alerts** for up to 400 Needs review alerts at once
(preview); do not bulk-dismiss in this lab.

**Confirm** when the activity needs investigation, evidence or a recorded
outcome. For the lab path, choose **confirm and create a case**, even though
the activity is expected test activity. The point is to practice the case
workflow on a safe alert. Record that reason in your triage note's
justification.

> 💡 **Why** In production, a correct dismissal of expected activity is a good
> outcome, not a failure. Confirming everything inflates the case load and
> exposes more user data to more reviewers than necessary.

If you chose the optional Analysts comparison in Step 1, sign in as
`<irm-analyst>`, open the same alert and record which triage actions are
offered. Learn states that creating a case requires the Insider Risk Management
or Investigators role group. Do not dismiss the alert as `<irm-analyst>`.

---
## ✅ What you built

- [ ] I triaged only the alert from `<lab-policy-name>`, in status-then-severity order.
- [ ] I read the summary, risk factors, Activity explorer and User activity tabs and skipped the data risk graph.
- [ ] My triage note records what happened, the indicator, expected versus unexpected, the decision and its justification.
- [ ] I can explain when dismissing with a reason is the right outcome.
- [ ] Any alert note I added contains only synthetic, professional text.

---
## References

- [Investigate Insider Risk Management alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Manage username privacy](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-privacy).
- [Assign permissions in Insider Risk Management](https://learn.microsoft.com/en-us/purview/insider-risk-management-permissions).

➡️ **Continue:** [Step 3 — Confirm the alert and investigate the case](Step3-Investigate-The-Case.md)
