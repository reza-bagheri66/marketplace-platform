# Backend Implementation Workflow

> Status: Working draft v0.1 — reconstructed checkpoint for continuity. The risk-based testing policy in Section 8 was explicitly approved by the project owner. Other sections remain draft and must be reviewed before this reference is considered final.

## 1. Purpose

This document defines a repeatable, evidence-based workflow for implementing backend tasks in the Marketplace Platform.

The workflow is subordinate to approved project decisions, module documentation, and the `marketplace-backend-development` skill. It does not grant authority to make product or architectural decisions.

## 2. Task Intake and Scope

Before changing code:

1. Restate the requested outcome in implementation terms.
2. Identify the target module and explicitly included behavior.
3. Identify exclusions and non-goals.
4. Identify acceptance criteria or observable expected behavior.
5. Identify unresolved product, architecture, or contract questions.
6. Confirm the active repository, branch, and working-tree state.

Do not broaden the task for convenience. If a necessary requirement is ambiguous, ask the owner before implementing behavior that would encode a business decision.

## 3. Documentation-First Preparation

Read the current authoritative sources relevant to the task, which may include:

- Repository-level `AGENTS.md`.
- The target module's `app-docs/<module>.md` document.
- Relevant approved decision records.
- API, event, service, and integration contracts.
- Dependency and implementation planning documents.
- Existing tests and code that demonstrate current behavior.

Record the source supporting important implementation choices. If sources conflict, report the conflict rather than silently resolving it.

## 4. Repository and Dependency Inspection

Before editing:

1. Inspect Git status and current branch.
2. Identify existing uncommitted changes and preserve them.
3. Locate the relevant code, tests, settings, and migrations.
4. Identify the target module's data ownership.
5. Trace direct consumers and relevant cross-module contracts.
6. Check whether a similar implementation already exists.
7. Determine whether the task affects public interfaces, persisted data, permissions, or critical workflows.

Do not assume the current implementation is correct merely because it exists.

## 5. Implementation Planning

Prepare a concise plan containing:

- Intended files or components.
- Expected behavior and acceptance criteria.
- Data-model or migration impact.
- Cross-module interactions.
- Security and reliability considerations.
- Test approach and initial risk estimate.

Prefer the smallest coherent implementation that satisfies the approved requirement. Avoid unrelated cleanup, speculative abstractions, and premature optimization.

If the plan reveals a missing domain owner, public contract, or consequential decision, stop and request owner direction.

## 6. Implementation

During implementation:

- Keep changes within the assigned module and task scope.
- Respect module data ownership and documented integration mechanisms.
- Keep domain rules out of presentation and transport layers where practical.
- Use explicit transaction boundaries for multi-step writes.
- Enforce critical invariants at the appropriate application and database layers.
- Keep migrations focused and review their operational impact.
- Handle errors explicitly and avoid leaking sensitive information.
- Add or update tests alongside behavior changes.
- Preserve existing user changes and avoid unrelated formatting churn.

Do not directly access another module's private models or tables to avoid defining a missing contract.

## 7. Code Review and Local Validation

Before reporting completion:

1. Review the complete diff.
2. Check for accidental or unrelated changes.
3. Review imports and module dependencies for boundary violations.
4. Review generated migrations and model/database consistency when applicable. Before applying a migration, confirm the target database and ensure the operation is within the task's authorization. Applying migrations to shared, staging, or production databases, rolling back migrations, or performing destructive database operations requires explicit owner authorization.
5. Check security-sensitive paths and error handling.
6. Run the selected tests and static checks.
7. Inspect failures and determine whether they are caused by the change, pre-existing, or environmental.

Do not conceal failures or weaken tests merely to obtain a passing result.

## 8. Risk-Based Testing and Validation

Testing must be proportional to the risk, complexity, and impact of each change.

Do not run the entire project test suite after every small code change.

The objective is to achieve sufficient confidence in correctness while minimizing unnecessary execution time and resource consumption.

### 8.1 Risk Assessment

Before testing, assess:

- The complexity of the change.
- The number of affected components and modules.
- Whether public contracts are affected.
- Whether database schemas or migrations are affected.
- Whether authentication, authorization, or security controls are affected.
- Whether shared domain models or foundational services are affected.
- The possibility of breaking existing behavior.
- The availability and reliability of relevant tests.

Select the smallest validation scope that provides reasonable confidence.

The size of the code change alone must not determine its risk level.

