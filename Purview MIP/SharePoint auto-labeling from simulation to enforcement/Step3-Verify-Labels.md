# Step 3 — Compare simulation with applied labels

> **Duration:** 20 minutes | **Mode:** Hands-on
>
> **Goal:** Prove that simulation matched the positive files without labeling anything, then turn the policy on and prove which files actually received the label while the control stays unlabeled.

---
## Table of Contents

- [3.1 Review the simulation overview](#31-review-the-simulation-overview)
- [3.2 Prove that simulation labeled nothing](#32-prove-that-simulation-labeled-nothing)
- [3.3 Turn on the policy](#33-turn-on-the-policy)
- [3.4 Verify labels in the library](#34-verify-labels-in-the-library)
- [3.5 Verify the label in Word](#35-verify-the-label-in-word)
- [3.6 Verify in the review pages and Activity explorer](#36-verify-in-the-review-pages-and-activity-explorer)
- [3.7 Record what actually happened](#37-record-what-actually-happened)
- [3.8 Diagnose differences without widening scope](#38-diagnose-differences-without-widening-scope)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Review the simulation overview

Return after the simulation started in
[Step 2](Step2-Create-Simulation-Policy.md) has had time to complete; Learn
notes that it can take 12 hours.

1. In `https://purview.microsoft.com`, go to **Solutions** > **Information
   Protection** > **Policies** > **Auto-labeling policies**.
2. Select **TTT SPO auto-label - lab01**. In the policy details panel, select
   **Summary** > **View details** to open **Simulation overview**.
3. Record the **Status**, **Duration** and **Matched items**. Learn lists
   **Simulation complete**, **Simulation almost complete** and **Simulation
   expiring soon** as states that can be eligible for turning on.
4. Under **Policy matches per rule**, confirm that the matches belong to your
   rule and that the location is SharePoint.
5. Under **Sensitive info types**, confirm that the detected SIT is the one you
   selected.
6. Select **Review sample items**, when displayed, to open **Items to review**.
   Confirm that both positive files are listed and the control isn't.
7. Export any results you need for comparison before you edit anything.

> 💡 **Why** Learn describes **Matched items** as an estimate, not a count of
> successfully labeled files. A count marked **(partial)** includes only the
> workload results available so far, and **Not available** isn't the same as
> zero. Samples are retained for 30 days.

Without the **Data Classification Content Viewer** role, you won't see the
file preview. File names and properties are enough for this lab.

---
## 3.2 Prove that simulation labeled nothing

Before turning the policy on, check the library as the site owner:

1. Open the **TTT-autolabel-lab01** folder and refresh the view.
2. Confirm that the **Sensitivity** column is still blank for all three files.
3. Optionally, in Activity explorer, filter to the test site and the
   simulation window. Learn lists **Auto-labeling simulation** as an activity
   type, separate from **Label applied**.

Learn also states that modified, modified-by and date values aren't changed
by auto-labeling policies, in simulation or when labels are applied. Compare
the details pane with your Step 1 baseline.

> 🔍 **Prove it to yourself** The useful simulation evidence is the positive
> files listed as matches **and** an unchanged, blank Sensitivity column. A
> match alone doesn't prove that a label will be applied, and a blank column
> alone doesn't prove that the policy evaluated anything.

---
## 3.3 Turn on the policy

Only continue when simulation matched the positive files, not the control,
and the policy still targets only the test site.

1. In **Auto-labeling policies**, select **TTT SPO auto-label - lab01**.
2. Select **Turn on policy** and confirm.
3. Confirm that the policy now shows as on, and record the time.

If **Turn on policy** is unavailable or greyed out, check the simulation
status and your role. Learn requires **Compliance Administrator** or
**Compliance Data Administrator** to move a policy from **Ready to turn on** to
**On**.

> ⚠️ **Watch out** From now on, the policy labels matching supported files
> already at rest in the site and continues to evaluate new and modified files
> until it's deleted. Don't upload other content to the test site while it's on.

Labeling isn't immediate. Learn notes that labeling progress initially shows
0 and updates every 48 hours. Plan to check the results later rather than
waiting on screen. This wait isn't part of the active time.

---
## 3.4 Verify labels in the library

After allowing processing time, check the library as the site owner:

1. Open the **TTT-autolabel-lab01** folder and refresh the view.
2. In the **Sensitivity** column, confirm that both positive files show the
   existing label and the control is still blank.
3. Open the details pane for each positive file. Confirm the sensitivity label
   and compare **Modified** and **Modified By** with your Step 1 baseline.

Learn notes that, for labels without encryption, the **Sensitivity** column
can take a while to display the label name. If a file was labeled while it was
checked out, the column doesn't show the label. Check the details pane or the
file itself before concluding that labeling failed.

---
## 3.5 Verify the label in Word

Sign in as `<test-user-1>`. From the library, open `ttt-positive-01.docx` in
desktop Word or Word for the web, and `ttt-positive-02.xlsx` in Excel. Then:

1. Confirm that the existing label is shown as applied. Depending on the app
   version, it appears near the title bar or in the sensitivity bar, and the
   **Sensitivity** button on the **Home** tab shows it as selected.
2. Confirm that no header, footer or watermark was added. Learn states that
   visual markings configured on a label aren't applied to documents when
   you use auto-labeling.
3. Open the control file and confirm that it has no label.
4. Close every file without editing or saving it.

> 💡 **Why** A sensitivity label is stored in the file's metadata and stays
> with the content. Seeing it in the app proves the label is on the file
> itself, not just shown in a SharePoint column.

---
## 3.6 Verify in the review pages and Activity explorer

1. In **Auto-labeling policies**, select the policy, then select **View
   details** in the policy details panel. In the newer experience, review the
   **Overview**, **Labeled items** and **Labeling failures** tabs. Earlier
   portal experiences might open Activity explorer instead. Most data on these
   pages covers the last 30 days.
2. Confirm that both positive files appear under **Labeled items** and that
   the control doesn't appear at all.
3. As the reviewer, open **Activity explorer**. Filter by the date range since
   you turned the policy on, the location, the test site and the existing
   label. Use the predefined filter set for sensitivity labels applied,
   changed or removed, if it's shown.
4. Find a **Label applied** activity for each positive file. Where the
   activity details show **How applied**, confirm that the label was applied
   automatically, not manually.
5. Confirm that no **Label applied** activity from this lab exists for the
   control file.

> ⚠️ **Watch out** Learn is explicit that a simulation match doesn't confirm
> that a label was applied, and a file missing from **Labeling failures**
> isn't proof of success either. Only a labeled item, backed by the file
> itself, proves enforcement.

Learn notes that SharePoint activities take 60 to 90 minutes to appear in
Activity explorer. Content explorer counts can take up to seven days to update
and don't identify the policy that applied a label, so don't use them as your
primary evidence.

**Optional (preview, as of 2026-12-08):** In the **Coverage** column, select
**View coverage** to open **Coverage by simulation context**. It groups files
into buckets such as **Found in simulation**, **Labeled during enforcement**,
**Pending** and **Failed to apply label**. Learn notes that this report isn't
an exact reconciliation between simulation and enforcement and is available
for 30 days after the latest simulation run. Treat it as supporting evidence
only.

---
## 3.7 Record what actually happened

Copy this table into your approved private evidence record. Replace **Not run**
only after testing; keep failures and delays.

| Check | Expected | Observed |
| --- | --- | --- |
| Baseline before the policy | All three files unlabeled; modification details recorded | Not run |
| Simulation match | Both positives in **Items to review** for the lab rule; control not listed | Not run |
| Library during simulation | Sensitivity column blank for all three files | Not run |
| Label applied after turn-on | Both positives under **Labeled items** and showing the existing label in the column, details pane and app | Not run |
| Control after turn-on | Still unlabeled; not under **Labeled items**; no lab **Label applied** activity | Not run |
| Activity explorer | A **Label applied** activity for each positive, applied automatically where **How applied** is shown | Not run |
| Visual markings | None added to the positive files | Not run |
| Modification details | **Modified** and **Modified By** unchanged from the baseline | Not run |
| Word client-side labeling | Not configured by this lab; record any recommendation that appears and its source | Not run |

The three ways a label can be associated with a file are easy to confuse:

| Mechanism | What it is | Changes the file? | In this lab |
| --- | --- | --- | --- |
| Simulation match | The auto-labeling policy records that a file **would** be labeled | No | Proved in 3.1 and 3.2 |
| Service-side labeling | The turned-on policy applies the label to files at rest in SharePoint, without the user opening them | Yes, label metadata only | Proved in 3.4 to 3.6 |
| Client-side automatic or recommended labeling | A label setting, **Auto-labeling for files and emails**, that applies or recommends a label in the Office app while a user works | Yes, when applied or accepted | Not configured; concept only |

Client-side labeling depends on the app and has no simulation mode. It can
show a recommendation and a policy tooltip, and the user can override it. It
can't replace a manually applied label or a higher-priority label. If your
existing label already has client-side auto-labeling configured, Word might
recommend or apply it when a user edits a matching file. Record that as a
separate observation; don't change the label to remove it.

Also record the SIT, thresholds, label, its priority position, the times you
started simulation and turned on the policy, and when each piece of evidence
appeared. Keep actual identifiers and raw exports private. A repository
summary should use synthetic aliases and state exactly which checks succeeded
or failed.

---
## 3.8 Diagnose differences without widening scope

| Symptom | Check before retrying |
| --- | --- |
| Simulation shows no matches | The selected SIT, confidence level and instance count against the verified values; the exact site URL; supported file types; auditing; and whether the files changed after upload. Return an unsuitable file and SIT pair to its owner; don't tune the SIT here. |
| Simulation is still running | Allow the documented time. Restarting simulation doesn't reclassify files. Export any results you need before restarting. |
| **Turn on policy** is greyed out | Simulation status, and whether you hold **Compliance Administrator** or **Compliance Data Administrator** |
| Policy is on but nothing is labeled yet | Processing time and the 48-hour progress refresh; the **Labeling failures** tab; whether a file was open or checked out. An empty failures list doesn't prove that files were labeled. |
| A failure reason says the existing label can't be overridden | The file already carried a label of equal or higher priority. Check your baseline; the files should have been unlabeled. |
| The control was labeled | Read the activity: another policy, a library default label, client-side labeling or control content that actually matches. Don't change shared policies to force a pass. |
| The label shows in Word but not in the column | The column's documented delay for non-encrypting labels, and whether the file was checked out |
| No header, footer or watermark | Expected: auto-labeling doesn't apply visual markings to documents |
| No Activity explorer event | Date range and filters, reviewer role and the 60 to 90 minute delay; widen the time window before assuming failure |

Don't delete the policy to clear a simulation error. Keep the lab marked
`draft` if the intended sequence can't be demonstrated, and don't record an
unrelated historical event as evidence for your current test.

---
## ✅ What you built

- [ ] I reviewed the simulation overview and confirmed that both positives matched and the control didn't.
- [ ] I proved that simulation left every file unlabeled.
- [ ] I turned on only the lab policy and recorded when.
- [ ] I verified the applied label in the library, the app and Activity explorer.
- [ ] My evidence distinguishes simulation matches, applied labels and client-side labeling.

---
## References

- [Review auto-labeling simulation results](https://learn.microsoft.com/en-us/purview/auto-label-simulation-results).
- [Monitoring your auto-labeling policy](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#monitoring-your-auto-labeling-policy).
- [Review coverage by simulation context (preview)](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#review-coverage-by-simulation-context).
- [Compare client-side labeling with auto-labeling policies](https://learn.microsoft.com/en-us/purview/apply-sensitivity-label-automatically#compare-auto-labeling-for-office-apps-with-auto-labeling-policies).
- [Sensitivity labels in SharePoint and OneDrive, including the Sensitivity column](https://learn.microsoft.com/en-us/purview/sensitivity-labels-sharepoint-onedrive-files).
- [Activity explorer](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Troubleshoot auto-labeling policies](https://learn.microsoft.com/en-us/troubleshoot/microsoft-365/purview/sensitivity-labels/troubleshoot-auto-labeling-policies).

➡️ **Continue:** [Step 4 — Turn off and clean up](Step4-Cleanup.md)
