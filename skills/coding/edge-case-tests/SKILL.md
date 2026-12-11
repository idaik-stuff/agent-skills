---
name: edge-case-tests
description: Takes a newly written function, query or endpoint, identifies boundary scenarios that are not covered (nulls, concurrency, timeouts, malformed input) and writes the missing unit or integration tests. Use it when the user asks for tests, edge cases, what could break in some code, better coverage, or has just finished a piece of code without tests.
argument-hint: "[function, query, endpoint or file]"
---

# Edge-case tests

The aim is to find where the code breaks, not to raise the coverage figure. A test that cannot fail is worse than none, because it reassures.

## 1. Understand the contract

1. Read the code, its callers and the tests that exist. Copy their framework, style, helpers and location; do not add dependencies without asking.
2. Write what it **should** do, from the spec, types, docs and callers. Not from the code: testing what it does now would freeze its bugs.
3. If the right behaviour for a case is unclear (an empty list: error or zero?), it is a **question**, not a test.

## 2. Find the cases

Go through the list and keep only what can **really happen** here:

| Family | Try |
|---|---|
| **Empty** | null, missing, `""`, `[]`, 0, spaces only |
| **Boundaries** | min, max, one before and after, first and last page |
| **Malformed** | wrong type, truncated JSON, encoding, emoji, very long, injection |
| **Numbers and time** | decimals, negatives, overflow, NaN; DST change, timezone, 29 February, month end |
| **Duplicates and order** | repeated request, unordered, ties |
| **Concurrency** | two at once, read-modify-write, retry of something already done |
| **Dependencies** | timeout, 500, partial response, down halfway through |
| **State** | already deleted, expired, half-migrated |
| **Permissions** | no session, another user's resource |
| **Queries** | NULL in joins and `NOT IN`, zero rows, duplicates from a join, volume |

Rank by **damage × likelihood**. Show the list in a table (case, expected, covered?) and implement the important ones, usually 5–10. Explain in a line what is left out.

## 3. Write

- One behaviour per test, with a name that explains the failure: `test_refund_rejects_amount_above_original`.
- Check the **result**, not internal calls. Mock only what crosses the boundary (network, clock, payments); for queries, use a real test database, never production.
- **Deterministic**: fixed clock and seed, no `sleep`. For concurrency, force the order with barriers or events; if that is not possible, say the test is not reliable rather than leaving one that fails at random.
- For many inputs with the same rule: parametrise, or property-based tests if the project already uses them.

## 4. Prove they work

1. Run them, and the whole suite.
2. Check that each important one **can fail**: break the line it protects for a moment, see it go red, undo that exact edit. Do not use `git checkout` or `git stash` to undo: the user may have unsaved work there.
3. **If a test exposes a bug**, do not touch the production code or adapt the test to the bug: show the case, what was expected and what came out. Leave it failing, or marked as an expected failure with the reason, as the user prefers.

## 5. Close

Cases added, **bugs found** (first), questions of behaviour, and what was not covered and why. With the real output of the run.
