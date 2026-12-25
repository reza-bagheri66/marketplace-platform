# Marketplace Architecture Review Protocol

> Project-specific adaptation for Marketplace Platform. This document supplements the upstream architecture-review method and must be checked against the live repository before each review.

## 1. Project Identity

Repository: `reza-bagheri66/marketplace-platform`

Main branch: `main`

Project type:
Documentation-led architecture design for a multi-vendor B2C and B2B marketplace with operational tools.

Current implementation status:
Product implementation has not yet started. Do not assume that documented architecture has already been implemented.

## 2. Evidence and Authority

The repository is the source of evidence. Do not rely on remembered project status or assumptions when current repository evidence can be inspected.

Inspect relevant sources as appropriate:
- Architecture decisions and decision records.
- Module documentation under `app-docs/`.
- `docs/ARCHITECTURE_DESIGN_SEQUENCE.md`.
- `docs/IMPLEMENTATION_SEQUENCE.md`.
- `roadmap.md`.
- Audit mandates and reports under `review-reports/`.
- `AGENTS.md` and other repository guidance.

Do not assume that one file is authoritative for every subject. Establish the source of truth for each concept from the repository's own conventions and explicit decisions.

If two sources conflict:
1. Record both sources and their exact locations.
2. Check dates, decision status, and explicit supersession.
3. Do not silently choose one.
4. Report unresolved authority conflicts for owner evaluation.

## 3. Architecture Foundation

The following items have different approval statuses. Verify each item's
current status against authoritative project documents and explicit
decision records before treating it as approved.

Approved architectural foundation:
- Django Modular Monolith.
- Explicit module data ownership.
- Service Interface, Domain Event, and Background Task patterns where appropriate.
- Staged implementation rather than premature microservices.

Proposed or not yet formally approved:
- PostgreSQL as the database technology.
- PostGIS as the geospatial extension.

Do not treat proposed technologies as approved decisions unless an
authoritative decision record explicitly confirms their approval.

## 4. Important Domain Boundaries

Verify these boundaries when reviewing relevant documents:

- `payments`: platform payment transactions, refunds, and provider reconciliation.
- `settlements`: financial obligations, allocations, balances, and discrepancies.
- `platform_accounting`: accounting books of the platform company only.
- `pos`: point-of-sale operations.
- `inventory`: inventory operations.
- Seller private accounting is outside the Marketplace scope.
- `marketplace` is not a Django application.
- `core` is not interchangeable with `common`.

Do not collapse these responsibilities without an explicitly approved decision.

## 5. Business and Operational Constraints

Verify these constraints against current decisions and module documents:

- POS and Inventory are complementary but separate modules.
- POS is not offered without Inventory.
- Business Management Suite access requires platform registration and business application review.
- Physical-only sellers may use approved local operational features without loading their full inventory into central inventory.
- Online sellers require central synchronization and local continuity during outages.
- Do not interpret this as an offline-first architecture for the entire platform.

## 6. Current Audit Status — Snapshot Only

The following status was verified from the roadmap on 2026-12-25. It is not permanent and must be rechecked before every review:

- AUDIT-01 through AUDIT-05: completed.
- AUDIT-06: under owner evaluation and report completion.
- AUDIT-07: not started.
- Product implementation: not started.

Before every review, verify statuses against the current repository, especially:
- `roadmap.md`
- `docs/ARCHITECTURE_DESIGN_SEQUENCE.md`
- Relevant audit reports and mandates
- Relevant decision records

If sources disagree, report the conflict. Do not silently choose one.

## 7. Audit Sequence Rules

The architecture design process has 13 stages.

- Preserve the official sequence.
- Keep stage numbering separate from audit numbering.
- Do not start AUDIT-07 without explicit owner approval of AUDIT-06.
- Do not mark an audit approved merely because a report exists.
- Do not change roadmap or audit status.
- Do not infer approval from silence, elapsed time, or a reviewer's recommendation.

## 8. Decision Classification

Classify relevant information as one of:

- Approved Decision
- Proposed Decision
- Open Question
- Superseded Decision
- Rejected Decision
- Confirmed Constraint
- Reviewer Recommendation
- Unverified Assumption

A reviewer recommendation must never be presented as an approved decision.

When a decision is superseded, preserve its historical status and identify the decision that superseded it when evidence exists.

## 9. Evidence Requirements

Every significant finding must reference:
- Exact file path.
- Relevant heading or section.
- Supporting evidence.
- Related decision or document, if applicable.

Use line numbers when available. If line numbers are unavailable, cite the exact heading or section.

When evidence is missing, state what is missing.

Do not invent file paths, decision IDs, audit outcomes, approvals, or implementation status.

## 10. Finding Validation

Before reporting a candidate finding:
- Search for explicit decisions that explain the current design.
- Check whether the apparent duplication is intentional boundary translation.
- Check whether a rule is delegated to another module by contract.
- Look for counter-evidence in related documents.
- Distinguish missing documentation from a proven architectural defect.
- Downgrade or reject claims that cannot survive the disproof pass.
- State confidence as High, Medium, or Low.

## 11. Recommendations and Owner Decisions

Keep these separate:
- Confirmed facts and evidence.
- Reviewer's interpretation.
- Recommendation.
- Decision required from the owner.

For each non-trivial recommendation, identify where evidence supports it:
- Expected blast radius.
- Dependencies.
- Validation needed.
- Rollback considerations.
- Likely responsible owner, if established by repository evidence.

Do not invent an owner or implementation plan where the repository does not establish one.

## 12. Reporting and Change Control

Reports may be prepared for owner review.

Do not save reports into the repository unless the owner explicitly authorizes the exact action.

Do not edit architecture documents, decision records, roadmap, audit reports, or implementation files.

All proposed changes require owner approval before execution.
