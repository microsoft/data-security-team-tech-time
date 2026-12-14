# Microsoft Purview — SharePoint auto-labeling from simulation to enforcement

> **Goal of this lab:** Use an existing sensitive information type and an existing published sensitivity label to run a service-side auto-labeling policy for one SharePoint site in simulation, then turn it on and prove which files were actually labeled while an unlabeled control stays unlabeled.

**Draft lab:** These are instructions for an authorized test environment, not
evidence that the exercise has been run successfully. If you run it end to
end, share a [lab test report](https://github.com/microsoft/data-security-team-tech-time/issues/new?template=lab-test-report.md)
to help validate it.

| Lab detail | This lab |
| --- | --- |
| Level | Intermediate |
| Lifecycle | draft |
| Last tested | Not tested in a live tenant |
| Consenting stewards | Unassigned |
| Tested environment | Not recorded; intended environment is an isolated commercial Microsoft 365 tenant with one dedicated SharePoint test site and desktop Word or Word for the web |
| Tested prerequisites | Not recorded; confirm the licences, roles, tenant settings, existing SIT and existing published label below before execution |
| Evidence | Not collected; Step 3 supplies an expected-versus-observed record |
| Limitations | Simulation timing, labeling throughput, portal wording and cleanup have not been validated; no OneDrive, Exchange, PDF, encryption, label-removal or client-side auto-labeling coverage is claimed |
| Cleanup results | Not executed; Step 4 turns off and deletes the lab policy and removes the synthetic files; the existing SIT, label, label policy and tenant settings are preserved, and labels already applied are expected to stay on files until those files are deleted |
| Documentation reviewed | 2026-12-08; public references below |

## By the end you will have…

- Three unlabeled synthetic files in one dedicated SharePoint test site: two
  that your existing sensitive information type (SIT) is verified to match and
  one control that it does not match.
- A new auto-labeling policy scoped to **only** that site, using the existing
  SIT and an existing published, non-encrypting sensitivity label.
- Simulation results that show which files **would** be labeled, with proof
  that simulation applied nothing.
- Evidence, from the library, Word and Activity explorer, of the labels the
  policy **actually** applied after you turned it on.
- A clear mental model of how simulation, service-side labeling and Word's
  client-side automatic or recommended labeling differ.
- A cleanup record that removes the policy and test files and is honest about
  what remains.

**Creating or tuning SITs, creating or publishing labels, and changing tenant
settings are outside this lab.** Bring those as prerequisites.

---
## The big picture

```text
+-------------------+    +-------------------+    +-------------------+
| Prerequisites     | -> | Test site files   | -> | Auto-label policy |
| Existing SIT +    |    | 2 positives +     |    | 1 site only,      |
| published label;  |    | 1 control, all    |    | existing SIT and  |
| SPO labeling on   |    | unlabeled         |    | existing label    |
+-------------------+    +-------------------+    +-------------------+
                                                            |
                                                            v
+-------------------+    +-------------------+    +-------------------+
| Clean up          | <- | Turn on + verify  | <- | Simulate + review |
| Policy off, then  |    | Library column,   |    | Matches only; no  |
| deleted; test     |    | Word, Activity    |    | label is applied  |
| files removed     |    | explorer          |    | to any file       |
+-------------------+    +-------------------+    +-------------------+
```

---
## Lab steps

| # | File | What you do | Hands-on? | Duration |
| --- | --- | --- | --- | --- |
| 1 | [Step 1 — Prepare the test site and files](Step1-Prepare-Test-Site.md) | Confirm prerequisites and roles, then upload unlabeled positive and control files | Yes: Hands-on | 12 minutes |
| 2 | [Step 2 — Create the policy in simulation](Step2-Create-Simulation-Policy.md) | Scope a new auto-labeling policy to one site and start simulation | Yes: Hands-on | 13 minutes |
| 3 | [Step 3 — Compare simulation with applied labels](Step3-Verify-Labels.md) | Review matches, turn the policy on and verify real labels | Yes: Hands-on | 20 minutes |
| 4 | [Step 4 — Turn off and clean up](Step4-Cleanup.md) | Turn off and delete the policy, remove test files and record what remains | Yes: Hands-on | 10 minutes |

**Total active time:** 55 minutes. All active timings are estimates.
**Preparation time:** Allow roughly 30–60 minutes for test identities, role
assignments, a dedicated test site and synthetic files, and more if the
prerequisite SIT or published label still needs to be built. Label publishing
and role assignments have their own delays; complete them before the timed
exercise.
**Propagation/processing waits:** Additional and excluded from active time.
Microsoft Learn notes that simulation can take 12 hours to complete. After
the policy is turned on, labeling is not immediate: policy-level labeling
progress updates every 48 hours, Activity explorer can take 60 to 90 minutes
to show an activity, and the library **Sensitivity** column can take a while
to show a non-encrypting label. Plan Steps 1–2 for one session and Steps 3–4
for a later one.

---
## Prerequisites

| You need… | Why |
| --- | --- |
| Authorization for an isolated nonproduction Microsoft 365 tenant | An auto-labeling policy writes label metadata to real files. Even a one-site policy is a tenant configuration change. |
| Licensing that includes service-side automatic labeling | The Microsoft Purview service description lists the feature row **Client and service-side automatic sensitivity labeling** against specific suites, such as Microsoft 365 E5. Manual-labeling entitlements alone don't include it. The admin who configures the policy and the test site's owners and members need eligible licences; check the current row rather than assuming. |
| Task-specific roles, assigned temporarily | Use the breakdown in Step 1. Creating and turning on the policy needs **Compliance Administrator** or **Compliance Data Administrator**; don't use Global Administrator as a shortcut. |
| An existing SIT, built-in or custom, already verified on your synthetic content | The policy consumes it unchanged. Record its exact name, confidence level and instance count. This lab doesn't create or tune SITs. |
| An existing sensitivity label that is published, file-scoped and non-encrypting | The label must be published to at least one user, include **Files & other data assets** in its scope and not be a parent label. A non-encrypting label avoids the extra encryption requirements for auto-labeling. |
| Sensitivity labels for Office files in SharePoint and OneDrive already enabled | Learn lists this as required before any label can be applied to files in those locations. It's a tenant-wide setting owned by your tenant administrator; this lab only checks it. |
| Microsoft 365 auditing turned on | Required for simulation and for Activity explorer evidence. Your tenant owner enables it; this lab doesn't. |
| Auto-labeling available in your tenant's region | If the **Auto-labeling policies** page isn't visible, the feature may be unavailable in your region because of a backend Azure dependency. |
| One dedicated SharePoint test site that you own | The policy is scoped to this site only. Use a library with no default sensitivity label and without required check-out. |
| A test user who is a member of the site, plus Word | Used to open files and observe the applied label. Desktop Word or Word for the web works. |
| Synthetic positive and control content | A synthetic value that your existing SIT is verified to match, and a control without it. Never use real personal or business data. |
| A cost and cleanup plan | This lab creates no Azure resources and enables no pay-as-you-go features. Existing subscriptions still cost money. Labels already applied are expected to stay on files until those files are deleted. |

> 💡 **Why** Read [Lab Foundations](../../Lab%20Foundations/README.md) first for
> the shared preparation checklist and synthetic fixture conventions. No
> preconfigured demo tenant, default label policy or existing auto-labeling
> policy is assumed.

> 💡 **Why** If you don't yet have a published, non-encrypting test label,
> complete [Publish and apply a sensitivity label](../../Purview%20MIP/Publish%20and%20apply%20a%20sensitivity%20label/README.md)
> first. It produces a file-scoped label published to a test user, which this
> lab consumes unchanged. Keep its label and label policy in place until you
> finish here.

If a prerequisite isn't ready, complete it with its owner before continuing.
In particular, if **Information Protection** > **Sensitivity labels** shows a
message to turn on the ability to process content in Office online files, with
a **Turn on now** button, the tenant setting isn't enabled. Stop and escalate
to your tenant administrator; don't select it yourself.

---
## How to use this guide

- Follow the four steps in order. **Expected** results are hypotheses to check,
  not pre-filled test evidence.
- 💡 **Why** explains a design choice.
- ⚠️ **Watch out** identifies a safety boundary or common failure.
- 🔍 **Prove it to yourself** names the evidence to collect.
- Tick the ✅ checklists only after observing the result. Keep real
  identifiers, portal exports and screenshots in your approved private
  evidence location; publish only a sanitized summary.
- Portal labels can change. If a page, option or required permission differs,
  use the linked current guidance and leave the policy in simulation or off
  until the difference is understood.

---
## Key references

- [Apply a sensitivity label to content automatically](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically).
- [Auto-labeling classification and simulation concepts](https://learn.microsoft.com/en-us/purview/auto-label-classification-simulation).
- [Review auto-labeling simulation results](https://learn.microsoft.com/en-us/purview/auto-label-simulation-results).
- [Enable sensitivity labels for Office files in SharePoint and OneDrive](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files).
- [Learn about sensitivity labels, including label priority](https://learn.microsoft.com/en-us/purview/sensitivity-labels).
- [Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Troubleshoot auto-labeling policies](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365/purview/sensitivity-labels/troubleshoot-auto-labeling-policies).
- [Microsoft Purview permissions and temporary assignments](https://learn.microsoft.com/en-us/purview/purview-permissions).
- [Microsoft Purview service description and licensing](https://learn.microsoft.com/en-us/office365/servicedescriptions/microsoft-365-service-descriptions/microsoft-365-tenantlevel-services-licensing-guidance/microsoft-purview-service-description).

**Provenance:** The workflow was adapted from two of the contributor's local
documents: `Information Protection Demo_02_01_2023_V1.3.docx`, titled
*Information Protection Demo Guide* (reviewed through its text extract
`mip-guide.txt`), and the contributor's local notes titled
*Microsoft Information Protection — New Features Demo Notes*. The contributor
explicitly confirmed permission to adapt their workflow on 2026-12-08. That
confirmation is specific to this adaptation, not approval to publish other
local materials or to change the repository's release status.

| Source treatment | Record |
| --- | --- |
| Retained contribution | The original guides' create policy → simulate → review matches → turn on → inspect the library and the file workflow, including an unlabeled comparison file and the observation that service-side labeling adds no content markings, is acknowledged here. |
| Changes | Replaced the demo tenant, demo personas, retired portal paths and ready-made sample files with explicit prerequisites, the Microsoft Purview portal, a one-site scope and learner-made synthetic files. The SIT and published label are prerequisites; their creation, tuning and publishing are excluded. Added current Learn facts on simulation, timing, label precedence, roles and licensing, an expected-versus-observed record, and an honest cleanup that keeps applied labels in view. The sources' label-removal and Exchange scenarios are not included. |
| Source assets and notices | The original documents remain unchanged locally. No original prose, screenshots, scripts, sample files, tenant details or persona names are redistributed; the source acknowledgement is retained above. |
| New content | Instructions are newly authored using the cited public technical guidance. Learners supply synthetic files appropriate to their existing SIT; no source assets are bundled. Repository content and code terms remain as described in the [licensing notice](../../README.md#licensing). |
| Approval boundary | Adaptation permission does not establish product validation, peer approval or public-release approval; [governance](../../GOVERNANCE.md) still applies. |

---
> **Ready?** Start with [Step 1 — Prepare the test site and files](Step1-Prepare-Test-Site.md) →
