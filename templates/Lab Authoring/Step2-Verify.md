# Step 2 — Verify a synthetic record

**Duration:** 10 minutes | **Mode:** Hands-on

> **Goal:** Create a local synthetic record and compare its expected and observed values.

---
## Table of Contents

- [2.1 Create the record](#21-create-the-record)
- [2.2 Compare and document](#22-compare-and-document)
- [✅ What you built](#-what-you-built)
- [References](#references)

---
## 2.1 Create the record

Complete [Step 1](Step1-Plan.md) first. In a new, unsaved text-editor buffer,
type the following synthetic fixture. There is no need to create an asset
directory or connect to a cloud service.

```text
expected: synthetic-only
observed: synthetic-only
```

💡 **Why** A tiny fixture lets you practice recording observable evidence without
collecting personal or customer data.

⚠️ **Watch out** Do not paste existing production logs, source documents,
tenant IDs, hostnames or credentials. This exercise needs only the two lines above.

---
## 2.2 Compare and document

Compare the values character by character. The expected result is two equal
`synthetic-only` values. Temporarily change the observed value to
`needs-review`; the values now differ. Restore it to `synthetic-only` and confirm
the match again. No processing or propagation wait is involved.

🔍 **Prove it to yourself** Record that you observed the mismatch before the
correction. A useful evidence record includes failures, not just the final state.

In a second scratch buffer, record the following fields in your own words:

```text
Expected result:
Observed result:
Mismatch detected:
Correction:
Limitations:
Cleanup inventory: two unsaved local buffers; no cloud resources
```

Do not claim a product test date or environment from this exercise. In a real lab,
store a synthetic evidence summary with that lab and verify actual outcomes,
including supported simulation settings and any timing limitations.

---
## ✅ What you built

- [ ] I created only the two-line synthetic fixture.
- [ ] I observed a mismatch and confirmed the corrected match.
- [ ] My draft evidence states that no product behavior was tested.
- [ ] My cleanup inventory lists exactly what I created.

---
## References

- [Step 1: boundary and expected result](Step1-Plan.md)
- [Landing evidence record](README.md#by-the-end-you-will-have)

Author completion: replace the text comparison with supported product verification
and verified Microsoft Learn references in a real lab.

➡️ **Continue:** [Step 3 — Close the exercise](Step3-Cleanup.md)
