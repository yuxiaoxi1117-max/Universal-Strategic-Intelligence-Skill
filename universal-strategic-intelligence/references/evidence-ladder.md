# Evidence grades and verification plans

## Evidence grades
| Grade | Meaning | How to write it |
|---|---|---|
| Verified | Backed by a primary source or reproduced; others can re-check it | Conclusion + source / reproduction steps |
| Inferred | Derived from verified facts but not directly verified | Conclusion + "inferred, based on: …" |
| Unverified | Memory, analogy, secondhand claims | To-verify list only, never as fact |

## Source priority
1. The user's own system tests (logs, screenshots, table records)
2. Official documentation, specifications, source code
3. Official support articles / announcements
4. Community posts (leads only; require secondary verification)

## Verification plan format
| Step | Action | Expected result | Pass/fail criterion | Evidence kept |
|---|---|---|---|---|
| 1 | … | … | Objective pass/fail condition | Screenshot / log / table record |

## Required case types
- Positive: the standard path succeeds
- Negative: privilege escalation, invalid input, frozen/deleted objects
- Boundary: concurrency, duplicate submission, rollback
- Regression: behavior that must not change indeed did not

## Reporting format
- Verified: … (with evidence location)
- Inferred: … (with basis)
- To verify: … (with verification steps)
- Overturned: … (with the new fact)
