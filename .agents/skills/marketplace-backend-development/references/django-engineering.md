# Django Engineering Standards

> Status: Working draft v0.1 — pending project-owner review.
>
> Purpose: Define practical engineering standards for implementing Marketplace backend modules with Django. This document does not independently approve unresolved architecture or technology decisions.

## 1. Purpose and Scope

This document establishes implementation standards for:

- Django application structure.
- Models and database interaction.
- ORM usage and query efficiency.
- Transactions and data consistency.
- Validation and business rules.
- Application services.
- API implementation.
- Background processing.
- Configuration and environment management.
- Error handling and logging.
- Python typing and code quality.

These standards apply to backend implementation tasks performed by Codex.

The approved architecture and module documentation remain authoritative. This document must not override them.

## 2. General Engineering Principles

Codex must:

1. Prefer readable, maintainable, explicit code.
2. Follow the established project structure and conventions.
3. Keep domain logic within its owning module.
4. Avoid unnecessary abstractions and premature optimization.
5. Avoid introducing dependencies without a clear requirement.
6. Prefer Django's established capabilities when they satisfy the requirement.
7. Keep implementation changes limited to the authorized task scope.
8. Avoid introducing new architectural patterns without justification and approval.

Code must be understandable by another developer without requiring knowledge of hidden assumptions.

## 3. Django Project and Application Structure

The project documentation describes a target structure based on:

- `config/`
- `core/`
- `apps/`
- `manage.py`

Codex must follow the latest authoritative project structure documentation when implementing this layout.

### 3.1 Django Applications

Each domain module should be represented by an appropriately scoped Django application according to the approved module architecture.

Rules:

- An application must have a clear domain responsibility.
- Application boundaries must respect module ownership.
- Applications must not become arbitrary collections of unrelated functionality.
- A module's internal implementation must not be exposed as an informal public API.
- Shared code must not become a place for unrelated domain logic.

### 3.2 Core and Common

`core` and the domain module `common` are distinct concepts.

Codex must not:

- Treat `core` as an alternative name for `common`.
- Move domain responsibilities into `core` merely because multiple modules use them.
- Use `common` as a dumping ground for shared utilities or business logic.

Their detailed responsibilities must follow the approved project documentation.

### 3.3 Application Initialization

Application initialization must remain explicit and predictable.

Avoid placing business operations, database mutations, or cross-module workflows in application startup code.

Django application configuration should be used for framework-level initialization where appropriate, not as a hidden business workflow mechanism.

## 4. Models and Database Design

### 4.1 Model Ownership

Each module owns its own domain models and persisted data.

Rules:

- Models must represent concepts belonging to the owning module.
- Model methods must not silently take responsibility for another module's domain.
- Cross-module relationships must respect documented ownership and integration contracts.
- Do not introduce shared ownership of domain tables.

### 4.2 Model Design

Models should:

- Express relevant data constraints.
- Use appropriate field types.
- Define explicit relationships.
- Include database constraints where they protect important invariants.
- Avoid unnecessary duplication of persisted information.
- Have clear and consistent naming.

Do not put every business operation into model methods.

Model design must distinguish between data representation, domain behavior, and application workflow coordination.

### 4.3 Database Constraints

Use database-level constraints when an invariant must remain valid regardless of which application path writes the data.

Examples include:

- Uniqueness requirements.
- Required relationships.
- Valid numeric ranges.
- Conditional uniqueness where supported and appropriate.

Application validation does not replace database constraints when concurrent operations could violate an invariant.

### 4.4 Migrations

Migrations must remain owned by the application that owns the affected models.

Rules:

1. Do not edit another module's migrations as a shortcut.
2. Review generated migrations before accepting them.
3. Check for unintended schema changes.
4. Avoid unrelated schema modifications in a task.
5. Consider existing data and deployment impact.
6. Never assume a migration is safe merely because Django generated it.

Distinguish the following operations and their authorization:

- Generating migration files for an approved model change is part of implementation when it is within the assigned task scope. Review the generated files before reporting completion.
- Applying migrations to an isolated local development or test database may be performed when required by the task and when the target database is confirmed to be disposable or dedicated to that work.
- Applying migrations to shared, staging, or production databases requires explicit owner authorization and must follow the approved deployment process.
- Rolling back migrations, dropping or recreating databases, deleting data, and other destructive or difficult-to-reverse database operations require explicit owner authorization, even in a development environment.

Never assume the database target is safe to modify. Confirm the target and preserve unrelated data before running database-changing commands.

## 5. ORM and Query Engineering

### 5.1 Query Discipline

