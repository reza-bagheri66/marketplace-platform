# Module Boundaries and Integration Rules

> Status: Working draft v0.1 — approved by the project owner for inclusion in the backend development skill.
>
> This document translates approved Marketplace architecture principles into practical backend implementation rules. It does not introduce or approve new product or architectural decisions.

## 1. Purpose

This document defines how backend modules must preserve their responsibilities, data ownership, and integration boundaries.

Every implementation must respect these boundaries, even when bypassing them would appear simpler or faster.

The goal is to prevent:
- Cross-module data ownership violations.
- Direct coupling between internal implementations.
- Circular dependencies.
- Duplicated business rules.
- Uncontrolled changes to other modules.
- Architecture erosion during incremental development.

## 2. Architectural Foundation

The Marketplace Platform follows an approved Django Modular Monolith architecture.

The following principles are mandatory:

1. Each domain module owns its data and domain rules.
2. A module is responsible for maintaining the consistency of its own data.
3. Other modules must not directly modify its internal data.
4. Modules interact through explicit contracts.
5. Cross-module dependencies must be intentional, documented, and reviewable.
6. The system must remain modular without prematurely introducing microservices.

A Django application boundary represents a domain responsibility, not merely a folder or code organization preference.

## 3. Module Ownership

### 3.1 General Rule

Each module owns:
- Its domain models and persisted data.
- Its business invariants.
- Its validation rules.
- Its domain services.
- Its internal workflows.
- Its data lifecycle and state transitions.

A consuming module may request an operation or information from another module, but must not take ownership of the underlying rules or records.

### 3.2 Important Approved Ownership Boundaries

The following distinctions must be preserved.

**Accounts**
- Owns base personal identity and account lifecycle.
- Owns authentication-related responsibilities and personal profile data.
- Owns the personal address book.
- Does not own organization membership or organization-level permissions.

**Organizations**
- Owns organizations, memberships, organizational roles, and organizational permissions.
- Other modules must not independently implement or maintain organization membership rules.

**Verification**
- Owns verification workflows, document review, and qualification assessment.
- Accounts and other modules must not duplicate verification decision logic.

**Payments**
- Owns platform payment transactions, refunds, and payment-provider reconciliation.
- Does not own settlement obligations or the platform's general ledger.

**Settlements**
- Owns settlement obligations, allocations, balances, and discrepancies.
- Does not become the owner of payment-provider transactions or the platform general ledger.

**Platform Accounting**
- Owns the platform company's accounting records and general ledger.
- Does not become a seller's private accounting system.

**POS**
- Owns point-of-sale operational responsibilities.
- Does not become the owner of Inventory domain rules.

**Inventory**
- Owns inventory-related records and business rules.
- Does not become the owner of POS operational workflows.

**Catalog**
- Owns the central marketplace product reference data.
- Store-specific product availability and operational inventory must not be confused with central Catalog ownership.

**Geo**
- Provides geographic capabilities and related domain services.
- Other modules should use its documented interfaces rather than independently duplicating geographic rules.

### 3.3 Additional Ownership Separations

- Seller promotions and platform promotions have separate ownership.
- An Offer must not be treated as an in-store POS sale.
- POS and Inventory remain distinct domain modules even when they are delivered together as a Business Management Suite.
- `marketplace` is a product and UX concept, not automatically a Django application.
- `core` and `common` are distinct concepts and must not be treated as interchangeable.

These ownership rules must be checked against current authoritative module documentation before implementing a specific workflow.

## 4. Allowed Integration Mechanisms

Cross-module communication must use documented and explicit integration mechanisms.

The approved architectural mechanisms are:

### 4.1 Service Interface

Use a Service Interface when a module needs to request a capability or operation from another module.

Rules:
- The owning module exposes the operation.
- The consumer uses the documented interface.
- Domain validation remains inside the owning module.
- The consumer must not reproduce the owner's business rules.
- Interfaces should expose business capabilities, not internal implementation details.

Use this approach when the consumer needs an explicit response or an operation that must be completed as part of its workflow.

### 4.2 Domain Event

Use Domain Events when a module needs to announce that an important domain event has occurred.

Rules:
- The event originates from the module that owns the relevant domain state.
- Events must have explicit names and documented payloads.
- Consumers must not modify the producer's internal data.
- Event handling must account for retries and duplicate delivery.
- Consumers should tolerate asynchronous processing and eventual consistency where appropriate.

Do not use events merely to hide an undefined synchronous contract.

### 4.3 Background Task

Use Background Tasks for work that should be executed asynchronously.

Rules:
- The task must have a clearly identified owning module.
- The task must invoke the owning module's application or domain capabilities.
- Important operations must be safe against retries.
- Failures and retry behavior must be observable.
- Background execution must not become an alternative route for bypassing module boundaries.

### 4.4 Choosing the Mechanism

Choose the mechanism according to the actual workflow.

