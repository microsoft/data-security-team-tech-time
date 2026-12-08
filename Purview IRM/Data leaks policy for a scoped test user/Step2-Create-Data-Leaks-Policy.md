# Step 2 — Create a Data leaks policy for the test user

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Create one policy from the Data leaks template that includes only the test user, uses a trigger you understand and keeps default thresholds.

---
## Table of Contents

- [2.1 Choose the trigger route](#21-choose-the-trigger-route)
- [2.2 Start the policy wizard](#22-start-the-policy-wizard)
- [2.3 Include only the test user](#23-include-only-the-test-user)
- [2.4 Leave priority content unspecified](#24-leave-priority-content-unspecified)
- [2.5 Configure the trigger](#25-configure-the-trigger)
- [2.6 Select indicators and keep default thresholds](#26-select-indicators-and-keep-default-thresholds)
- [2.7 Review warnings and submit](#27-review-warnings-and-submit)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Choose the trigger route

Complete [Step 1](Step1-Prepare-Roles-and-Settings.md) first, including the
settings baseline. A user is evaluated by a Data leaks policy only after a
**triggering event**. Learn lists two kinds for this template: a DLP policy
match that creates a **High** severity alert, or a built-in exfiltration
event that you choose as a trigger.

| Route | Use it when | What it needs |
| --- | --- | --- |
| **A. User performs an exfiltration activity** (recommended) | You want a self-contained test | The email indicator enabled in Step 1 and an authorized external test mailbox |
| **B. User matches a data loss prevention (DLP) policy** (optional) | You already run a DLP policy and want to connect it to IRM | An existing DLP policy for Exchange, SharePoint or OneDrive that creates **High** severity incident reports and includes the test user |

Choose one route and record it. Testing both routes at once makes it harder to
explain which event brought the user into scope.

> 💡 **Why** Route A keeps every moving part inside this lab. Route B is
> realistic for organizations that already use DLP, but Learn states that DLP
> alerts with Low or Medium severity don't trigger an IRM alert. If your DLP
> rule doesn't report High severity, changing it is a DLP decision for that
> policy's owner, not a shortcut to take here.

---
## 2.2 Start the policy wizard

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com)
   with the IRM Admins account.
2. Open **Insider Risk Management** > **Policies** and select **Create
   policy**.
3. On the template page, choose the **Data leaks** category and then the
   **Data leaks** template. If the wizard shows the template's prerequisites
   and triggering events, read them. Select **Next**.
4. Enter the name `TTT IRM data leaks - <your-handle>` and a description such
   as `Draft TTT lab. Scoped to one test user. Owner: <your-handle>.`
5. If an **Admin units** page appears, follow the owner's guidance and choose a
   unit that contains the test user. Don't widen the unit to make the user
   appear.

> ⚠️ **Watch out** You can't change a policy's name or template after it is
> created. Check the name before you continue; a mistake means deleting the
> policy and starting again.

---
## 2.3 Include only the test user

On **Users and groups**:

1. Select **Include specific users and groups**, not **Include all users and
   groups**.
2. Add `<test-user-1>` only. Guest accounts aren't supported.
3. Leave the optional **Exclude users and groups** setting, labeled as preview
   on 2026-12-08, empty. It isn't needed when only one user is included.

Microsoft 365 groups, distribution groups and security groups are supported.
A single named user is the clearest scope for this test, so don't add a group
even if it contains only the test user.

> 💡 **Why** Learn states that submitting the wizard creates and activates the
> policy for everyone it includes; this lab has no off or simulation stage to
> fall back on. The included-users list is its main safety boundary.

---
## 2.4 Leave priority content unspecified

On **Content to prioritize**, select **I don't want to specify priority
content right now** and continue.

Priority content can focus a policy on chosen SharePoint sites, sensitivity
labels, sensitive information types, file extensions or trainable classifiers.
Leaving it out keeps this test independent of other labs' labels and
classifiers. Record the choice; you can explore priority content separately.

---
## 2.5 Configure the trigger

On **Triggers**, follow your route.

**Route A — exfiltration activity**

1. Select **User performs an exfiltration activity**.
2. Select **Sending email with attachments to recipients outside the
   organization**, or the equivalent label you recorded in Step 1. Select
   nothing else unless the owner approved the optional SharePoint indicator.
3. If the indicator is greyed out, it isn't turned on in Settings. The wizard
   offers **Turn on indicators**, but return to
   [Step 1.6](Step1-Prepare-Roles-and-Settings.md#16-enable-only-the-indicators-you-need)
   instead, so the change is recorded in your baseline.
4. On the trigger thresholds page, keep **Use default thresholds
   (Recommended)**.

**Route B — DLP policy match**

1. Select **User matches a data loss prevention (DLP) policy**.
2. Choose **one** existing DLP policy. Learn recommends a dedicated DLP policy
   for this purpose; an IRM policy can reference up to 20.
3. Confirm with the DLP owner, and record, that the policy:
   - covers Exchange, SharePoint or OneDrive;
   - includes `<test-user-1>`;
   - sets **Incident reports** to **High** severity in the rule that your test
     will match.

Learn notes that the DLP alerts indicator doesn't support Endpoint, Teams or
other workloads, so choose a DLP rule for Exchange, SharePoint or OneDrive.
Learn also advises being selective with High severity to avoid noisy IRM
triggers.

> ⚠️ **Watch out** Don't change thresholds to force an alert. Learn describes
> default thresholds as the recommended starting point, and custom thresholds
> change what this test proves. If you can't produce a trigger with default
> thresholds, record that result in Step 3.

---
## 2.6 Select indicators and keep default thresholds

On the **Indicators** page, the wizard lists only the indicators turned on in
**Settings**.

1. Select the email indicator, plus the SharePoint indicator only if the owner
   approved it in Step 1.
2. Leave sequence detection, cumulative exfiltration detection and risk score
   boosters unselected unless the owner asks for them. They aren't needed to
   test the trigger. If the wizard requires a choice, record exactly what you
   selected.
3. On the indicator thresholds page, keep **Use default thresholds for all
   indicators**.

Threshold recommendations based on real-time analytics, labeled as preview on
2026-12-08, need a policy that includes all users. They don't apply to this
scoped test.

---
## 2.7 Review warnings and submit

1. On **Review**, read every suggestion and warning. Record them word for word
   in your private record.
2. Check that the summary shows the Data leaks template, the lab name, only
   `<test-user-1>`, your chosen trigger, the selected indicators and default
   thresholds.
3. Select **Submit**. Record the creation time. Submitting creates and
   activates the policy.

If the review shows a warning about the trigger or the DLP policy, select
**Back** and fix that page before you submit. Don't submit a policy that you
already know can't trigger.

> 🔍 **Prove it to yourself** Open **Policies** and find
> `TTT IRM data leaks - <your-handle>`. Its details should list exactly one
> included user and the trigger you chose. Note the **Users in scope** count
> now; you will compare it in Step 3.

---
## ✅ What you built

- [ ] I chose one trigger route and recorded why.
- [ ] The policy uses the Data leaks template and the lab name.
- [ ] Only `<test-user-1>` is included, and no group or exclusion was added.
- [ ] Priority content is unspecified, and default trigger and indicator thresholds are kept.
- [ ] I recorded the review warnings, the creation time and the initial users in scope.

---
## References

- [Create a policy with the policy wizard](https://learn.microsoft.com/en-us/purview/insider-risk-management-configure).
- [Data leaks template, triggering events and DLP prerequisites](https://learn.microsoft.com/en-us/purview/insider-risk-management-policy-templates).
- [Policy indicators and triggering indicators](https://learn.microsoft.com/en-us/purview/insider-risk-management-settings-policy-indicators).
- [Create and deploy a DLP policy](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).

➡️ **Continue:** [Step 3 — Verify the policy and generate a test signal](Step3-Verify-and-Test-Signal.md)
