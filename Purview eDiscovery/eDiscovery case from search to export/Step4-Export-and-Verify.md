# Step 4 — Export and verify the results

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Export the tagged review set to a protected local folder and prove, item by item, that it contains the seeded marker items and none of the controls.

---
## Table of Contents

- [4.1 Prepare a protected local folder](#41-prepare-a-protected-local-folder)
- [4.2 Export the review set](#42-export-the-review-set)
- [4.3 Download and expand the package](#43-download-and-expand-the-package)
- [4.4 Inspect the item report](#44-inspect-the-item-report)
- [4.5 Record expected versus observed](#45-record-expected-versus-observed)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 4.1 Prepare a protected local folder

Continue from the tagged review set in [Step 3](Step3-Review-and-Tag.md). Use
the managed, encrypted workstation named in the prerequisites. The folder must
not sit inside OneDrive, a synchronized **Documents** or **Desktop** folder, a
network share or a repository.

Use Windows PowerShell to create a **new folder for this run**. If your user
profile is redirected or synchronized, set `$parent` to an approved local
folder on the encrypted drive instead. Never use an existing export folder.

```powershell
$parent = $env:USERPROFILE
$runName = 'TTT-eDiscovery-' + [guid]::NewGuid().ToString('N')
$exportRoot = (New-Item -Path $parent -Name $runName -ItemType Directory -ErrorAction Stop).FullName
$accountSid = [System.Security.Principal.WindowsIdentity]::GetCurrent().User.Value
icacls $exportRoot /inheritance:r /grant:r "*${accountSid}:(OI)(CI)F"
if ($LASTEXITCODE -ne 0) { throw 'Could not restrict this folder. Do not download the export.' }
icacls $exportRoot
$exportRoot
```

Record the **full path** in your private cleanup inventory. Confirm that the
folder is empty and that `icacls` lists only your account. If creation or
either check fails, stop before downloading anything. Don't add `-Force` or
change permissions on an existing directory.

> 💡 **Why** An export is a copy of mailbox and file content that now lives
> outside the service's access controls. Practicing restricted storage with
> synthetic data builds the habit you need when the data is real.

---
## 4.2 Export the review set

1. In the case, open the **Review sets** tab, then `TTT review set`, then the
   **All items** tab.
2. Select **Action** > **Export**.
3. Name the export `TTT export` and add a short description.
4. Under items to include, select **All documents in the review set**.
5. Leave **Associated family items** and **Associated conversation items**
   cleared.
6. For **Export type**, choose **Export items with item report** and select
   **Export tags**. Leave redaction, text files and HTML conversion cleared.
7. For **Export format**, choose **Create .msg files for messages** so each
   message is a separate file. Keep the default package size settings.
8. Select **Export**, then follow the export in **Process manager** until it
   completes.

> ⚠️ **Watch out** Learn states that review set export processes are kept for
> the life of the case, but you must download the content within **30 days**
> of completion. Exports started from a search, rather than a review set,
> expire after **14 days**. Download links are for individual use only, so do
> not forward them.

---
## 4.3 Download and expand the package

1. In **Process manager**, open the completed export process.
2. Download the export packages and save them **directly** into the protected
   folder. Record the package names. If your browser saved them to
   **Downloads** first, move only those packages and confirm those copies are gone.
3. Expand each archive inside the protected folder:

```powershell
Get-ChildItem -LiteralPath $exportRoot -File -Filter '*.zip' | ForEach-Object {
    $target = Join-Path $exportRoot $_.BaseName
    if (Test-Path -LiteralPath $target) { throw "Extraction folder already exists: $target" }
    Expand-Archive -LiteralPath $_.FullName -DestinationPath $target -ErrorAction Stop
}
Get-ChildItem -LiteralPath $exportRoot -Recurse -File |
    Select-Object Name, Length, Directory
```

Learn notes that the built-in Windows unzip tool resets file timestamps.
Whatever tool you use, take original item dates from the item report, not from
the file system.

---
## 4.4 Inspect the item report

The package includes an item report in CSV format. Find it, load it and list
its columns. Column names can change between releases, so the script selects
columns by pattern rather than by exact name.

```powershell
$report = Get-ChildItem -LiteralPath $exportRoot -Recurse -Filter '*.csv' |
    Where-Object Name -Like 'item*' | Select-Object -First 1
$report.FullName
$items = Import-Csv -LiteralPath $report.FullName
"Rows: $($items.Count)"
$items[0].PSObject.Properties.Name
$items | Select-Object *Subject*, *Title*, *FileName*, *Location*, *Tag* |
    Format-List
```

If no file matches `item*`, list every CSV in the package and pick the one
with one row per exported item.

Then check the controls. Replace the placeholders with your own values:

```powershell
$reportText = Get-Content -LiteralPath $report.FullName -Raw
'<marker>', '<near-miss>', 'Lab C1', 'Lab-C3', 'Lab C4' | ForEach-Object {
    '{0,-20} found: {1}' -f $_, $reportText.Contains($_)
}
```

The marker should be found and every control string should not. The item
report may not include chat message text, so also open the exported chat
item and confirm that it contains P3 and not C2.

> 🔍 **Prove it to yourself** Open one exported email and the exported P4
> document on the protected workstation. Seeing the marker in the content
> itself is stronger evidence than a row in a report.

---
## 4.5 Record expected versus observed

Copy this table into your approved private evidence record. Replace
**Not run** only after testing; keep failures and surprises.

| Check | Expected | Observed |
| --- | --- | --- |
| P1 email | Present; a copy from each test mailbox | Not run |
| P2 reply | Present; a copy from each test mailbox | Not run |
| P3 Teams chat | Present; a copy from each test mailbox | Not run |
| P4 document | Present once, from `<test-user-1>`'s OneDrive | Not run |
| C1, C2 and C3 controls | Absent | Not run |
| C4 near-miss | Absent; `<near-miss>` not found in the report | Not run |
| C5 location control (optional) | Absent | Not run |
| Item report rows | Equal to the review set count from Step 3 | Not run |
| Tags in the report | Every row shows `Seeded marker confirmed` | Not run |
| Package location | Only inside this run's protected folder; no copy of these packages left in **Downloads** | Not run |

Also record the case, search, review set and export names, the UTC times of
each process, the counts from Step 2 and Step 3, and how you explained any
difference. Keep real identifiers private. A repository summary should use
the seed IDs and state exactly which checks passed or failed.

| Symptom | Check before retrying |
| --- | --- |
| A control is present | Its review set tag and why it matched; whether conversation or family expansion was selected |
| A seeded item is missing | The review set count, the export option **All documents in the review set** and the export process report |
| No tag column in the report | **Export tags** was selected; re-export rather than editing the report |
| The export failed or is partial | The export process report in **Process manager**; Learn lists per-export limits that this small lab should not reach |

---
## ✅ What you built

- [ ] The export was downloaded only to a protected, non-synchronized local folder.
- [ ] The item report lists P1–P4 and none of C1–C4 (or C5).
- [ ] Every exported item carries the verification tag.
- [ ] My private evidence record contains a completed expected-versus-observed table.

---
## References

- [Export items from a review set](https://learn.microsoft.com/en-us/purview/edisc-review-set-export).
- [Export search results](https://learn.microsoft.com/en-us/purview/edisc-search-export).
- [Process manager](https://learn.microsoft.com/en-us/purview/edisc-process-managers).
- [Process reports](https://learn.microsoft.com/en-us/purview/edisc-process-report).
- [Limits in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-ref-limits).

➡️ **Continue:** [Step 5 — Close out and clean up](Step5-Close-and-Clean-Up.md)