Use Django ORM in a clear and maintainable manner.

Codex should:

- Avoid unnecessary database queries.
- Detect and prevent N+1 query patterns.
- Use `select_related()` for appropriate single-valued relationships.
- Use `prefetch_related()` for appropriate multi-valued relationships.
- Use `only()` and `defer()` only when there is a demonstrated benefit.
- Use aggregation and database-side operations where they improve correctness or efficiency.
- Avoid loading large datasets into memory unnecessarily.

### 5.2 Query Boundaries

ORM queries must respect module ownership.

Direct ORM access to another module's private models or tables is not an acceptable replacement for an integration contract.

### 5.3 Raw SQL

Raw SQL may be considered when Django ORM cannot reasonably express a required operation or when a measured performance requirement justifies it.

If used:

- Keep the SQL explicit and reviewable.
- Use parameterized queries.
- Never interpolate untrusted values into SQL strings.
- Explain why ORM is insufficient.
- Preserve database portability where reasonably possible.
- Test the query against the project's actual database engine.

Raw SQL must not bypass module boundaries.

## 6. Transactions and Data Consistency

### 6.1 Transaction Management

Use Django transaction management deliberately.

Rules:

- Keep transaction boundaries clear.
- Use `transaction.atomic()` when multiple database operations must succeed or fail together.
- Avoid unnecessarily long-running transactions.
- Avoid external network calls while holding database locks or open transactions.
- Handle expected integrity and concurrency failures explicitly.

### 6.2 Concurrency

Codex must consider concurrent requests when implementing operations that modify shared state.

Depending on the use case, relevant mechanisms may include:

- Database constraints.
- Atomic database updates.
- Row-level locking.
- Idempotency controls.
- Explicit state-transition validation.

Do not assume that application-level checks alone prevent race conditions.

### 6.3 Cross-Module Consistency

A transaction must not be used as an excuse to bypass module ownership.

Cross-module workflows must use approved integration contracts and explicitly consider failure handling and consistency.

Do not introduce distributed transactions or new synchronization mechanisms without an approved requirement.

## 7. Validation and Business Rules

Validation must occur at the appropriate boundaries.

Distinguish between:

- Input and request validation.
- Domain invariant validation.
- Database integrity constraints.
- Authorization and permission checks.

Rules:

1. Validate untrusted input at system boundaries.
2. Keep domain invariants within their owning module.
3. Do not duplicate another module's validation rules.
4. Do not rely exclusively on frontend validation.
5. Do not rely exclusively on model forms or serializers to enforce domain invariants.
6. Return meaningful and consistent validation errors.
7. Do not expose internal implementation details in client-facing errors.

A validation rule must have a clear owner.

## 8. Application Services and Business Workflows

Application services may coordinate operations within a module and invoke documented capabilities of other modules.

Rules:

- Keep application workflows explicit.
- Separate workflow coordination from domain invariants.
- Keep business rules in their owning domain.
- Avoid oversized service classes with unrelated responsibilities.
- Avoid service functions that simply wrap every model operation without adding meaningful application behavior.
- Do not create generic service layers that obscure ownership.

A service must not become a mechanism for bypassing module boundaries.

The precise internal layering and naming conventions remain subject to the approved project structure.

## 9. API Engineering

API implementation must follow the project's approved API and Composition layer design.

General rules:

- Keep transport concerns separate from domain ownership.
- Validate incoming request data.
- Enforce authentication and authorization at the appropriate boundaries.
- Use consistent response and error structures.
- Avoid exposing internal model structures as an accidental public API.
- Avoid embedding complex business workflows directly in views or endpoint handlers.
- Apply pagination to endpoints that may return large collections.
- Avoid returning unnecessary sensitive or internal data.

### 9.1 Serializers and Request Schemas

Serializers or equivalent request/response schemas should handle transport-level representation and validation.

They must not become the owner of domain rules.

### 9.2 API Versioning and Compatibility

API versioning strategy and compatibility policy must follow the project's approved API documentation.

Codex must not independently introduce a versioning scheme or break an established contract.

## 10. Background Processing

Long-running or asynchronous operations should use the approved Background Task mechanism.

Rules:

- Assign each task to a clearly identified owning module.
- Keep task inputs explicit and serializable.
- Make retryable operations safe against duplicate execution.
- Define meaningful failure behavior.
- Avoid hidden dependencies on process-local state.
- Ensure task execution respects module contracts.
- Do not use background tasks to conceal missing architectural decisions.

The task execution technology and queue infrastructure must follow separately approved project decisions.

## 11. Configuration and Environment Management

Configuration must be explicit and environment-aware.

