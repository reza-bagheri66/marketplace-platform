# Backend Skill Validation — Task 01

- **Date:** 2026-12-30
- **Repository:** `reza-bagheri66/marketplace-platform`
- **Skill:** `.agents/skills/marketplace-backend-development/`
- **Branch:** `implementation/accounts`
- **Task:** Validate that the latitude and longitude of a personal address are supplied together or both omitted.
- **Outcome:** **PASS**

## Scope and approved behavior

The owner explicitly approved this rule for the Accounts personal address:

- Both coordinates omitted (`None` / `None`): valid.
- Both coordinates supplied: valid.
- Only one coordinate supplied: invalid.
- Zero is a supplied value and is valid when paired with the other coordinate.

The task was deliberately limited to pair-presence validation. Geographic range validation, Iran-specific bounds, conversion, spatial calculations, and broader address validation were out of scope.

## Implementation

Codex created:

- `apps/accounts/validators.py`
- `apps/accounts/tests/test_validators.py`

The validator raises Django `ValidationError` with code `incomplete_coordinate_pair` when exactly one coordinate is `None`. It treats only `None` as absence; empty-string normalization and type/range validation belong to other input-validation boundaries and were not added to this task.

## Validation evidence

Codex reported the following checks:

- Four focused unit tests passed:
  1. `None` / `None` is accepted.
  2. `Decimal("0")` / `Decimal("12.5")` is accepted.
  3. Latitude supplied without longitude raises the expected validation error and code.
  4. Longitude supplied without latitude raises the expected validation error and code.
- `git diff --check` passed.
- No database was used.

The owner reviewed the implementation and the four test cases and accepted the task result as PASS.

## Skill assessment

This task provided evidence that Codex could follow the Backend Skill for a small, bounded Django task: respect the Accounts ownership boundary, implement the explicitly approved rule, add focused tests, and report validation evidence without expanding scope.

**Assessment is limited to this task. It does not certify the entire Backend Skill or performance on larger, cross-module, database, security, or integration work.**

## Git and repository state at task completion

- Working branch: `implementation/accounts`.
- The two task files were untracked in the local worktree at the time of the original task report.
- No task commit, push, pull request, or merge had been performed at that time.
- This validation report is recorded separately from the implementation files.

## Final assessment

**PASS** — for the specific coordinate-pair validation task and the observed Backend Skill behavior.
