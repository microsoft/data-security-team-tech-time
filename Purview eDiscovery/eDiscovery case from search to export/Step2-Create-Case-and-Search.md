# Step 2 — Create the case and search

> **Duration:** 12 minutes | **Mode:** Hands-on
>
> **Goal:** Create one case, scope it to the two test users, and run a keyword and date search whose statistics and sample match the seed plan.

---
## Table of Contents

- [2.1 Create the case](#21-create-the-case)
- [2.2 Add the test users as data sources](#22-add-the-test-users-as-data-sources)
- [2.3 Build the search query](#23-build-the-search-query)
- [2.4 Generate statistics and a sample](#24-generate-statistics-and-a-sample)
- [2.5 Compare the estimates with the seed plan](#25-compare-the-estimates-with-the-seed-plan)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Create the case

Complete [Step 1](Step1-Prepare-and-Seed.md) and its indexing wait first. Sign
in to the [Microsoft Purview portal](https://purview.microsoft.com) as
`<your-handle>`.

1. Select the **eDiscovery** solution card, then **Cases** in the left
   navigation.
2. Select **Create case**.
3. Enter a case name that is unique in your organization, for example
   `TTT eDiscovery lab <your-handle>`. Add a description such as
   `Synthetic lab; two test users; delete after verification`.
4. Select **Create**. The case opens on the **Searches** tab, and you are
   automatically a member of it.

> 💡 **Why** In the current eDiscovery experience the **case** is the unit that
> holds data sources, searches, review sets, exports and members together.
> Content search now runs inside a system-generated **Content Search** case, so
> a dedicated lab case keeps your work separate and easy to delete in one action.

Every case created in the portal can use premium features when the tenant and
users are licensed for them. There is no separate Standard or Premium case to
choose here.

---
## 2.2 Add the test users as data sources

A user data source typically includes that user's mailbox and OneDrive.
Adding the test users at case level makes them available to every search in the
case.

1. In the case, select the **Data sources** tab, then **Add**.
2. Search for `<test-user-1>` by name or email address, select the user and
   add them. Repeat for `<test-user-2>`.
3. Confirm that both appear in the list and that neither is marked
   **Unverified**. Do not add any other user, group or site.

If you created the optional C5 document, do **not** add its SharePoint site.

> ⚠️ **Watch out** Data sources such as **All people and groups**, a manager, or
> **Frequent collaborators** pull in mailboxes and sites outside the test
> scope. Leave those options alone in this lab.

---
## 2.3 Build the search query

1. On the **Searches** tab, select **Create a search**.
2. Enter a search name that is unique in your organization, for example
   `TTT marker search <your-handle>`, then select **Create**.
3. On the **Query** tab, add the two test users as the search's data sources.
   Select **Manage** to confirm that each includes a mailbox and a OneDrive
   site, then select **Save**.
4. In the condition builder, set **Keywords** to `<marker>` only.
5. Select **Add conditions** and add **Date** with the **Between** operator.
   Use a range from the day before to the day after your seeding date.
6. Read the query back before running it. It must contain the exact marker,
   the date range and only the two test users.

All search times are in Coordinated Universal Time (UTC). If you seeded late in
the evening or early in the morning local time, use the UTC date you recorded.

> ⚠️ **Watch out** A search with an **empty** keyword returns **all** content in
> the selected data sources. Always confirm the marker is in the **Keywords**
> value before you run the query.

The portal builds a Keyword Query Language (KeyQL) query from the conditions. If
you view it, `(c:c)` marks where the conditions start; do not type `(c:c)`
yourself. Operators such as `AND`, `OR` and `NOT` must be uppercase and belong
in the **KeyQL** condition, not in the **Keywords** value.

> 💡 **Why** The keyword finds the seeded items, the date range shows how to
> narrow a real investigation, and the data-source list is the location
> boundary. Together they demonstrate the three dimensions of a scoped search:
> what, when and where.

---
## 2.4 Generate statistics and a sample

1. Select **Run query**.
2. Choose **Statistics**. Leave partially indexed items off for this run so the
   results reflect indexed matches only. Start the process.
3. Wait for the process to finish. You can follow it in **Process manager**.
4. On the **Statistics** dashboard, record **Search hits**, **Locations** and
   **Data sources**. Select **Download report** and save the CSV to your
   private evidence location.
5. Run the query again and choose **Sample**, using up to 10 items per
   location. Open the sampled items and note which seed IDs appear.

> 🔍 **Prove it to yourself** Search for the near-miss value on its own in a
> duplicate of the search (use **Duplicate** on the search), run **Sample**, and
> confirm it finds only C4. Then delete the duplicate. This confirms that C4
> exists and that the marker search excludes it for the right reason.

Statistics are estimates. Learn notes that counts can differ between
statistics, review sets and exports, so the final evidence comes from the
export in Step 4.

---
## 2.5 Compare the estimates with the seed plan

| Check | Expected | Observed |
| --- | --- | --- |
| Data sources with hits | 2 of 2 | Not run |
| Locations with hits | Both mailboxes and `<test-user-1>`'s OneDrive | Not run |
| Search hits | About 7 (P1, P2 and P3 in each mailbox; P4 once). Record the actual number | Not run |
| Sample contains | Only P1–P4 copies | Not run |
| Sample excludes | C1, C2, C3, C4 and the optional C5 | Not run |

The expected hit count is a lab estimate based on where Learn says mail and
chat are stored. Do not "fix" a different count by widening the query. Explain
it in your record instead.

| Symptom | Check before retrying |
| --- | --- |
| No hits at all | Marker spelling, date range in UTC, both data sources added and indexing time. Wait longer before changing the query. |
| Control items appear | The **Keywords** value is not empty and contains only the exact marker, with no wildcard |
| P4 is missing | OneDrive location included for `<test-user-1>`, document saved with the marker text, and indexing time |
| P3 is missing | Chat sent as a 1:1 chat, not a channel post, and both mailboxes included |
| Many unexpected hits | Data sources limited to the two test users, and the marker is unique |
| Locations show errors | Use **Retry failed locations** before changing anything else |

---
## ✅ What you built

- [ ] A dedicated case exists, and only the two test users are its data sources.
- [ ] The search combines the exact marker with a UTC date range.
- [ ] I recorded statistics, a downloaded report and a sample in my private evidence location.
- [ ] I compared the estimates with the seed plan and explained any difference.

---
## References

- [Create and manage cases](https://learn.microsoft.com/en-us/purview/edisc-cases-manage).
- [Data sources in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-data-sources).
- [Create a search for a case](https://learn.microsoft.com/en-us/purview/edisc-search-query).
- [Use the condition builder](https://learn.microsoft.com/en-us/purview/edisc-condition-builder).
- [Keyword Query Language for eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-keyword-query-language).
- [Evaluate and refine search results](https://learn.microsoft.com/en-us/purview/edisc-search-results).

➡️ **Continue:** [Step 3 — Review and tag in a review set](Step3-Review-and-Tag.md)