Rules:

- Do not hardcode secrets, passwords, tokens, or private credentials.
- Keep environment-specific configuration outside committed source code.
- Do not commit local `.env` files containing secrets.
- Validate required configuration during application startup where appropriate.
- Use clear separation between development, testing, staging, and production settings.
- Do not silently substitute insecure defaults for missing production configuration.

Codex must not expose environment variables or credentials in logs, reports, commits, or generated documentation.

## 12. Error Handling and Logging

### 12.1 Error Handling

Rules:

- Handle expected errors explicitly.
- Do not silently suppress unexpected exceptions.
- Avoid broad exception handling that hides defects.
- Preserve useful diagnostic information internally.
- Return safe and meaningful errors to API clients.
- Do not expose stack traces, secrets, or internal infrastructure details to users.

### 12.2 Logging

Logs should support debugging and operational investigation.

Rules:

- Use appropriate log levels.
- Include relevant context for important failures.
- Avoid logging passwords, OTPs, access tokens, secrets, or unnecessary personal data.
- Avoid excessive logging inside high-frequency operations.
- Do not use logging as a replacement for proper error handling or audit records.

Security-sensitive and business-critical audit events must follow the dedicated Audit module contract.

## 13. Python Typing and Code Quality

Codex should use Python typing where it improves clarity and reliability.

Expectations:

- Add type annotations to public interfaces and important service boundaries.
- Use meaningful names.
- Keep functions focused.
- Avoid unnecessary complexity and deeply nested logic.
- Remove unused imports and dead code introduced by the task.
- Follow established formatting and linting conventions.
- Avoid suppressing type or lint errors without a documented reason.

Do not introduce a new formatter, linter, or static-analysis tool without checking the project's existing tooling and obtaining approval when it changes project standards.

## 14. Security-Sensitive Engineering

Security must be considered throughout backend implementation.

At minimum:

- Enforce authorization on protected operations.
- Never trust client-supplied ownership or role information.
- Prevent insecure direct object access.
- Protect secrets and credentials.
- Use safe query construction.
- Apply appropriate rate limiting and abuse controls where required.
- Avoid leaking personal or sensitive information.
- Consider replay, duplicate requests, and concurrency for sensitive operations.

Detailed security and reliability requirements belong in `security-and-reliability.md`.

## 15. Testing Expectations

Django engineering changes must be tested at the relevant level.

Depending on the risk and impact, tests may include:

- Model and constraint tests.
- Service and workflow tests.
- ORM query behavior tests.
- Transaction and concurrency tests.
- API and serializer tests.
- Permission and authorization tests.
- Migration validation.
- Integration tests across module boundaries.

Use the Risk-Based Testing policy in `implementation-workflow.md`.

Do not run the entire project test suite automatically after every small change.

Do not report tests as passed unless they were actually executed and their results were checked.

## 16. Unresolved Engineering Standards

The following details must not be treated as formally approved solely because they are present in the current development environment or appear in an implementation proposal:

- Official Python and Django version policy.
- Exact Django application package layout.
- Internal module layering and naming conventions.
- Approved API framework and API schema conventions.
- Background task and queue technology.
- Formatter, linter, and static type-checking tools.
- Database migration and deployment policy.
- Standard error response format.
- API versioning and compatibility policy.

Codex must consult authoritative project documentation and report missing decisions rather than silently selecting consequential standards.

## 17. Implementation Checklist

Before completing a Django backend task, verify:

- [ ] The implementation follows the approved project structure.
- [ ] Every domain responsibility remains with its owning module.
- [ ] Model changes are limited to the authorized scope.
- [ ] Database constraints protect relevant invariants.
- [ ] ORM queries avoid unnecessary database work.
- [ ] Transactions and concurrency risks have been considered.
- [ ] Validation is implemented at the correct boundaries.
- [ ] Application services do not absorb domain ownership.
- [ ] API and background workflows follow approved contracts.
- [ ] Secrets and sensitive information are protected.
- [ ] Error handling and logging are appropriate.
- [ ] Relevant tests have been executed according to risk.
- [ ] Unresolved technical decisions have been reported.

## 18. Authority and Change Control

This document defines engineering guidance. It does not independently approve new product, architecture, infrastructure, or technology decisions.

If an implementation requires a standard that is not yet approved:

1. Identify the missing decision.
2. Explain why it is needed.
3. Present a technically justified proposal.
4. Describe its impact and alternatives.
5. Request owner approval when the decision is consequential.

The project owner remains the final decision-maker.

Codex must not convert an implementation preference into an approved project standard without authorization.
