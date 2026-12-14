# Step 2 — Publish the label to one test user

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Publish only the lab label to only the dedicated test user, with no default or mandatory labeling, then confirm readiness with checks rather than a timer.

---
## Table of Contents

- [2.1 Publish to the test user only](#21-publish-to-the-test-user-only)
- [2.2 Leave the policy settings off](#22-leave-the-policy-settings-off)
- [2.3 Wait with readiness checks](#23-wait-with-readiness-checks)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Publish to the test user only

Complete [Step 1](Step1-Create-Lab-Label.md) first. The lab label must exist,
must be scoped to files, and must have no encryption.

1. In the Purview portal, go to **Solutions** > **Information Protection** >
   **Publishing policies** > **Label policies**, and select **Publish label**.
2. Choose only **TTT Lab - Confidential Test**. Don't add any other label.
3. If the wizard shows **Assign admin units**, leave the default
   **Full directory**. The user selection on the next page limits the scope.
4. On the users and groups page, select **only** your dedicated test user. Do
   not select all users, all groups, or a group that contains real users.
5. Name the policy `TTT Lab - Label policy - test user` and add a description
   that names the lab and `<your-handle>`.
6. Complete the policy settings page as described in
   [2.2](#22-leave-the-policy-settings-off), then review and submit. Completing
   the wizard publishes the policy automatically.

You may use a test-only group instead of the user, provided it contains only
test users. Learn lists mail-enabled security groups, security groups,
distribution groups and Microsoft 365 groups as supported. Group membership
changes can take 24–48 hours to apply, so selecting the user directly is
faster for this lab.

> ⚠️ **Watch out** Publishing to all users shows the lab label in every user's
> Office apps. Check the users and groups page twice before you submit. If you
> published too widely, edit **only this lab policy** to remove the extra
> users, and record the mistake.

---
## 2.2 Leave the policy settings off

The policy settings you see match the label's scopes. Because the lab label is
scoped to files, expect document settings. Names can differ in your portal; the
rule is to leave every setting off that applies a label automatically, requires
a label, or changes what the test user must do.

| Setting | Lab choice | Why |
| --- | --- | --- |
| Default label for documents | **None** | A default label would label new documents, including the control file. |
| Require users to apply a label | Off | Mandatory labeling would force a label onto the control file. |
| Require justification to remove or lower a label | Off | Keeps the lab path simple. An existing policy may still require justification; Step 3 records that. |
| Custom help page link | Blank | No help content is needed for a single test user. |
| Any email, meeting, site, group or Power BI setting shown | Off or not configured | The lab label isn't scoped to those locations. |

Record the lab policy's position in the label policy list. Learn explains that
a user included in several policies sees the labels from all of them. When
their **settings** conflict, the setting from the policy with the highest order
number applies. Because only the test user is in the lab policy, that effect is
limited to the test user. Don't reorder existing label policies.

> 💡 **Why** Learn recommends having as few label policies as possible. One
> small, clearly named policy is easy to find, review and remove. Don't solve a
> propagation delay by creating more policies or publishing more widely.

---
## 2.3 Wait with readiness checks

Learn advises allowing up to 24 hours for new labels and label policy settings
to reach users and services. Office for the web may update sooner, sometimes
within an hour. Pausing here overnight is normal. Use these checks instead of
assuming that a fixed time has passed:

| Check | Ready when |
| --- | --- |
| Portal | The lab policy is listed, publishes only the lab label, and targets only the test user. |
| Account in Word | On the Windows device, desktop Word shows the test user under **File** > **Account**. |
| Label menu in Word | In a new blank document, the sensitivity bar next to the file name, or **Home** > **Sensitivity**, lists **TTT Lab - Confidential Test**. |
| Optional second user | A non-admin user who isn't in the lab policy doesn't see the lab label. |
| Optional Word for the web | Only if your tenant **already** has sensitivity labels turned on for Office files in SharePoint and OneDrive. Don't turn that on for this lab. |

If the label doesn't appear, close all Office apps and check again later. Then
confirm that Word is a subscription edition and the build supports the label
experience you expect. On Windows, Learn lists the sensitivity bar from Current
Channel 2302, Monthly Enterprise Channel 2303 and Semi-Annual Enterprise
Channel 2302. Learn also notes that built-in labeling isn't available if an
Office setting still selects the retired Azure Information Protection add-in.

> 🔍 **Prove it to yourself** Record when you published the policy, when the
> lab label first appeared in the test user's Word, and the Word version and
> channel. These times are useful evidence of real propagation in your tenant.

---
## ✅ What you built

- [ ] The lab policy publishes only the lab label to only the test user.
- [ ] It sets no default label, no mandatory labeling and no justification requirement.
- [ ] I didn't edit or reorder any existing label policy.
- [ ] The lab label appears for the test user in desktop Word, and I recorded when.

---
## References

- [Publish sensitivity labels by creating a label policy](https://learn.microsoft.com/en-us/purview/create-sensitivity-labels).
- [Label policy priority](https://learn.microsoft.com/en-us/purview/sensitivity-labels).
- [Requirements for labeling in Office apps](https://learn.microsoft.com/en-us/purview/sensitivity-labels-office-apps).
- [Minimum versions for the sensitivity bar](https://learn.microsoft.com/en-us/purview/sensitivity-labels-versions).
- [Sensitivity labels for Office files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files).

➡️ **Continue:** [Step 3 — Apply the label and collect evidence](Step3-Apply-and-Verify.md)
