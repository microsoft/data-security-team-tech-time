# Step 3 — Verify the policy and generate a test signal

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Confirm the policy's health and scope, send one benign synthetic signal and record whether the user entered scope and whether an alert appeared.

---
## Table of Contents

- [3.1 Check policy health and configuration](#31-check-policy-health-and-configuration)
- [3.2 Generate one benign test signal](#32-generate-one-benign-test-signal)
- [3.3 Wait with readiness gates](#33-wait-with-readiness-gates)
- [3.4 Record what actually happened](#34-record-what-actually-happened)
- [3.5 Diagnose a missing trigger or alert](#35-diagnose-a-missing-trigger-or-alert)
- [3.6 Optional pointers to newer alert experiences](#36-optional-pointers-to-newer-alert-experiences)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Check policy health and configuration

Use the policy you created in [Step 2](Step2-Create-Data-Leaks-Policy.md).
Viewing policy health needs the IRM Admins account (or the broader IRM role).

1. Open **Insider Risk Management** > **Policies**. Find
   `TTT IRM data leaks - <your-handle>` and record its **Status**: *Healthy*,
   *Recommendations* or *Warnings*.
2. Select the policy and read the **Notifications** section. Record each
   message word for word.
3. In the policy details, confirm the template, the single included user, the
   trigger and the selected indicators.
4. Record the **Users in scope** count. Before any triggering event, expect it
   to be `0`.

| Notification you might see | What it means for this lab |
| --- | --- |
| *Policy hasn't generated any alerts* | Plausible before the test signal; not a configuration error on its own |
| *No triggering event has been selected* | Fix the trigger in Step 2 before testing |
| *DLP policy doesn't meet requirements* | Route B only: the DLP owner must review the selected DLP policy |
| *No users or groups are included* | Fix the included user before testing |
| *Policy isn't assigning risk scores to activity* | Check that the indicators are on in Settings and selected in the policy |

> 💡 **Why** Learn states that users enter a Data leaks policy's scope only
> after a triggering event, and that a user without one isn't evaluated unless
> added manually. A count of `0` now is expected, not a fault.

> ⚠️ **Watch out** A *Healthy* status means the configuration has no known
> problem. It is **not** proof that the policy triggered, scored activity or
> generated an alert. Keep those as separate observations.

---
## 3.2 Generate one benign test signal

**Route A — exfiltration activity.** Sign in as `<test-user-1>` in a private
browser window, not as an administrator.

1. Create a small text file named `contoso-irm-lab-test.txt` with this
   synthetic content only:

   ```text
   Contoso lab test file for Insider Risk Management.
   Synthetic content only. No customer, employee or personal data.
   ```

2. In Outlook on the web, send one message with that file attached to
   `<external-test-recipient>`. Use the subject `TTT IRM lab test`.
3. Record the send time in UTC.
4. Confirm that the external mailbox received the message and attachment.

If an existing mail rule or DLP policy blocks or modifies the message, record
that outcome. Don't bypass outbound controls or change them for this lab.

**Route B — DLP policy match.** Ask the DLP owner which synthetic action is
already verified to match the selected DLP rule for `<test-user-1>`. Perform
only that action and record its time. The DLP owner should confirm that a DLP
alert with **High** severity was generated.

> ⚠️ **Watch out** Send only to a recipient you own and are authorized to use.
> Never attach real files, customer data or a sample copied from a demo kit.
> The purpose is a recognizable, harmless exfiltration-shaped event.

---
## 3.3 Wait with readiness gates

Learn states that alerts from activity indicators start after about 24
hours. Agree an observation window with the IRM owner, for example two
business days, and check the gates below at intervals. Record the time of each
check; don't decide success from elapsed time alone.

| Gate | Who checks | Pass when |
| --- | --- | --- |
| 1. Signal sent | Test user and mailbox owner | The external mailbox shows the message and attachment |
| 2. User in scope | IRM Admins on **Policies**, or IRM Analysts on **Users** if that role shows the dashboard | **Users in scope** shows `1`, or the pseudonymized user appears on the **Users** dashboard with a triggering event |
| 3. Alert or no alert | IRM Analysts (**Alerts**) | An alert for this policy appears, **or** the observation window ends without one |

The **Users** dashboard lists users who have a triggering event even when they
have no alert. With pseudonymization on, the test user can appear under a
pseudonym. Because only one user is included in the lab policy, correlate by
policy name and timing rather than by searching for a name.

If you turned on the first-alert admin notification in Step 1, its email is
an extra signal for Gate 3. Learn states that the check runs every 24 hours,
so a missing email doesn't prove a missing alert.

**Optional manual scoring.** If Gate 2 never passes, the policy's **Start
scoring activity for users** option can add `<test-user-1>` for 5–30 days
without a trigger. Learn describes it as useful for testing and notes it can
take several hours. It bypasses the trigger, so record it as a separate
experiment: it can't prove that your trigger works.

---
## 3.4 Record what actually happened

Copy this table into your approved private evidence record. Replace **Not run**
only after testing; keep failures and delays.

| Check | Expected | Observed |
| --- | --- | --- |
| Policy status after creation | *Healthy* or *Recommendations*; no warning that blocks triggering | Not run |
| Policy notifications | Recorded word for word | Not run |
| Included users | Only `<test-user-1>` | Not run |
| Trigger and indicators | The route and indicators chosen in Step 2 | Not run |
| Users in scope before the signal | `0` | Not run |
| Test signal | One synthetic attachment delivered to the authorized recipient, or one verified DLP match with a High severity DLP alert | Not run |
| Users in scope after the signal | `1`, with a triggering event visible to the reviewer | Not run |
| **Alert appeared** | Unknown in advance: record **Yes** or **No**, the time first seen and the severity | Not run |
| User shown in the alert | Pseudonymized | Not run |
| First-alert notification, if enabled | Received only if an alert was generated | Not run |
| Optional manual scoring | Recorded separately; not trigger evidence | Not run |

Also record the trigger route, indicator labels, thresholds (default), the
time of every check, role configuration and any deviation from these steps.
Keep actual identifiers and raw records private. A repository summary should
use synthetic aliases and state exactly which assertions succeeded or failed.

> 🔍 **Prove it to yourself** The strongest evidence links three facts: the
> recorded send time, the user entering scope after it, and an alert for this
> policy. If you observed only the first two, record **Alert appeared: No**.
> That is a valid result, not a reason to invent one.

---
## 3.5 Diagnose a missing trigger or alert

| Symptom | Check before retrying |
| --- | --- |
| Status shows *Warnings* | Read the notification and fix only the named page of the lab policy |
| **Users in scope** stays `0` (Route A) | The email indicator is on in Settings and selected as a trigger; the message went outside the organization with an attachment; auditing is on; enough time has passed |
| **Users in scope** stays `0` (Route B) | The DLP rule reports **High** severity, the test user is in both policies, the workload is Exchange, SharePoint or OneDrive, and a DLP alert was actually generated |
| User is in scope but no alert appears | One benign message may not exceed the default indicator thresholds. Record **No** rather than lowering thresholds or sending real data. Repeat a few benign messages only if the owner approves, and record each one |
| The reviewer can't see alerts | IRM Admins can't access alerts. Use the IRM Analysts account and allow up to 30 minutes after a role change |
| The message wasn't delivered | An outbound rule or policy may have acted. Record it; don't bypass it |

Keep the lab marked `draft` if the intended sequence can't be demonstrated.
Don't record an unrelated historical alert as evidence for your current test.

---
## 3.6 Optional pointers to newer alert experiences

These features are **not required** for this lab and are covered by the triage
lab. They were checked on Microsoft Learn on 2026-12-08:

- Learn describes an **Alerts (preview)** experience that combines the Triage
  Agent and classic alert dashboards. Labels and layout can differ from the
  standard **Alerts** dashboard.
- The **Insider Risk Management Triage Agent** needs Security Copilot
  onboarding with provisioned capacity and the related billing. Don't turn it
  on to obtain a result here. Learn also notes that its dashboard doesn't
  anonymize prioritized alerts.

---
## ✅ What you built

- [ ] I recorded the policy status, notifications, scope, trigger and indicators.
- [ ] I recorded **Users in scope** before and after the signal.
- [ ] I sent one benign synthetic signal and recorded its time.
- [ ] I recorded **Alert appeared: Yes** or **No**, without treating a healthy status as an alert.
- [ ] Any manual scoring is recorded separately from trigger evidence.

---
## References

- [Policy health, notifications and manual scoring](https://learn.microsoft.com/en-us/purview/insider-risk-management-policies).
- [Data leaks triggering events and users in scope](https://learn.microsoft.com/en-us/purview/insider-risk-management-policy-templates).
- [Alert timing after policy setup](https://learn.microsoft.com/en-us/purview/insider-risk-management-configure).
- [Users dashboard](https://learn.microsoft.com/en-us/purview/insider-risk-management-users).
- [Insider risk alerts](https://learn.microsoft.com/en-us/purview/insider-risk-management-activities).
- [Admin notifications](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-admin-notifications).
- [Get started with the Insider Risk Management Triage Agent](https://learn.microsoft.com/en-us/purview/copilot-in-purview-triage-irm-agent-get-started).

➡️ **Continue:** [Step 4 — Keep or remove the lab policy](Step4-Keep-or-Remove.md)
