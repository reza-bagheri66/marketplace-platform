# Testing and Validation

**Status:** Draft  
**Version:** 0.2

## 1. Purpose and Scope

This document defines the testing and validation standards for backend development in the Marketplace Platform.

It describes:
- Testing principles and test layers.
- Module boundary and dependency validation.
- Database and migration testing.
- API, authentication, and authorization testing.
- Test data, isolation, and external dependency handling.
- Static validation and test quality.
- Failure investigation and evidence-based reporting.

This document does not independently define testing intensity or risk levels.

## 2. Authority and Related Documents

The following sources have distinct responsibilities:

- Approved Marketplace architecture documents and decisions define expected system behavior and module ownership.
- `implementation-workflow.md` defines task execution workflow, risk assessment, and the required testing intensity.
- This document defines technical testing and validation practices.
- Module-specific documentation defines module contracts, business rules, and expected behavior.

In case of conflict, approved architecture decisions and explicit owner-approved requirements take precedence.

## 3. General Testing Principles

- Tests must verify observable behavior and documented requirements.
- Tests must respect module ownership and architectural boundaries.
- Tests must be deterministic, isolated, and repeatable.
- Tests must not depend on execution order or unrelated external services.
- Tests must cover relevant success paths, failure paths, and important edge cases.
- Tests must not encode undocumented assumptions as approved business rules.
- A passing test suite does not automatically prove architectural correctness.
- Tests must not be weakened or removed merely to make an implementation pass.

## 4. Testing Layers

Use the following testing layers where relevant:

### 4.1 Unit Tests
Verify small units of behavior in isolation, including domain rules, validation, calculations, and utilities.

### 4.2 Module Tests
Verify the behavior of a module through its public interfaces and owned functionality.

### 4.3 Contract Tests
Verify that interactions between modules comply with documented service interfaces, event contracts, and other approved integration agreements.

### 4.4 Integration Tests
Verify interactions between multiple components, including database operations, module collaboration, and external adapters where applicable.

### 4.5 End-to-End Tests
Verify complete user or system workflows across relevant layers. Use them for important workflows where lower-level tests alone are insufficient.

Do not introduce unnecessary test layers or duplicate the same assertion at every layer.

## 5. Module Boundary and Dependency Validation

Tests and validation must help detect violations of the Modular Monolith architecture.

- A module must not directly manipulate another module's owned data.
- Cross-module interactions must use approved integration mechanisms.
- Tests must verify public interfaces rather than relying on another module's internal implementation.
- Cross-module imports must comply with documented dependency rules.
- Domain logic must remain within its owning module.
- Integration tests must verify important interactions without making internal implementation details public contracts.

Where dependency rules or contracts are unresolved, report the uncertainty rather than inventing a permanent rule.

## 6. Database and Migration Testing

Database-related validation must cover relevant behavior, including:

- Model constraints and field validation.
- Unique and conditional constraints.
- Foreign-key and deletion behavior.
- Indexes where they affect required behavior.
- Transaction boundaries and rollback behavior.
- Data integrity across relevant operations.
- Migration correctness and compatibility with the current schema.

Migration validation must include:
- Checking that migrations are generated from intended model changes.
- Checking migration consistency and ordering.
- Applying migrations against a clean test database where appropriate.
- Verifying migration behavior against an existing database when the change requires it.
- Checking data migrations for correctness and safe handling of existing records.

Never assume that a successful migration generation proves migration correctness.

## 7. Transactions and Concurrency Testing

Where relevant, test:

- Atomicity of multi-step operations.
- Rollback behavior after failures.
- Prevention of partial or inconsistent state.
- Concurrent updates to shared records.
- Duplicate request handling.
- Idempotency of operations that may be retried.
- Race conditions involving inventory, orders, payments, or other shared resources.

Concurrency guarantees must be based on documented requirements and actual implementation behavior.

Do not claim concurrency safety without appropriate validation.

## 8. API Testing

API tests should verify relevant aspects of the exposed contract:

- Request validation and response structure.
- Correct status codes and error responses.
- Authentication requirements.
- Authorization and access restrictions.
- Pagination, filtering, and sorting where applicable.
- Handling of invalid, missing, and unexpected input.
- Protection against unauthorized data exposure.
- Compatibility with documented API contracts.

Tests must not treat undocumented response details as stable API guarantees.

## 9. Authentication and Authorization Testing

Authentication and authorization tests must verify:

- Unauthenticated access restrictions.
- Valid and invalid credential handling.
- Account and session lifecycle behavior.
- Permission enforcement.
- Access isolation between users and organizations.
- Protection against privilege escalation.
- Correct handling of revoked, expired, or invalid credentials.
- Prevention of insecure direct object access.

