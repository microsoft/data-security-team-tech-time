# Step 2 — Create the policy and run a simulation

> **Duration:** 18 minutes | **Mode:** Hands-on
>
> **Goal:** Build one custom policy and one rule for four Microsoft 365 locations, review it while off, then run it in simulation mode with policy tips and confirm that only the positive items match.

---
## Table of Contents

- [2.1 Start a custom policy](#21-start-a-custom-policy)
- [2.2 Choose and scope the locations](#22-choose-and-scope-the-locations)
- [2.3 Configure one rule](#23-configure-one-rule)
- [2.4 Review while off, then simulate](#24-review-while-off-then-simulate)
- [2.5 Generate simulation test content](#25-generate-simulation-test-content)
- [2.6 Review the simulation](#26-review-the-simulation)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Start a custom policy

Complete the scope, access and baseline checks in
[Step 1](Step1-Prepare-Scope-and-Baseline.md). Do not modify a default policy
or broaden an existing policy for this exercise.

1. Sign in to the [Microsoft Purview portal](https://purview.microsoft.com)
   as the policy author and open **Data loss prevention > Policies**.
2. Select **+ Create policy**, then **Enterprise applications & devices**.
3. Under **Categories** and **Regulations**, select **Custom**, then the
   custom policy template, and select **Next**.
4. Name the policy `TTT Cloud DLP - lab01`, with your suffix if needed. Add a
   description such as "Lab only. Scoped to TTT Cloud DLP pilot and one test
   site. Delete after the lab."
5. On **Assign admin units**, keep **Full directory** if your role allows it.

> ⚠️ **Watch out** Learn's wizard guidance states that policies can't be
> renamed, so choose the name carefully. If the policy is restricted to an
> administrative unit that contains SharePoint sites, it applies to all sites
> in that unit and you can't narrow it to one test site.

---
## 2.2 Choose and scope the locations

On the page where you choose where to apply the policy, turn on only these
four locations and turn off every other location. Then select **Edit** in the
**Actions** column for each one and replace the default "all" scope:

| Location | Scope to set | Why |
| --- | --- | --- |
| Exchange email | Include only the group **TTT Cloud DLP pilot** | The policy applies to mail sent by in-scope senders. |
| SharePoint sites | Include only `https://<tenant>.sharepoint.com/sites/<test-site>` | SharePoint is scoped by site, not by user. |
| OneDrive accounts | Include only the group **TTT Cloud DLP pilot**; add no individual users | Mixing users and groups gives their intersection. |
| Teams chat and channel messages | Include only the group **TTT Cloud DLP pilot** | Group scope covers both chats and channel messages. |

Leave **Devices**, on-premises, third-party app, Power BI and other locations
off. The wizard also lists a Copilot location, documented on 2026-12-08 as
**Microsoft Copilot, Copilot Chat, and Copilot Cowork**, with some
capabilities in preview. It is a separate scenario and out of scope here;
leave it off.

> ⚠️ **Watch out** If you can't narrow a location to the lab group or test
> site, stop with the policy off and resolve the scope or permission issue.
> Do not fall back to **All users and groups** or **All sites**. If Teams DLP
> is not licensed for the test users, leave Teams off and record it as not
> tested.

---
## 2.3 Configure one rule

On **Define policy settings**, select **Create or customize advanced DLP
rules**, select **Next**, then **+ Create rule**. Configure one rule:

| Setting | Value |
| --- | --- |
| Name | `Block lab SIT matches` |
| Condition | **Add condition > Content contains > Add > Sensitive info types**; select the existing SIT with the confidence level and instance count recorded in Step 1 |
| Action | **Add an action > Restrict access or encrypt the content in Microsoft 365 locations > Block users from receiving email or accessing shared SharePoint, OneDrive, and Teams files > Block everyone** |
| User notifications | **On**: **Notify users in Office 365 services with a policy tip**, and notify the user who sent, shared or last modified the content |
| User overrides | Allow overrides from Microsoft 365 services, and require a business justification if the option is offered |
| Incident reports | Severity **High**; **Send an alert to admins when a rule match occurs**; send an alert every time an activity matches the rule |
| Exceptions and extra conditions | None |

Save the rule. Leave the existing SIT unchanged.

> 💡 **Why** **Block everyone** lets you prove the block with two internal
> users. For SharePoint and OneDrive, only the file owner, the last modifier
> and the site admin keep access, so `<test-user-2>` is blocked. **Block only
> people outside your organization** would leave every internal test
> unblocked. For email, **Block everyone** also blocks internal recipients,
> which is why the rule allows an override: you can see the full policy tip
> and justification experience.

> 💡 **Why** Overrides only work when the policy tip option is selected. The
> **High** severity is deliberate: an insider risk data leaks policy can use
> a DLP policy as its trigger only for High severity alerts. See Step 4 if you
> plan to continue to that lab.

Two behaviors to expect later:

- Only the policy tip from the highest-priority, most restrictive matching
  rule is shown. Another policy can therefore change the tip you see.
- Notification emails are sent without encryption, and Teams does not send
  user notification emails. Use synthetic content only.

---
## 2.4 Review while off, then simulate

1. On the **Policy mode** page, select **Keep it off**. Select **Next**,
   review and **Submit** the policy.
2. Reopen the policy. Confirm the four locations and their scopes, the single
   rule, the chosen SIT and thresholds, the Block everyone action, the
   notification and override settings and the High severity. Record the
   policy and rule names.
3. Edit the policy again. On **Policy mode**, select **Run the policy in
   simulation mode** and **Show policy tips while in simulation mode**.
   Submit the change and note the time.
4. Confirm the policy status shows that it is in simulation with
   notifications.

| Policy state | Expected effect of this policy |
| --- | --- |
| Off | No evaluation or enforcement |
| Simulation with policy tips | Matches are recorded and policy tips and notification emails can appear; nothing is blocked |
| On, later in Step 3 | Matching email, shared files and Teams messages are blocked, with overrides where allowed |

> 💡 **Why** Simulation with policy tips shows users the warning without
> blocking them. It is useful for testing the user experience and for
> catching unexpected matches before enforcement. Simulation still processes
> content and sends notifications; it is not an invisible mode.

---
## 2.5 Generate simulation test content

Allow time for the simulation to reach all locations; policy changes
generally take about an hour. That wait is excluded from active time. In
simulation, Exchange and Teams evaluate only **new** items, while SharePoint
and OneDrive evaluate existing and new or changed items, so create fresh
content now.

As `<test-user-1>`, in a private browser window:

1. In Outlook on the web, send the positive snippet to `<test-user-2>` with
   the subject `TTT sim positive`. Note whether a policy tip appears above
   the recipients while you compose. Then send the control snippet with the
   subject `TTT sim control`.
2. In a Teams 1:1 chat with `<test-user-2>`, send the positive snippet and
   then the control snippet.
3. Upload `ttt-positive-sim.docx` and `ttt-control-sim.docx` to a document
   library on the test site.
4. Upload the same two files to your OneDrive and share each one with
   `<test-user-2>` using a link for specific people.

As `<test-user-2>`, confirm that both emails and both chat messages arrived,
and that all four shared files open.

> 🔍 **Prove it to yourself** In simulation, every item should still be
> delivered or open. A tip or notification email is evidence of a match, not
> of a block. Learn notes that Outlook on the web shows the override option
> only when the policy is turned on, so don't expect it yet.

---
## 2.6 Review the simulation

After allowing processing time, return to **Data loss prevention >
Policies**, select the lab policy and select **View simulation**.

1. On **Simulation overview**, check the scanning status per location, the
   total matches and the matched items for each location. Simulations can
   run for up to 15 days, so counts may still change.
2. On **Items for review**, look for the positive items from each location.
   Controls should not appear. The list shows up to 100 items per site per
   rule, which is far more than this lab needs.
3. On the simulation **Alerts** tab, look for High severity alerts for the
   positive items. Simulation alerts appear only here, not in the main DLP
   alerts list.
4. Optionally, in Activity explorer, filter **Policy mode** to
   **TestWithNotifyUser** to see the matches recorded while simulating with
   policy tips.

Record what you saw for each location:

| Simulation check | Expected | Observed |
| --- | --- | --- |
| Email positive and control | Positive is listed as a match and may show a tip; both are delivered | Not run |
| Teams positive and control | Positive is listed as a match; both are delivered | Not run |
| SharePoint positive and control | Positive is listed as a match and may show a tip; both open for `<test-user-2>` | Not run |
| OneDrive positive and control | Positive is listed as a match and may show a tip; both open for `<test-user-2>` | Not run |
| Simulation alerts | High severity alerts for positives only, on the simulation Alerts tab | Not run |
| Unexpected matches | None outside the lab users and test site | Not run |

If the positive items don't match, or the controls or unexpected items do,
keep the policy in simulation and use the diagnosis table in Step 3 before
enforcing.

---
## ✅ What you built

- [ ] I created a new custom policy rather than changing a default policy.
- [ ] Only four locations are on, each scoped to the lab group or test site.
- [ ] One rule uses the existing SIT, Block everyone, policy tips, overrides and High severity alerts.
- [ ] I reviewed the policy while off, then ran it in simulation with policy tips.
- [ ] My simulation results show positive items matching and controls not matching.

---
## References

- [Create and deploy a DLP policy](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [Create a DLP policy to protect email](https://learn.microsoft.com/en-us/purview/dlp-create-policy-cc-email).
- [Create a DLP policy for SharePoint and OneDrive sharing](https://learn.microsoft.com/en-us/purview/dlp-create-policy-spo-odb-external).
- [DLP policy reference: actions, notifications and overrides](https://learn.microsoft.com/en-us/purview/dlp-policy-reference).
- [Learn about simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-learn).
- [Get started with simulation mode](https://learn.microsoft.com/en-us/purview/dlp-simulation-mode-get-started).
- [User notifications and policy tips](https://learn.microsoft.com/en-us/purview/dlp-use-notifications-and-policy-tips).
- [Microsoft 365 Copilot location for DLP](https://learn.microsoft.com/en-us/purview/dlp-microsoft365-copilot-location-learn-about).

➡️ **Continue:** [Step 3 — Enforce the policy and collect evidence](Step3-Enforce-and-Collect-Evidence.md)