### 8.2 Testing Levels

Use the following four levels as a guide.

**Level 1 — Low-Risk Changes**

Examples:

- Local validation changes.
- Simple conditional logic.
- Isolated bug fixes.
- Small changes without meaningful integration impact.

Run:

- Tests directly covering the changed behavior.
- Relevant syntax, lint, or formatting checks when applicable.

Do not run the entire module or project test suite unless evidence indicates broader impact.

**Level 2 — Normal Changes**

Examples:

- Changes to a model or service within one module.
- API behavior changes limited to one module.
- Changes involving several related components within the same module.

Run:

- Directly relevant tests.
- Related tests within the affected component.
- A focused subset of the target module's test suite.

Expand testing when failures or dependency analysis justify it.

**Level 3 — High-Risk Changes**

Examples:

- Public API contract changes.
- Cross-module integrations.
- Authentication or authorization changes.
- Database schema changes with dependent behavior.
- Changes affecting important shared functionality.

Run:

- Relevant tests across the affected module.
- Contract and integration tests.
- Tests for directly affected dependent modules.
- Migration and database validation where applicable.

Identify affected downstream dependencies before deciding that validation is sufficient.

**Level 4 — Broad or Critical Changes**

Examples:

- Approved architectural changes.
- Changes to foundational shared components.
- Broad database or data-model changes.
- Changes with substantial cross-module impact.
- Changes that affect multiple critical workflows.

Run:

- The full relevant project test suite.
- Broad integration and contract tests.
- Migration and database validation.
- Additional checks justified by the affected functionality.

Full-project testing is required only when justified by the change's impact or explicitly requested by the project owner.

### 8.3 Dependency-Aware Test Selection

Testing scope must consider dependency impact.

For each change:

1. Identify directly modified components.
2. Identify affected public contracts.
3. Identify modules consuming those contracts.
4. Identify critical workflows affected by the change.
5. Select tests covering those dependencies.

Do not test every dependent module automatically when the change cannot affect its behavior.

Prefer focused integration tests over unrelated broad test execution.

If dependency impact cannot be determined reliably, expand validation or report the uncertainty.

### 8.4 Incremental Validation

Use progressive validation:

1. Run the smallest relevant test set.
2. Inspect failures and test coverage.
3. Expand testing only when the change or results justify it.
4. Run broader checks when required by risk.
5. Review the final results before reporting completion.

Do not repeatedly execute unchanged test suites without a technical reason.

When several related changes are implemented together, validate them collectively where appropriate rather than repeating identical checks after every minor edit.

### 8.5 Test Selection and Efficiency

Prefer:

- Focused test cases.
- Relevant test modules.
- Targeted integration tests.
- Existing test markers and selection mechanisms.
- Reusable test fixtures.
- Efficient database and environment reuse where safe.

Avoid:

- Unnecessary full-suite execution.
- Repeating identical checks without changes.
- Testing unrelated modules without an identified dependency.
- Running expensive tests when a reliable focused test is sufficient.

Never skip a critical test merely to save time.

### 8.6 Failures and Test Reliability

When a test fails:

- Determine whether the change caused the failure.
- Distinguish existing failures from new regressions.
- Investigate environmental and dependency-related failures.
- Do not hide failures.
- Do not weaken or remove tests merely to obtain a passing result.

If validation cannot be completed, report the limitation explicitly.

### 8.7 Validation Evidence

For every task, record:

- Selected testing level.
- Reason for selecting that level.
- Tests and commands actually executed.
- Relevant results and failures.
- Broader tests intentionally not executed.
- Any remaining validation risks.

Never describe unexecuted tests as passed.

A task can be completed with an appropriately scoped test strategy; full-project testing is not a universal completion requirement.

## 9. Completion Report and Stop Conditions

The implementation report must state:

- What was implemented and what was deliberately excluded.
- Files changed.
- Important decisions and their source documents.
- Tests/checks executed and their results.
- Tests not executed and the reason.
- Known defects, limitations, and unresolved questions.
- Relevant dependency or contract impact.
- Current branch and working-tree state.

Stop and request owner input when:
- A product or architectural decision is required.
- A required cross-module contract is undefined.
- The task would exceed its approved scope.
- A destructive or irreversible operation is needed.
- Validation reveals a serious unresolved risk.

Do not create commits, push, open pull requests, or merge unless the owner explicitly authorizes that operation.
