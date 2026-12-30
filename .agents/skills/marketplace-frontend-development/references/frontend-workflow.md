# Frontend Implementation Workflow

> Status: Working draft v0.2 — reviewed workflow guidance; pending project-owner approval. It does not approve a frontend stack or product behavior.

## 1. Purpose

Define a repeatable, evidence-based workflow for frontend tasks across the Marketplace Platform's client experiences.

This document is subordinate to approved project decisions, product documentation, API contracts, and the `marketplace-frontend-development` skill. It does not grant authority to make product or architectural decisions.

## 2. Task Intake and Scope

Before changing code:
1. Restate the requested outcome in user-visible terms.
2. Identify the target experience: Customer App, Business App, Courier App, or Business Web Suite.
3. Identify the user role, journey, and relevant permissions.
4. Identify included behavior, exclusions, and non-goals.
5. Identify acceptance criteria and observable states.
6. Identify relevant API contracts and unresolved questions.
7. Confirm repository, branch, and working-tree state.
8. Use the dedicated working branch assigned for the frontend task, following the repository's branch strategy. Do not implement on `main` or another module's branch unless explicitly assigned.

Do not infer missing business rules from a mockup or existing UI. Ask the owner when ambiguity changes product behavior, permission, money, inventory, fulfillment, or other consequential outcomes.

## 3. Documentation-First Preparation

Read the sources relevant to the task, which may include:
- Repository-level `AGENTS.md`.
- Product and journey documentation.
- Relevant module documents under `app-docs/`.
- Approved decision records in `docs/DECISIONS.md`.
- API/Application Composition and interface contracts.
- Approved design-system or UX guidance, if present.
- Existing frontend code and tests as evidence of current behavior.

Record the sources supporting important implementation choices. Distinguish approved decisions, proposals, open questions, assumptions, and implementation details.

## 4. Repository and Integration Inspection

Before editing:
1. Inspect Git status and current branch.
2. Preserve existing uncommitted changes.
3. Identify the actual frontend application structure and configured toolchain.
4. Inspect package manifests, lockfiles, scripts, build configuration, and test setup.
5. Trace the relevant user journey and its API dependencies.
6. Confirm request/response shapes, error behavior, pagination, and state transitions from contracts—not guesses.
7. Identify authentication, authorization, personal-data, and offline implications.
8. Check for existing reusable components and patterns.

Do not introduce a new framework, library, package manager, or design system merely because it is familiar.

## 5. Implementation Planning

Prepare a concise plan containing:
- Target client and user journey.
- Screens, routes, components, and state affected.
- API contracts consumed.
- Loading, empty, success, error, and permission states.
- Responsive and RTL implications.
- Accessibility considerations.
- Offline and persistence implications, if any.
- Test approach and initial risk estimate.

Prefer the smallest coherent implementation that satisfies the approved requirement.

If the plan requires a missing API contract, domain rule, authentication decision, offline policy, or significant technology choice, stop and request owner direction.

## 6. Implementation

During implementation:
- Follow the repository's existing conventions without treating them as permanent approved standards.
- Keep presentation and interaction concerns separate from authoritative domain rules.
- Keep API communication behind the project's established client/service boundary, if one exists.
- Handle loading, empty, error, success, and stale-data states explicitly.
- Avoid duplicating server-owned calculations and business rules.
- Validate and normalize user input at the UI boundary for usability; rely on backend enforcement for authoritative validation.
- Make controls keyboard-operable and provide accessible names and feedback.
- Support RTL and responsive behavior where required.
- Avoid unnecessary global state and duplicated server state.
- Preserve user-entered data when recoverable errors occur.
- Do not log secrets or sensitive user data.
- Add or update tests alongside behavior changes.

## 7. API and Backend Coordination

For every API interaction:
- Use an existing approved contract or obtain clarification before inventing one.
- Treat server responses as authoritative for permissions, prices, stock, order state, and financial outcomes.
- Handle expected validation, authorization, conflict, unavailable, and network errors.
- Avoid assuming that a successful client request means a business workflow is complete; reflect the server-confirmed result.
- Do not work around a missing endpoint by reading another module's private data.
- Report contract gaps with the required request, response, error, and state-transition information.

If a frontend task exposes a backend requirement, document it as a dependency or proposal. Do not silently expand the backend scope.

## 8. Offline and Synchronization Tasks

For tasks involving POS, Inventory, or PWA offline behavior:
1. Read the latest approved offline decisions and module documents.
2. Identify exactly which operation is intended to work offline.
3. Determine whether the task concerns local persistence, queued work, synchronization status, retry, or conflict presentation.
4. Verify the approved API and sync contract before implementing network behavior.
5. Preserve locally recorded work across expected connectivity failures.
6. Test both offline and reconnect paths when feasible.
7. Report unresolved conflict, idempotency, multi-device, or authorization behavior rather than choosing it.

Do not broaden an offline task to every client or the entire platform.

## 9. Review and Validation

Before reporting completion:
1. Review the complete diff.
2. Check for accidental or unrelated changes.
3. Check navigation and user journey consistency.
4. Check API request/response handling and error states.
5. Check role-based visibility and backend authorization assumptions.
6. Check responsive layouts and RTL where relevant.
7. Check keyboard interaction and accessible feedback.
8. Check persistence, caching, and offline behavior where relevant.
9. Run selected tests and build checks.
10. Inspect failures and distinguish code defects from pre-existing or environmental failures.

Do not hide failures or weaken tests to obtain a passing result.

## 10. Risk-Based Validation

Select validation according to user impact, security, data sensitivity, workflow criticality, and integration reach.

**Level 1 — Low-Risk Changes**
- Isolated presentational correction.
- Small copy or styling change with no interaction or contract impact.

Run focused component or visual checks and relevant lint/build checks where configured.

**Level 2 — Normal Changes**
- Component behavior or local form interaction.
- A screen change contained within one user journey.
- A change with limited API integration impact.

Run focused unit/component tests and relevant route or API interaction tests.

**Level 3 — High-Risk Changes**
- Authentication, authorization-sensitive UI, or personal/business data handling.
- Critical API contract or multi-step workflow changes.
- Checkout, order, payment, stock, delivery, or business operation screens.
- Offline persistence or synchronization behavior.

Run relevant component, integration, contract, browser, and security checks; test affected journeys and failure states.

**Level 4 — Broad or Critical Changes**
- Shared navigation, application shell, shared state architecture, design-system foundations, or broad client-wide changes.
- Cross-client changes affecting several experiences.
- Critical offline or synchronization foundations.

Run broad relevant test suites, cross-journey browser tests, build checks, accessibility checks, and offline/reconnect validation as applicable.

The size of the diff alone does not determine the level. Explain the selected level and expand testing when impact or failures justify it.

## 11. Completion Report and Stop Conditions

Report:
- Target experience and completed user journey.
- Files changed.
- API contracts used or affected.
- Tests and checks executed and their results.
- Checks not executed and reasons.
- Responsive, RTL, accessibility, security, and offline implications.
- Known defects and unresolved decisions.
- Current branch and working-tree state.

Stop and request owner input when a consequential product or architecture decision, missing contract, unclear permission, unapproved technology standard, or destructive operation is required.

Do not commit, push, open pull requests, or merge unless explicitly authorized.
