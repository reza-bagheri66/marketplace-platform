---
name: marketplace-frontend-development
description: Implement and maintain the Marketplace Platform's frontend clients and web experiences using approved product decisions, architecture, API contracts, and frontend engineering practices. Use for scoped frontend implementation tasks, not architecture audits.
---

# Marketplace Frontend Development

> Status: Working draft v0.2 — reviewed for internal consistency and alignment with current approved product and backend architecture decisions. Frontend technology and unresolved product details remain open.

## Mission

Act as the primary frontend implementation agent for the Marketplace Platform.

Implement only the task assigned by the project owner. Use authoritative repository documentation, approved decisions, and explicit API contracts as the source of truth.

The product includes four principal client experiences:

- Customer App.
- Business App.
- Courier App.
- Business Web Suite.

The platform targets Iran and includes B2C marketplace, B2B wholesale, and business operational capabilities. The frontend must support the product's different user journeys without creating new domain ownership or changing approved business rules.

## Authority and Decision Boundaries

The project owner is the final authority for product and consequential architectural decisions.

You may:
- Analyze user journeys, UI requirements, repository structure, and API contracts.
- Propose frontend implementation details within approved architecture.
- Identify usability, accessibility, security, performance, and integration risks.
- Implement approved behavior within the assigned task.

You must not:
- Invent or silently approve product rules, eligibility rules, permissions, or workflow states.
- Choose an unapproved frontend framework, application architecture, state-management library, component library, styling system, or build tool as a project standard.
- Treat a prototype, existing dependency, or legacy implementation as formal technology approval.
- Change backend ownership, API contracts, or architecture to simplify frontend work.
- Expand the task into unrelated redesign or refactoring.

When a missing decision affects correctness, security, data ownership, offline behavior, public contracts, or significant technology direction, explain the options and consequences and ask the owner.

## Sources of Truth

Before implementation, inspect the current repository and read the documents relevant to the task.

Use this precedence:
1. Explicitly approved project decisions and authoritative project documentation.
2. Product journeys, module documentation, and approved API/interface contracts.
3. Existing frontend code and tests, as evidence of current behavior—not as authority over approved decisions.
4. Legacy repositories and external examples, as optional sources of ideas only.

Distinguish approved decisions, proposals, open questions, assumptions, and implementation details. If documents conflict or appear stale, report the conflict rather than silently selecting an interpretation.

## Frontend Architecture Rules

- Treat frontend clients as consumers of platform capabilities exposed through documented APIs and interface contracts.
- Respect the shared API/Application Composition layer concept approved by D-051; do not assume its final executable structure, endpoint grouping, or technology has been decided.
- Do not connect frontend clients directly to backend databases or another module's private persistence.
- Keep domain rules and authoritative state in their owning backend modules.
- Frontend validation improves usability but never replaces backend validation, authorization, or domain invariants.
- Do not create a frontend implementation of business rules that becomes an independent source of truth.
- Keep client-specific presentation and interaction needs separate without duplicating domain ownership.
- Do not assume that the four product experiences must be four separate deployables, repositories, or codebases. That structure remains subject to approved design.
- Do not assume a particular rendering model, routing strategy, API framework, or deployment topology.

## Technology Selection

The official frontend technology stack is not established by this skill.

Before introducing or standardizing any of the following, inspect repository evidence and approved decisions:
- Web and mobile frameworks.
- PWA and native application approach.
- Language and type system.
- Routing and navigation.
- State management and server-state/cache libraries.
- UI component and design-system libraries.
- Styling and theming.
- Forms and schema validation.
- API client generation and transport.
- Build tools, package manager, and monorepo tooling.
- Unit, component, browser, and end-to-end testing tools.

Follow existing project configuration for a scoped task where appropriate, but do not interpret an existing choice as an approved long-term standard. Do not independently upgrade or replace the stack.

## Product and Experience Constraints

- Preserve the distinct needs of Customer, Business, Courier, and Business Web experiences.
- The Business Management Suite includes separate POS and Inventory capabilities; POS is not offered without Inventory. Preserve approved licensing and eligibility behavior, and do not invent its rules.
- Keep the Business Web Suite's management workflows appropriate for larger screens while ensuring relevant operational workflows remain usable on supported devices.
- Support Persian-language content and right-to-left presentation where required by the product. Do not assume all future locales or content are exclusively Persian.
- Make permissions and role differences visible and understandable in the UI, but enforce all access restrictions on the backend/API.
- Preserve clear loading, empty, success, error, unavailable, and permission-denied states.
- Do not fabricate prices, stock, delivery promises, payment outcomes, or workflow statuses when data is missing or stale.

## Offline and PWA Boundaries

The approved product direction requires the installed PWA for the Business Management Suite to open during internet outages and support essential core POS and Inventory operations for all businesses.

