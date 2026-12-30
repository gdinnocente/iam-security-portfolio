# Identity governance — access reviews using discrete mathematics

**Course:** MM250 Discrete Mathematics, Purdue University Global (2026)

## Objective

Model a role change using sets of entitlements and an access-control matrix. Applying set operations makes it easier to separate access that remains appropriate from access that requires addition or removal.

## Example

A fictional employee moves from Sales to Accounting:

- Current permissions: Email, Sales, CRM
- Approved permissions for the new role: Email, Accounting

| Entitlement | Current | Approved | Recommended review action |
|---|---:|---:|---|
| Email | 1 | 1 | Retain |
| Sales | 1 | 0 | Review for removal |
| CRM | 1 | 0 | Review for removal |
| Accounting | 0 | 1 | Add only after authorization |

The intersection identifies retained privileges, and the two set differences identify possible additions and excess permissions.

## Demonstration

Run `python access_review.py` for a small offline Python adaptation of the set comparison and matrix. The output does not modify real permissions.

A real joiner-mover-leaver process would also verify the employee's identity, manager approval, the authoritative role catalog, exceptions, and audit evidence. Membership alone is not a substitute for an approved access decision.
