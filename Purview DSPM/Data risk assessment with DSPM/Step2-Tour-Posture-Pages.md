# Step 2 — Tour the posture pages read-only

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Find your way around the current DSPM experience, read the posture, objectives and reports pages, and recognize which buttons would create real tenant policies.

---
## Table of Contents

- [2.1 Orient yourself in the current DSPM](#21-orient-yourself-in-the-current-dspm)
- [2.2 Read the Posture page](#22-read-the-posture-page)
- [2.3 Explore the oversharing objective](#23-explore-the-oversharing-objective)
- [2.4 Open the reports](#24-open-the-reports)
- [2.5 Optional: look at AI observability read-only](#25-optional-look-at-ai-observability-read-only)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Orient yourself in the current DSPM

Continue only after the readiness checks in
[Step 1](Step1-Prepare-Test-Site.md) are recorded. For this whole step, sign in
with your **view-only** account if you have one.

Microsoft announced general availability of the new DSPM experience in May
2026, and Learn now describes it as the **current** version. The earlier
experiences remain available as **DSPM (classic)** and **DSPM for AI
(classic)**, but Learn says most new features are added to the current version
only. Status was checked on 2026-12-08; recheck the linked pages before you
run the lab.

If you used the classic versions, Learn's task mapping places familiar work
here:

| Task from a classic version | Where it lives in the current DSPM |
| --- | --- |
| Setup tasks, including auditing | **Getting Started** on first use, then **Actions** > **Setup tasks** |
| Recommendations and one-click policies | **Actions** > **Remediation actions** |
| Data risk assessments | **Discover** > **Data risk assessments** |
| Reports and trends | **Reports**, and the **Posture** page |
| Apps and agents | **Discover** > **Apps and agents** (Agent 365 is under **AI observability**) |
| AI activity in Activity explorer | **Discover** > **Activity explorer** > **AI activities** tab |

> 💡 **Why** Most demo notes and videos about DSPM predate general
> availability. Mapping old names to the current navigation prevents you from
> running the lab in a classic page by mistake.

---
## 2.2 Read the Posture page

Select **DSPM** > **Posture**. Learn describes it as the dashboard with key
posture metrics, the top objectives to address based on risk, a snapshot of
data use across your data estate and a 30-day trend graph.

1. Read each metric and note in your private record whether it shows data,
   shows zero or is still empty.
2. Hover over or open a metric's details to see what it counts. Don't export
   tenant-wide data into a public location.
3. Ignore the suggested Security Copilot prompts for now. They are optional
   and covered in 2.5.

> 🔍 **Prove it to yourself** The Posture page is tenant-wide. Your two or
> three synthetic files are a tiny fraction of it, so they're unlikely to move
> any headline number. That's why Step 3 scopes an assessment to your site
> instead of relying on this dashboard.

---
## 2.3 Explore the oversharing objective

1. Select **DSPM** > **Objectives**. Learn describes each objective as a data
   security goal with a remediation plan that includes one-click policies and
   recommended actions.
2. Open **Prevent oversharing of sensitive data** and read its remediation
   plan. Note which actions it recommends and which solutions they belong to,
   such as data loss prevention, sensitivity labels or data risk assessments.
3. Close the objective without selecting any action, policy or recommendation.

> ⚠️ **Watch out** One-click policies and recommended actions create **real**
> tenant policies in their own solution areas. Learn notes, for example, that
> some default policies cover all users and groups, and that the policies that
> use Adaptive Protection turn it on with default risk levels if it isn't
> already on. Some options also need pay-as-you-go billing. They're outside
> this lab unless the tenant owner authorizes and scopes them separately.

---
## 2.4 Open the reports

1. Select **DSPM** > **Reports**. Learn says these reports help you track
   sensitive data usage and labeling, policy usage and risky behavior of users
   and AI agents.
2. Open two or three reports. For each, record its name, the time range it
   uses and whether it shows data in your test tenant.
3. If you want a copy, export it only to your approved private evidence
   location. Reports can include real user and site names.

> 💡 **Why** Reports show trends over time; they don't let you test a change on
> demand. A custom assessment, scoped to your site, gives you a repeatable
> before-and-after comparison, which is what the rest of this lab builds.

---
## 2.5 Optional: look at AI observability read-only

This section is optional and changes nothing.

- Open the **AI observability** page in DSPM. Learn describes it as an
  inventory of AI apps and agents, including Microsoft Agent 365, with
  activity in the last 30 days, how many are high risk and how many have
  sensitive interactions. In a quiet test tenant it may be empty; record that
  rather than generating AI activity for the lab.
- Don't open or request access to the prompts and responses in AI interaction
  events. Viewing them needs additional content-viewer roles, and they can
  contain real users' content. This lab neither needs nor asks for them.
- Don't create collection policies to capture AI interactions. Learn lists
  them as optional setup tasks; they're tenant-wide owner decisions.

> ⚠️ **Watch out** Security Copilot prompts on the Posture page and the Data
> Security Posture Agent are never required for this lab. Learn lists
> enabling Security Copilot for Purview as a prerequisite, Security Copilot
> usage consumes provisioned capacity that has a cost, and the Data Security
> Posture Agent was still described as being in preview when checked on
> 2026-12-08. Use them only if the tenant owner has already provisioned and
> approved them, and record any usage.

---
## ✅ What you built

- [ ] I can find Posture, Objectives, Reports and Data risk assessments in the current DSPM.
- [ ] I recorded which posture metrics and reports show data in my test tenant.
- [ ] I read the oversharing objective's remediation plan without applying anything.
- [ ] I can explain why one-click policies and recommended actions are real tenant changes.

---
## References

- [Learn about Data Security Posture Management](https://learn.microsoft.com/en-us/purview/data-security-posture-management-learn-about).
- [Find familiar tasks from the classic versions](https://learn.microsoft.com/en-us/purview/dspm-task-mapping).
- [Permissions for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-permissions).
- [One-click policies and their effects](https://learn.microsoft.com/en-us/purview/dspm-for-ai-considerations).
- [Considerations and prerequisites for DSPM](https://learn.microsoft.com/en-us/purview/data-security-posture-management-considerations).
- [Get started with the Data Security Posture Agent](https://learn.microsoft.com/en-us/purview/copilot-in-purview-posture-agent-get-started).
- [General availability announcement for the new DSPM experience (May 2026)](https://www.microsoft.com/en-us/security/blog/2026/05/21/whats-new-in-microsoft-security-may-2026/).

➡️ **Continue:** [Step 3 — Run a custom data risk assessment](Step3-Run-Custom-Assessment.md)
