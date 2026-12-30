# Frontend Testing and Validation

> Status: Working draft v0.1 — proposed testing guidance pending project-owner review. It does not select a test framework or CI platform.

## 1. Purpose

Define evidence-based validation for frontend changes.

Testing scope must reflect risk, user impact, affected clients, security, data sensitivity, and API integration—not merely the number of changed lines.

## 2. Testing Layers

Use the layers that fit the repository's selected stack and the change.

### 2.1 Static and Build Validation

May include:
- Type checking, where configured.
- Lint and formatting checks, where configured.
- Production build.
- Dependency and bundle inspection where relevant.

Do not introduce new tooling solely to satisfy this list. Follow existing project configuration unless a new standard is approved.

### 2.2 Unit Tests

Useful for:
- Pure formatting or transformation functions.
- State transitions.
- Input parsing and validation helpers.
- Permission-aware presentation decisions.
- Error normalization and retry decision logic.

Avoid tests that merely repeat implementation details without verifying meaningful behavior.

### 2.3 Component Tests

Useful for:
- Form behavior and validation feedback.
- Loading, empty, error, and success states.
- Keyboard interaction and focus behavior.
- Conditional UI based on server-provided permissions.
- Responsive component variants where supported by the test environment.

### 2.4 API and Integration Tests

Useful for:
- Request/response contract handling.
- Authentication/session integration.
- Error mapping.
- Pagination and filtering.
- Multi-step user journeys involving backend services.
- Stale data and partial failure behavior.

Use documented contracts and representative fixtures. Do not create mock responses that silently establish an unapproved API contract.

### 2.5 Browser and End-to-End Tests

Use for critical user journeys where interaction across routing, state, browser behavior, and APIs matters.

Potential critical journeys include registration/sign-in, browsing and purchase, order tracking, business operations, courier workflows, and management tasks—but test only journeys included in the assigned scope and approved product requirements.

### 2.6 Accessibility and Responsive Validation

For relevant changes:
- Check keyboard navigation and visible focus.
- Check labels, accessible names, and validation announcements.
- Check dialogs, menus, and dynamic status feedback.
- Check relevant viewport sizes and input methods.
- Use automated tools where available, supplemented by manual review.

### 2.7 Offline and PWA Validation

For approved offline-capable POS/Inventory tasks, validate applicable paths:
- Installed PWA startup while offline.
- Access to the approved offline-capable screens.
- Local operation persistence.
- Clear pending/success/failure/attention-required status.
- Network restoration and synchronization.
- Retry behavior and duplicate protection according to the approved contract.
- Behavior when local data is stale, incomplete, or unavailable.

Do not invent a conflict-resolution result to make a test pass. If the policy is unresolved, report the gap.

## 3. Risk Assessment

Consider:
- User and business impact.
- Whether the journey is critical to purchase, payment, stock, fulfillment, or business operations.
- Authentication and authorization implications.
- Sensitive or personal data exposure.
- API contract changes.
- Cross-client shared components or state.
- Offline persistence and synchronization.
- Browser storage, caching, and service-worker behavior.
- Accessibility impact.
- Regression reach across routes and clients.

The size of the diff alone is not a reliable risk measure.

## 4. Validation Levels

**Level 1 — Low Risk**
- Isolated text, style, or presentational adjustment.
- No meaningful interaction, API, security, or accessibility impact.

Run focused component/visual checks and relevant configured static checks.

**Level 2 — Normal**
- Component interaction or form changes.
- Screen changes within one user journey.
- Limited API integration changes.

Run relevant unit/component tests, focused integration tests, and build/static checks as appropriate.

**Level 3 — High Risk**
- Authentication, authorization-sensitive UI, or sensitive data handling.
- Critical API integration or multi-step workflows.
- Checkout, payment, order, stock, delivery, or operational screens.
- Offline persistence or synchronization behavior.

Run relevant unit/component, API integration, browser journey, security, and offline tests as applicable. Include failure and recovery paths.

**Level 4 — Broad or Critical**
- Shared application shell, routing, state foundations, design system, or broad cross-client changes.
- Major PWA/offline foundation changes.
- Changes affecting multiple critical user journeys.

Run broad relevant suites, production build, cross-journey browser tests, accessibility checks, and offline/reconnect validation where applicable.

Explain the selected level and why. Expand validation when dependency impact or test results justify it.

## 5. Test Data and Environments

- Use synthetic or approved test data.
- Do not expose production personal, financial, or business data in local fixtures.
- Do not point destructive test scripts at shared or production environments.
- Keep test credentials out of source control.
- Verify the target environment before executing operations that mutate data.
- Keep tests deterministic where practical.
- Distinguish code defects from browser, network, service, and environment failures.

## 6. Failure Handling and Evidence

When a check fails:
- Inspect the failure and reproduce it where feasible.
- Determine whether it is caused by the change, pre-existing, or environmental.
- Do not delete or weaken tests merely to obtain a pass.
- Report unresolved failures and their impact.

For each task, report:
- Selected validation level and reason.
- Commands and tests actually executed.
- Results and relevant failures.
- Checks not executed and why.
- Browser/device conditions tested where relevant.
- Remaining risk and required follow-up.

Never describe unexecuted tests as passed.
