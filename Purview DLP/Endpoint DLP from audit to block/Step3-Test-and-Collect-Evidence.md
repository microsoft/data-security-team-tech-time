# Step 3 — Compare simulation with enforcement

> **Duration:** 15 minutes | **Mode:** Hands-on
>
> **Goal:** Observe an allowed matching print in simulation, a blocked matching print in enforcement, and a working negative control.

---
## Table of Contents

- [3.1 Prove the simulation result](#31-prove-the-simulation-result)
- [3.2 Enable the scoped block](#32-enable-the-scoped-block)
- [3.3 Record what actually happened](#33-record-what-actually-happened)
- [3.4 Diagnose differences without widening scope](#34-diagnose-differences-without-widening-scope)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Prove the simulation result

Complete [Step 2](Step2-Create-Scoped-Policy.md) and its sync gate. Sign in to
Windows as the test user. Use the same app as the baseline check: Notepad for
`.txt` files or desktop Word for `.docx` files, with the device's own
**Microsoft Print to PDF** printer.

1. Open the prepared positive file in the local working folder. For the label
   route, confirm it still carries the selected label.
2. Print it, saving a new file named `sensitive-audit.pdf` in that folder.
3. Open the PDF and verify that it contains the expected synthetic text. Record
   the action time and close the source document and PDF viewer.
4. Print the prepared control file to `control-audit.pdf`.
   It should also contain its input text.
5. As the authorized reviewer, open **Data loss prevention > Activity explorer**.
   Filter to the time window, test user and device. Use the Endpoint DLP
   activity filter set if available.
6. Inspect the event details for the positive sample's print attempt and the
   lab policy/rule. Record the file, activity, policy match and result.

Activity explorer is delayed, not a live stream. Keep the device online,
refresh after allowing ingestion time, and record the time when evidence
becomes visible. Do not enable enforcement until the positive policy match is
visible and understood.

The control should not match **this rule's chosen SIT or label condition**.
It may still have general file-activity records or match another policy.
Absence of all activity is not a requirement, and an empty explorer view is
not proof that the control passed.

> 🔍 **Prove it to yourself** The useful simulation evidence is a PDF containing
> the positive sample **and** an event tying that action to the intended rule.
> Either observation alone is incomplete.

---
## 3.2 Enable the scoped block

Only continue when simulation produced the expected result and the authorized
test scope is unchanged.

1. Edit **TTT Endpoint DLP - lab01** and change the policy state to **Turn it
   on**. Keep the same SIT or label condition, user/device scope and Print = Block action.
2. Save, note the change time, and repeat the device sync check from Step 2.
3. Confirm that `sensitive-enforced.pdf` does not already exist. Reopen the
   saved positive sample and try printing it to that new name.
4. Observe the block notification if displayed. Verify that no usable PDF
   containing the protected text was produced. Opening the print dialog or
   seeing a file-name prompt is not evidence that printing succeeded.
5. Close the file. Print the negative control to a new name:
   `control-enforced.pdf`. Open the output and verify its text.
6. Return to Activity explorer after ingestion. Correlate the positive attempt
   with the intended rule and blocked result.

> ⚠️ **Watch out** This is a real enforcement change, although limited to the
> test pair. If it affects unexpected content or users, turn off **this lab
> policy**, wait for sync and follow [Step 4](Step4-Cleanup.md).
> Do not stop Defender services or turn off tenant-wide monitoring.

There is no override in this rule. A business-justification/override exercise
is a different test, not a substitute for proving this block.

---
## 3.3 Record what actually happened

Copy this table into your approved private evidence record. Replace **Not run**
only after testing; keep failures and delays.

| Check | Expected | Observed |
| --- | --- | --- |
| Baseline prints before the lab policy | Positive and control both produce usable PDFs | Not run |
| Positive print in simulation | Usable PDF and matching lab-rule event | Not run |
| Control in simulation | Usable PDF; no match to this rule | Not run |
| Positive print in enforcement | Blocked; no usable protected PDF; correlated blocked event | Not run |
| Control in enforcement | Usable PDF; no match to this rule | Not run |
| Positive print after rollback in Step 4 | Usable PDF after the off state reaches the device | Not run |

Record which route you used, the exact selected SIT and thresholds or file
label, and who confirmed the prerequisite files. A successful SIT-based run
does not validate the label route, or vice versa.

Also record OS/client versions, app/file format, role configuration, policy state-change and
sync times, action times, ingestion waits, and the cleanup inventory. Keep
actual identifiers and raw records private. A repository summary should use
synthetic aliases and state exactly which assertions succeeded or failed.

No separate DLP alert is required: alert thresholds and notification settings
are independent of this Activity explorer check. Do not enable paid triage or
evidence-collection features to obtain a result.

---
## 3.4 Diagnose differences without widening scope

| Symptom | Check before retrying |
| --- | --- |
| Positive does not match the chosen SIT in simulation | Compare the policy's SIT, confidence and count with the verified prerequisites. Return an unsuitable file/SIT pair to its owner; do not tune the classifier inside this lab. |
| A labeled file does not match | Same-tenant file label, exact selected label, saved metadata and supported file/app. A label name typed in the document is not a sensitivity label. |
| Positive prints while policy is on | Latest sync, policy mode, both user/device scopes, Print action, local saved file, and path exclusions |
| The control is blocked | Read the actual matched policy/rule; check for another policy, wrong file contents or an automatically applied label. Do not change shared classifiers or publishing policies to force a pass. |
| No event appears | Correct time range and filters, reviewer access, online device and ingestion delay; widen the time window before assuming failure |
| No PDF for any file | Retest the baseline printer/app; distinguish a broken print path from DLP |
| Toast is missing | Check the actual print result and correlated event; a notification alone is neither necessary nor sufficient proof |
| A save prompt appears but no useful output exists | Inspect the output and event result; the print dialog can open before enforcement completes |

Keep the lab marked `draft` if the intended sequence cannot be demonstrated.
Do not record an unrelated historical event as evidence for your current test.

---
## ✅ What you built

- [ ] I observed an allowed positive print and the correct rule match in simulation.
- [ ] I observed a blocked positive print after enforcement and current sync.
- [ ] The control still printed and did not match this rule.
- [ ] I recorded whether this run used an existing SIT or an existing file label.
- [ ] My evidence distinguishes endpoint behavior, event ingestion and untested assumptions.

---
## References

- [Endpoint activities and file classification](https://learn.microsoft.com/en-us/purview/endpoint-dlp-learn-about).
- [Print-to-file support and Endpoint DLP settings](https://learn.microsoft.com/en-us/purview/dlp-configure-endpoint-settings).
- [Activity explorer, permissions and event timing](https://learn.microsoft.com/en-us/purview/data-classification-activity-explorer).
- [Troubleshoot device configuration and policy sync](https://learn.microsoft.com/en-us/purview/dlp-edlp-tshoot-sync).

➡️ **Continue:** [Step 4 — Restore and clean up](Step4-Cleanup.md)
