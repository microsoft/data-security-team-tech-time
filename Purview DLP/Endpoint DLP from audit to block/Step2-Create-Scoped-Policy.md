# Step 2 — Create a narrowly scoped policy

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Create a new policy for only the test user and device, review it while off, and then start a non-enforcing simulation.

---
## Table of Contents

- [2.1 Set the policy boundary](#21-set-the-policy-boundary)
- [2.2 Configure one print rule](#22-configure-one-print-rule)
- [2.3 Review before simulation](#23-review-before-simulation)
- [2.4 Wait for the current policy](#24-wait-for-the-current-policy)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Set the policy boundary

Complete the prerequisite and onboarding checks in [Step 1](Step1-Prepare-and-Onboard.md).
Do not modify a default policy or broaden an existing policy for this exercise.

1. Open **Data loss prevention > Policies > Create policy** in the
   [Microsoft Purview portal](https://purview.microsoft.com).
2. If the wizard offers policy types, choose **Enterprise applications &
   devices**. Some documented versions call this **Data stored in connected
   sources**. The intended location is **Devices**, not inline web traffic.
3. Choose **Custom > Custom policy**. Name it `TTT Endpoint DLP - lab01`,
   using your unique suffix, and add a description identifying it as lab-only.
4. Retain the administrative scope authorized for your policy author. An
   administrative unit controls the author's reach; it does not replace the
   user/device targeting below.
5. Enable only **Devices**. Deselect every other location.
6. Edit the Devices scope. Select the specific licensed **test user** instead
   of all users.
7. Select **Specific devices and device groups** and include only the test
   device. If using a device group, verify its effective membership contains
   only that device; do not use a broad existing group.

> ⚠️ **Watch out** Endpoint DLP requires both the user and the device to be in
> scope. If you cannot narrow both selectors, stop with the policy off and
> resolve permissions, supported client versions or selector availability.
> Do not fall back to **All users** or **All devices**.

---
## 2.2 Configure one print rule

Choose the option to create/customize advanced rules and add one rule named
`Restrict printing of lab files`.

Choose **one** condition route matching your prepared files:

| Prerequisite route | Condition to select |
| --- | --- |
| Existing SIT | **Content contains > Sensitive info types**; select the existing SIT and use the confidence level and occurrence threshold recorded in Step 1. |
| Existing sensitivity label | **Content contains > Sensitivity labels**; select the exact existing label applied to the positive document, not a label group or an assumed parent-label match. |

Do not combine the routes into an AND condition or add extra SITs/labels.
Doing so would change what the prepared positive and control files prove.
Configure the same endpoint action for either route:

| Setting | Value |
| --- | --- |
| Action | **Audit or restrict activities on devices** |
| Activity selection | **File activities for all apps > Apply restrictions to specific activity** |
| Selected activity | **Print** |
| Print action | **Block**, not Block with override |
| Printer exceptions | None for this new rule |
| Other activity restrictions | None; do not block clipboard, USB, RDP or browsers |
| User notifications | Enable the supported device policy-tip/notification option; no external recipients |
| Incident alerts | Not required for this exercise; Activity explorer is the evidence source |

Save the rule. Leave the existing SIT, label and label-publishing policy
unchanged. Do not enable advanced classification, full-file evidence collection,
network-share coverage or other tenant-wide settings for this exercise.
If your selected detection method needs additional setup, return to preparation
instead of changing shared configuration here.

The rule will eventually block matching print operations. **The policy state
determines when that action is enforced.** A configured Block action in
simulation is not an active block.

---
## 2.3 Review before simulation

1. At the policy-mode page select **Keep it off**. Review and submit the policy.
2. Reopen its configuration and check that the location is Devices only, the
   user and device are the intended lab pair, the chosen SIT or label is correct,
   and Print is the only restrictive activity. Record the policy and rule names.
3. Confirm that no other applicable lab policy will make the control file
   print differently. Do not disable existing protections to force a result.
4. Once the authorized scope is confirmed, change the policy mode to
   **Run the policy in simulation mode** and save.
5. Leave **Show policy tips while in simulation mode** unselected for this
   first observation pass.

| Policy state | Print action in the rule | Expected effect of this policy |
| --- | --- | --- |
| Off | Block | No enforcement from this policy |
| Simulation | Block | Matching print activity is allowed and audited |
| On, later in Step 3 | Block | Matching print activity is blocked |

> 💡 **Why** Keeping the intended rule constant lets you compare the effect of
> changing policy state. Simulation still processes data and records activity;
> it is not an offline or privacy-free mode.

---
## 2.4 Wait for the current policy

In **Settings > Device onboarding > Devices**, open the test device and check
the configuration and policy-sync details. Keep it online until
**Configuration status** and **Policy sync status** are **Updated**, and the
reported last policy-sync time reflects the latest saved policy change.

Read these fields with the access you recorded in
[Step 1.3](Step1-Prepare-and-Onboard.md#13-confirm-the-access-you-actually-need).
A missing field is not a sync result. If the device opens but its policy sync
details or filters are missing, check for DLP policy-read permission, such as
**View-Only DLP Compliance Management**, before treating it as a sync issue, as
the
[read-only device visibility announcement](https://techcommunity.microsoft.com/blog/microsoft-security-blog/least-privilege-device-visibility-in-microsoft-purview/4579218)
advises. If the device list or details are hidden, or the preview is not
available in your tenant, ask the already authorized setup administrator to
verify both statuses and the sync time, and record who checked. Do not add
roles for yourself. Even with the right permissions, the fields shown depend on
the data the device has reported, so keep it online.

A displayed **Not updated** or **Not available** is a real status: follow the
troubleshooting reference below. Either way, the gate does not change. Both
statuses must show **Updated**, with the latest sync time, before you continue.

The device-list status can take up to two hours to update. Record the actual
wait; do not assume a fixed sleep proves readiness. After each policy state
change in this lab, check the current status again.

Once ready, open each local working copy in its desktop app, add an empty
line/paragraph and save it. This creates a modification after the policy is
available. Preserve the detection content and existing labels; for Word
documents, confirm the label has not changed after saving. Close the files.

> 🔍 **Prove it to yourself** Record the policy's **Simulation** state, narrow
> scope and current sync time together. A policy visible in the portal alone
> does not prove that it reached the endpoint.

If sync does not become current, follow the troubleshooting reference below.
Do not enable enforcement while its state is uncertain.

---
## ✅ What you built

- [ ] I created a new policy rather than changing a default policy.
- [ ] Only the licensed test user and test device are in scope.
- [ ] Print is the only restrictive activity, using one existing SIT or label.
- [ ] I reviewed the policy while off and confirmed simulation and policy sync.

---
## References

- [Create and deploy a DLP policy](https://learn.microsoft.com/en-us/purview/dlp-create-deploy-policy).
- [Scope an Endpoint DLP policy by device](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-device-scoping).
- [Print actions and printer exceptions](https://learn.microsoft.com/en-us/purview/endpoint-dlp-create-policy-manage-printer-access).
- [Configuration and policy sync troubleshooting](https://learn.microsoft.com/en-us/purview/dlp-edlp-tshoot-sync).

➡️ **Continue:** [Step 3 — Compare simulation with enforcement](Step3-Test-and-Collect-Evidence.md)
