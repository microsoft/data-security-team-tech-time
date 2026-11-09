# Step 1 — Plan the exercise

**Duration:** 5 minutes | **Mode:** Concepts

> **Goal:** Define a safe boundary and an observable result before writing instructions.

---
## Table of Contents

- [1.1 Define the boundary](#11-define-the-boundary)
- [1.2 Define success](#12-define-success)
- [✅ What you learned](#-what-you-learned)
- [References](#references)

---
## 1.1 Define the boundary

Read the [landing prerequisites](README.md#prerequisites) first. This is a local
authoring example, not permission to use a tenant. You will edit synthetic text,
not deploy a service, create identities or enable a policy.

💡 **Why** A small, explicit boundary makes it easier to tell what the exercise
changed and how to undo it.

⚠️ **Watch out** In a real lab, verify current licensing, least-privilege roles,
isolation, costs and supported safe modes before describing any product action.
Never assume an audit-first mode exists or that a retention action is reversible.

---
## 1.2 Define success

For this example, success means a record contains exactly two synthetic labels:
`expected: synthetic-only` and `observed: synthetic-only`. A mismatch must remain
visible until corrected; do not label a failed observation as success.

For a real lab, replace this with the exact expected UI, event, query result or
artifact. State where to look, how long to wait and what to do if it never appears.
Keep preparation, active time and service waits separate.

🔍 **Prove it to yourself** Explain why matching these text labels proves only
that the example record is consistent, not that a security product works.

---
## ✅ What you learned

- [ ] I can state the permitted scope without implying deployment authorization.
- [ ] I can distinguish expected evidence from an observed result.
- [ ] I know that this example does not validate product behavior.

---
## References

- [Landing page](README.md)
- [Safety and evidence conventions](../../CONTRIBUTING.md#safety-and-evidence)

Author completion: add verified Microsoft Learn sources for the actual behavior
and prerequisites in a product lab.

➡️ **Continue:** [Step 2 — Verify a synthetic record](Step2-Verify.md)
