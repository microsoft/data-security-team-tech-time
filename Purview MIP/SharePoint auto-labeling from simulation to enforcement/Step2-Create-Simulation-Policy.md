# Step 2 — Create the policy in simulation

> **Duration:** 13 minutes | **Mode:** Hands-on
>
> **Goal:** Create one auto-labeling policy that targets only the test site, uses the existing SIT and label, and starts in simulation so that nothing is labeled yet.

---
## Table of Contents

- [2.1 Start a custom auto-labeling policy](#21-start-a-custom-auto-labeling-policy)
- [2.2 Name the policy and choose the existing label](#22-name-the-policy-and-choose-the-existing-label)
- [2.3 Scope the policy to one site](#23-scope-the-policy-to-one-site)
- [2.4 Add a rule that uses the existing SIT](#24-add-a-rule-that-uses-the-existing-sit)
- [2.5 Leave additional label settings unselected](#25-leave-additional-label-settings-unselected)
- [2.6 Start simulation without automatic turn-on](#26-start-simulation-without-automatic-turn-on)
- [2.7 Understand the policy states](#27-understand-the-policy-states)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Start a custom auto-labeling policy

Complete [Step 1](Step1-Prepare-Test-Site.md) and its baseline first. Sign in
to `https://purview.microsoft.com` with your temporary **Compliance Data
Administrator** or **Compliance Administrator** assignment.

1. Go to **Solutions** > **Information Protection** > **Policies** >
   **Auto-labeling policies**.
2. Select **+ Create auto-labeling policy**.
3. Choose to **apply** a sensitivity label, not remove one. Removing labels is
   a separate scenario, not this lab.
4. On **Choose info you want this label applied to**, select **Custom**, then
   **Custom policy**.

Learn notes that page order and available settings can vary by portal
experience. Follow the settings shown in your wizard, keeping the choices
below.

> 💡 **Why** A custom policy lets you choose the exact SIT you've already
> verified. A template can add conditions that your synthetic files were never
> designed to satisfy.

---
## 2.2 Name the policy and choose the existing label

1. On **Name your auto-labeling policy**, enter **TTT SPO auto-label - lab01**.
   Add a description such as "Lab only: one test site, existing SIT, delete
   after the lab."
2. On **Choose a label to auto-apply**, select **+ Choose a label** and pick
   the existing published, non-encrypting label you recorded in Step 1.
3. On **Assign admin units**, keep **Full directory**.

> ⚠️ **Watch out** If the label you expect isn't offered, don't create or
> publish a new one here. Check its scope and publishing with the label owner.
> Learn also notes that with admin units, SharePoint locations can't use
> specific included or excluded sites, which this lab depends on.

---
## 2.3 Scope the policy to one site

On **Choose locations where you want to apply the label**:

1. Select **SharePoint sites** only. Leave the Exchange and OneDrive
   locations unselected.
2. For SharePoint, don't keep the default of **All included**. Select the link
   to choose specific instances to include, and add only the test site URL you
   recorded in Step 1.
3. Confirm that no other site is listed and that no exclusions are needed.

> 💡 **Why** Learn allows up to 1,000 explicitly included or excluded sites per
> policy, and the tenant-wide labeling ceiling is shared across all policies.
> A one-site scope keeps your evidence unambiguous and your impact small.

> ⚠️ **Watch out** If you can't choose specific sites and only **All
> included** is available, stop. A policy for all sites would evaluate every
> site in the tenant once it's turned on.

---
## 2.4 Add a rule that uses the existing SIT

1. On **Set up common or advanced rules**, choose **Common rules**.
2. Create a rule named **Existing SIT match - lab01**.
3. Under **Content contains**, select **Add** > **Sensitive info types**, then
   select the existing SIT you recorded.
4. Set the confidence level and instance count to the values the SIT owner
   verified against your positive files. Don't lower them to force a match.
5. Save the rule and confirm that its status is on.

Record the rule's SIT, confidence level and instance count privately. Step 3
compares the simulation result against exactly these values.

> 💡 **Why** Learn explains that simulation evaluates the classification results
> already available for files. Changing a custom SIT, or restarting simulation,
> doesn't reclassify files that haven't changed. That is why this lab consumes
> a verified SIT and fresh files instead of tuning anything here.

---
## 2.5 Leave additional label settings unselected

On **Additional label settings**, leave every option cleared.

| Option | Why it stays off in this lab |
| --- | --- |
| **Emails only** | Overrides existing labels on emails. This policy doesn't target Exchange. |
| **All locations** | Overrides an existing label, including a manually applied one, on files when the policy's label has higher priority. Your files are unlabeled, and this would widen what the policy can change in the site. |
| Apply encryption to email received from outside your organization | Visible only when the selected label applies encryption. If you see it, you've chosen an encrypting label; go back and check the prerequisite. |

Learn notes that an auto-labeling policy never removes an existing label to
leave content unlabeled, and that by default a manually applied label isn't
replaced. Automatic labeling can replace a lower-priority label that was
applied automatically, but not a higher-priority one.

---
## 2.6 Start simulation without automatic turn-on

1. On **Decide if you want to test out the policy now or later**, select
   **Run policy in simulation mode**.
2. Learn describes an option to turn the policy on automatically if it isn't
   edited for 7 days. **Don't select it.** You want to review simulation and
   turn the policy on yourself.
3. On **Summary**, check the name, label, single site, rule and mode. Then
   create the policy.
4. Return to **Auto-labeling policies**. Confirm that the policy appears in
   the **Simulation** section and that its details show simulation as running.
5. Record the time you started simulation.

Simulation evaluates and logs matches without applying labels. Learn notes
that it can take 12 hours to complete and sends a completion email to the user
configured to receive activity alerts. It isn't a fully silent dry run:
activity alerts can still be generated if alert policies exist.

> ⚠️ **Watch out** Don't open, edit or move the test files while simulation
> runs. A changed file can be reclassified and might not match the current
> simulation run.

> 💡 **Why** Learn states that you can't automatically label documents until
> the policy has run at least one simulation. Simulation is required, not just
> recommended.

---
## 2.7 Understand the policy states

| State | What it means | What changes in the site |
| --- | --- | --- |
| Off | Created but not evaluating | Nothing |
| Simulation | Matches are being evaluated and recorded | Nothing; no label is applied |
| Ready to turn on | Simulation completed and is awaiting your decision | Nothing yet |
| On | The policy labels matching supported files at rest and continues to evaluate new and modified files | Labels are applied, without visual markings |
| Deleted | No longer evaluating | No further labeling; labels already applied are not removed by this lab |

A PowerShell equivalent of this step exists:
`New-AutoSensitivityLabelPolicy` with `-SharePointLocation` and
`-Mode TestWithoutNotifications`. This lab uses the portal so that each stage
is visible.

---
## ✅ What you built

- [ ] I created **TTT SPO auto-label - lab01** from a custom policy, with Full directory.
- [ ] The policy targets only the test site, with Exchange and OneDrive off.
- [ ] Its single rule uses the existing SIT at the verified thresholds.
- [ ] Additional label settings are cleared, and automatic turn-on is not selected.
- [ ] The policy is in simulation, and I recorded the start time.

---
## References

- [Creating an auto-labeling policy](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#creating-an-auto-labeling-policy).
- [Learn about simulation mode](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#learn-about-simulation-mode).
- [Will an existing label be overridden?](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#will-an-existing-label-be-overridden).
- [Auto-labeling classification and simulation concepts](https://learn.microsoft.com/en-us/purview/auto-label-classification-simulation).
- [Use PowerShell for auto-labeling policies](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#use-powershell-for-auto-labeling-policies).

➡️ **Continue:** [Step 3 — Compare simulation with applied labels](Step3-Verify-Labels.md)
