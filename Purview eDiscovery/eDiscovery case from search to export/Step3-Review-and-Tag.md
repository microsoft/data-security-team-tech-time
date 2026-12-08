# Step 3 — Review and tag in a review set

> **Duration:** 10 minutes | **Mode:** Hands-on
>
> **Goal:** Copy the search results into a review set, create a case-specific verification tag group, and leave no item untagged.

---
## Table of Contents

- [3.1 Add the search results to a review set](#31-add-the-search-results-to-a-review-set)
- [3.2 Create a case-specific tag group](#32-create-a-case-specific-tag-group)
- [3.3 Review and tag every item](#33-review-and-tag-every-item)
- [3.4 Understand where review set data lives](#34-understand-where-review-set-data-lives)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 3.1 Add the search results to a review set

Start from the search you created in
[Step 2](Step2-Create-Case-and-Search.md). Do not change its query or data
sources now; the statistics you generated also enable the review set's
sampling options.

1. On the case's **Searches** tab, select your marker search, then
   **Add to review set**.
2. Select **Add to a new review set** and name it `TTT review set`.
3. Under **Select items to add to review set**, choose **Indexed items that
   match your search query**.
4. Under **Configure sampling**, keep **Add all search results to review set**.
5. For files from OneDrive and SharePoint, keep **Latest version only**.
6. Under messages and related items from mailboxes, **clear** **Include Teams
   and Viva Engage conversations**, **Organize conversation into HTML
   transcript** and the cloud attachment option if any of them are selected.
7. Leave every **Tenant-wide source configuration** option cleared.
8. Select **Add to review set**, then follow the process in **Process manager**
   until it completes.

> 💡 **Why** The Teams conversation option collects up to 12 hours of related
> messages when one message matches. In a real investigation that context is
> valuable, but here it would legitimately pull the C2 control into the review
> set and blur the control check. Leaving context and transcripts off keeps
> the review set close to one item per collected message.

Adding to a review set runs the search again, so the count can differ slightly
from the Step 2 statistics. Record the number of items the review set reports.

---
## 3.2 Create a case-specific tag group

1. Select the case's **Review sets** tab and open `TTT review set`.
2. On the **All items** tab, select **Manage** > **Tags**.
3. On **Manage tags**, enter the tag group name `Lab verification` and choose
   **Single-select**.
4. Add two tags: `Seeded marker confirmed` and `Unexpected investigate`.
5. Select **Save**.

> 💡 **Why** Single-select forces one decision per item: either it matches the
> seed plan or it needs investigation. Case-specific tags disappear with the
> case. Tag templates (preview) are organization-wide artifacts that would
> outlive this lab, so they are not used here.

---
## 3.3 Review and tag every item

1. Open each item in the review set list and identify it against the seed
   plan by its subject, text or file name.
2. Select every item that is a copy of P1, P2, P3 or P4.
3. Select **Tag files**. Choose **Tag selected items**, keep any expand
   selection option at **None**, and apply `Seeded marker confirmed`.
4. Select any remaining item, such as a control or something you did not
   seed, and apply `Unexpected investigate`. Record what it is in your private
   evidence log.
5. Prove that nothing is left untagged: select **Add conditions**, choose the
   **Tags** condition with the **Is empty** operator, then **Run query**. The
   list should be empty. Clear the query afterward.

| Check | Expected | Observed |
| --- | --- | --- |
| Items in the review set | About 7, matching the Step 2 hits; record the actual number | Not run |
| Items tagged `Seeded marker confirmed` | Every review set item, covering P1–P4 | Not run |
| Items tagged `Unexpected investigate` | None | Not run |
| Untagged items after the **Is empty** query | None | Not run |

> ⚠️ **Watch out** Tagging is a review decision, not proof by itself. If an
> item is tagged `Unexpected investigate`, do not delete it to make the result
> look clean. Find out why it matched, record it, and carry it into Step 4.

---
## 3.4 Understand where review set data lives

When you add items to a review set, eDiscovery copies them from the original
mailboxes and OneDrive into Microsoft-managed Azure Storage provisioned for the
case, then reindexes them. Optical character recognition (OCR) runs at this
stage too.

That copy has consequences you will meet again in Step 5:

- Deleting a seeded email or file from a mailbox or OneDrive does **not**
  remove its copy from the review set.
- Learn states that deleting the **case** is the way to remove review set
  items, for example after data spillage.
- Review set contents are covered by per-case limits. Learn currently lists up
  to 100 review sets per case and 1 TB per review set. This lab uses a tiny
  fraction of both.

> 💡 **Why** Search results are a live view of the source; a review set is a
> frozen copy. That is why a review set suits review and export, and why it
> needs its own cleanup.

---
## ✅ What you built

- [ ] A review set holds the search results, collected without conversation context.
- [ ] A case-specific, single-select tag group named `Lab verification` exists.
- [ ] Every review set item is tagged, and the **Is empty** query returns nothing.
- [ ] I recorded the review set count and any unexpected item privately.

---
## References

- [Add search results to a review set](https://learn.microsoft.com/en-us/purview/edisc-search-add-to-review-set).
- [Manage review sets](https://learn.microsoft.com/en-us/purview/edisc-review-set-manage).
- [Tag items in a review set](https://learn.microsoft.com/en-us/purview/edisc-review-set-tagging).
- [Search content in a review set](https://learn.microsoft.com/en-us/purview/edisc-review-set-search).
- [Limits in eDiscovery](https://learn.microsoft.com/en-us/purview/edisc-ref-limits).

➡️ **Continue:** [Step 4 — Export and verify the results](Step4-Export-and-Verify.md)