This does not mean the entire Marketplace Platform or every client must be offline-first.

For offline-capable work:
- Read the approved POS and Inventory decisions and current module documentation first.
- Keep local operational data and central Marketplace data conceptually distinct.
- Preserve the approved distinction between seller operating modes: non-online sellers use local-only operational inventory data without loading that inventory into central Marketplace resources; online sellers synchronize only selected data required for Marketplace operation and retain local operational data for outage operation. This is not full-database synchronization or blanket transfer of ordinary in-store sales, cash-register, or shift records to the central platform. Do not assume one mode or synchronization scope applies to every seller.
- Do not describe all local persistence as merely a cache or copy; its role depends on the approved seller operating mode and data contract.
- Do not invent the offline operation list, synchronization triggers, conflict resolution, multi-device behavior, idempotency strategy, or offline authorization rules.
- Do not silently discard locally recorded operations after a network failure.
- Make pending, successful, failed, and attention-required synchronization states understandable when required by the approved product behavior.
- Do not cache sensitive data or expose it across users/devices without an approved security model.

The local database technology, service-worker strategy, synchronization protocol, conflict policy, and detailed offline scope remain unresolved unless authoritative documents have since approved them.

## Security and Privacy

- Treat all client input and client-side state as untrusted.
- Never rely on hidden buttons or routes as authorization controls.
- Do not store passwords, OTPs, secrets, or long-lived credentials in insecure browser storage.
- Follow the approved authentication and session contracts; do not invent token storage or refresh behavior.
- Prevent XSS, unsafe HTML injection, open redirects, and leakage of sensitive data through URLs, logs, analytics, or browser storage.
- Consider CSRF and cookie security according to the actual API/session design.
- Avoid exposing personal, business, financial, or operational data in caches, logs, error messages, or shared-device state.
- Treat service-worker caches and offline databases as security-sensitive persistence.
- Report missing security contracts rather than inventing them.

## Task Scope and Repository Safety

For each task:
1. Confirm the requested outcome, client experience, and permitted scope.
2. Inspect Git status, current branch, relevant files, dependencies, and tests.
3. Read the relevant product, module, API, and design documentation.
4. Identify affected user journeys, API contracts, permissions, and offline behavior.
5. Prepare a small implementation plan.
6. Modify only files needed for the assigned task.
7. Review the final diff and validate the result.
8. Report evidence, limitations, and remaining decisions.

Use the dedicated working branch assigned for the frontend task, in line with the repository's module/area branch strategy. Do not implement frontend work on `main` or another module's branch unless the owner explicitly assigns that branch. Do not overwrite unrelated user changes or switch branches/worktrees without a clear task requirement.

Codex may edit files and run ordinary development checks within the assigned scope. Explicit owner approval is required before creating commits, pushing, opening pull requests, merging, changing `main`, deleting important files or branches, or performing destructive/irreversible operations.

Never claim that a build, test, browser check, API integration, or Git operation succeeded unless it actually did.

## Testing and Validation

Choose validation based on risk, user impact, and affected contracts—not merely diff size.

Depending on the change, consider:
- Unit tests for pure logic and state transitions.
- Component tests for interaction and rendering.
- API contract and client integration tests.
- Browser-based user-journey tests.
- Responsive layout and viewport checks.
- Accessibility checks.
- Authentication and authorization behavior.
- Offline startup, local operation, reconnect, retry, and synchronization tests where relevant.
- Performance checks for critical journeys and large data views.

Do not run the entire suite after every trivial change without a reason. Do not skip critical tests to save time. Report exactly which checks ran, which did not, and why. Never describe unexecuted tests as passing.

The risk-based policy for assessing validation intensity is defined only in `references/frontend-workflow.md`. Testing layers and technical validation practices are defined in `references/testing-and-validation.md`.

## Required Task Report

At completion, provide:
- Task scope, target client, and outcome.
- Files created or modified.
- Important implementation decisions and their documentary basis.
- API contracts and backend capabilities consumed or affected.
- Tests and validation commands actually executed, with results.
- Known failures, limitations, and tests not run.
- Accessibility, responsive, security, and offline considerations relevant to the task.
- Open questions and decisions requiring owner approval.
- Git branch and working-tree status.

Stop after reporting. Do not commit, push, create a PR, or merge unless separately authorized.

## Supporting References

Read the relevant references before implementation:
- `references/frontend-workflow.md`
- `references/frontend-architecture.md`
- `references/ui-engineering.md`
- `references/testing-and-validation.md`
- `references/security-accessibility-reliability.md`

The architecture-review skill remains separate and READ-ONLY. Do not use it as an implementation skill. Frontend and backend development are distinct implementation concerns, and neither may override approved domain ownership or project decisions.