Authentication and authorization must be tested at the relevant service and API boundaries.

## 10. Test Data, Fixtures, and Isolation

- Test data must be explicit and understandable.
- Tests must create only the data they require.
- Tests must not depend on production data.
- Tests must clean up or isolate their changes.
- Shared fixtures must not introduce hidden coupling.
- Tests must remain repeatable regardless of execution order.
- Sensitive information must not be placed in test fixtures or logs.
- Test data must respect actual model constraints and documented business rules.

Prefer small, purpose-specific fixtures over large shared datasets.

## 11. Mocking and External Dependencies

Mocking may be used for external services and dependencies when direct integration is unnecessary or impractical.

- Mock only the boundary that needs isolation.
- Do not mock the behavior being tested.
- Do not use mocks to conceal integration failures.
- Keep mock behavior consistent with documented contracts.
- Test important adapter behavior separately from mocked business logic.
- Clearly identify tests that require external services or special environments.

External integrations must have appropriate contract or integration validation where feasible.

## 12. Test Quality and Reliability

Tests must be:

- Deterministic.
- Readable and maintainable.
- Focused on one meaningful behavior.
- Independent from unrelated tests.
- Explicit about their setup and expected outcomes.
- Resistant to unnecessary implementation changes.

Avoid:
- Arbitrary sleeps and timing assumptions.
- Excessive mocking.
- Assertions against private implementation details.
- Tests that pass without meaningful assertions.
- Broad exception assertions that hide unexpected failures.
- Flaky tests being silently ignored.

Known flaky tests must be reported and investigated.

## 13. Static and Non-Test Validation

Depending on the change, validation may include:

- Python syntax and import checks.
- Django system checks.
- Linting and formatting checks.
- Type checking where configured.
- Dependency and configuration validation.
- Migration consistency checks.
- Security-related static checks.
- Documentation and code consistency checks.

Only tools that are actually configured or explicitly approved may be treated as project standards.

Do not invent mandatory tooling or claim a check was performed when it was not.

## 14. Test Execution and Scope Control

Testing scope and intensity must follow the risk-based policy in `implementation-workflow.md`.

This document does not redefine that policy.

For every task:
- Select relevant tests based on the task's impact and dependencies.
- Avoid running unrelated broad test suites without justification.
- Expand validation when a change affects shared contracts or dependent modules.
- Record checks that could not be executed and explain why.
- Do not interpret unexecuted tests as passed tests.

## 15. Failure Investigation and Regression Handling

When a test fails:

- Determine whether the failure is caused by the new change, an existing defect, an environment issue, or an unreliable test.
- Inspect the failure before changing implementation or test expectations.
- Do not remove or weaken a valid test to hide a regression.
- Add regression coverage when fixing a reproducible defect.
- Report unresolved failures and their impact.
- Distinguish newly introduced failures from known pre-existing failures where evidence permits.

A test failure must not be dismissed without investigation.

## 16. Test Reporting and Evidence

Every implementation task must provide an evidence-based validation report.

The report must include:

- Tests and checks executed.
- Commands or relevant test targets used.
- Results and failure summaries.
- Tests and checks not executed.
- Reasons for skipped or blocked validation.
- Known limitations and unresolved failures.
- Any relevant migration or environment validation.

Reports must distinguish clearly between:
- Passed.
- Failed.
- Blocked.
- Skipped.
- Not run.

Never report a test as passed without actually executing it and observing a successful result.

## 17. Completion Criteria

Testing and validation are considered complete for a task when:

- Relevant requirements have corresponding validation.
- Required tests have been executed according to `implementation-workflow.md`.
- Failures have been investigated and reported.
- Relevant architectural boundaries have been checked.
- Database and migration implications have been validated where applicable.
- Remaining limitations and unexecuted checks are disclosed.
- The final report is supported by execution evidence.

Completion of testing does not grant permission to commit, push, create a PR, or merge.

## 18. Unresolved Testing Standards

The following standards must not be treated as finalized unless explicitly approved:

- Project-wide test framework conventions beyond the currently configured stack.
- Mandatory linting, formatting, and type-checking tools.
- Coverage thresholds.
- Performance and load-testing thresholds.
- CI test execution requirements.
- Test environment and database provisioning standards.
- Contract-testing framework and automation strategy.

Codex must follow existing configuration and approved decisions, and report gaps instead of independently establishing project-wide standards.

## 19. Change Control

Changes to this document must:

- Preserve consistency with approved architecture decisions.
- Avoid duplicating policies maintained in `implementation-workflow.md`.
- Clearly distinguish approved standards from proposals.
- Be limited to the authorized task scope.
- Follow the project's branch and GitHub change-control rules.

Codex must not independently convert unresolved proposals into approved project standards.