Do not introduce all three mechanisms into every integration.

A synchronous operation, a domain notification, and deferred processing are different requirements and must not be treated as interchangeable.

## 5. Prohibited Integration Patterns

Unless explicitly approved and documented, Codex must not:

1. Directly modify another module's internal models or database tables.
2. Implement another module's business rules locally.
3. Import private implementation details from another module.
4. Create circular module dependencies.
5. Use shared database tables to bypass ownership boundaries.
6. Access another module's data through undocumented ORM queries.
7. Duplicate domain state merely to avoid defining an integration contract.
8. Introduce generic shared services that gradually absorb multiple modules' responsibilities.
9. Use signals or hidden callbacks as undocumented substitutes for explicit domain contracts.
10. Make one module responsible for another module's migrations or data lifecycle.

A technical shortcut is not sufficient justification for violating an ownership boundary.

## 6. API and Application Composition

The project has approved the Composition/API layer principle.

This layer may coordinate capabilities from multiple domain modules to serve application workflows and API responses.

Rules:
- It may coordinate calls to multiple modules.
- It must not become the owner of domain data.
- It must not absorb business invariants belonging to domain modules.
- It must not bypass module contracts.
- It should keep transport and response composition concerns separate from domain ownership.

The final executable structure, package layout, and detailed responsibilities of this layer remain subject to the relevant approved design documentation.

Do not independently invent a new Django application or infrastructure structure for it.

## 7. Data Ownership and Read Access

Data ownership applies to both writes and business-rule interpretation.

A consuming module must not assume that read access grants ownership.

For cross-module reads:
- Prefer documented query or service interfaces.
- Use explicitly approved read models or projections when defined.
- Avoid relying on another module's internal schema.
- Do not use direct ORM access as a substitute for an undocumented public contract.

For cross-module writes:
- The owning module must perform and validate the operation.
- The consumer must not directly update the owner's records.
- Multi-module workflows must have explicit consistency and failure-handling behavior.

Do not introduce distributed transactions or new data synchronization mechanisms without an approved requirement.

## 8. Dependency Management

Every cross-module dependency must have a clear reason.

Before introducing a dependency:

1. Identify the consuming module.
2. Identify the owning module.
3. Identify the required capability or information.
4. Check whether a documented contract already exists.
5. Check whether the dependency creates a cycle.
6. Check whether the dependency is consistent with the approved dependency documentation.
7. Identify the testing implications.

Do not infer that a dependency is approved merely because two modules need to communicate.

The final dependency graph and unresolved audit findings remain subject to their authoritative project records.

## 9. Handling Missing or Unresolved Contracts

If a required integration contract is missing:

1. Identify the domain owner.
2. Explain the required interaction.
3. Identify the information or operation needed.
4. Propose a minimal contract if appropriate.
5. Explain the consequences and alternatives.
6. Ask for owner approval when the proposal affects architecture, product behavior, or a consequential public contract.

Do not implement an undocumented direct dependency as a temporary shortcut.

Known unresolved topics must remain unresolved until supported by evidence and an explicit decision.

Examples include:
- POS and Store Promotion dependency details.
- Settlement integrations with discount-related modules.
- Notifications integrations with Catalog and Inventory.
- Inventory synchronization strategy.
- Stock reservation ownership, timing, and triggering conditions.

Do not silently convert these topics into approved contracts.

## 10. Testing Boundary Compliance

Cross-module changes must be tested at the relevant boundaries.

Depending on risk and impact, validation may include:
- Unit tests within the owning module.
- Service Interface contract tests.
- Domain Event payload and consumer tests.
- Background Task retry and idempotency tests.
- Integration tests covering affected modules.
- Tests verifying that module ownership is preserved.

Use the Risk-Based Testing policy in `implementation-workflow.md`; use `testing-and-validation.md` for testing layers and technical validation practices.

Do not automatically run every module's tests for every integration change.

## 11. Implementation Checklist

Before completing a backend task, verify:

- [ ] Every modified domain concept has an identified owner.
- [ ] No module has taken ownership of another module's data.
- [ ] Cross-module interactions use documented contracts.
- [ ] No undocumented direct ORM coupling has been introduced.
- [ ] No circular dependency has been created.
- [ ] Business rules remain in their owning modules.
- [ ] API/Application Composition has not absorbed domain ownership.
- [ ] Unresolved contracts have not been treated as approved.
- [ ] Relevant boundary and integration tests have been considered.
- [ ] Any required owner decision has been reported.

## 12. Authority and Change Control

This document explains existing approved architectural principles and does not independently approve new decisions.

If implementation evidence suggests that an existing boundary is insufficient:
- Report the evidence.
- Explain the impact.
- Present a minimal proposal.
- Request owner approval.

Only the project owner may approve consequential architectural changes.

Do not modify approved architecture decisions through implementation code or documentation shortcuts.
