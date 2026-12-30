# Frontend Architecture Guidance

> Status: Working draft v0.2 — reviewed architecture guidance derived from current approved project principles. Specific frontend topology and technology remain undecided.

## 1. Purpose and Authority

This document describes constraints for frontend architecture in the Marketplace Platform.

It is subordinate to approved product decisions and architecture documents. It does not select a frontend framework, application topology, deployment model, or API technology.

## 2. Client Experiences

The product documentation identifies four principal experiences:
- Customer App.
- Business App.
- Courier App.
- Business Web Suite.

These are product experiences, not an automatic decision about repository count, deployable count, frontend framework, or shared-code topology.

Frontend design should:
- Identify the intended user and task context for each experience.
- Reuse suitable presentation primitives where it improves consistency.
- Avoid forcing unrelated journeys into one generic interface.
- Avoid duplicating domain rules or ownership between clients.
- Keep role-specific UI understandable while relying on backend authorization.

Whether experiences share a codebase, component library, runtime, or release cycle remains a design decision.

The Business Management Suite contains distinct POS and Inventory capabilities; POS is not offered without Inventory. Their domain ownership remains separate, and the frontend must preserve the approved product and licensing boundaries.

## 3. Relationship to the Backend

The approved backend foundation is a Django Modular Monolith with domain modules owning their data and business rules.

D-051 approves a shared API/Application Composition layer as an architectural concept within that architecture. It is intended to receive requests from different user experiences and may coordinate capabilities from multiple domain modules through defined contracts to serve application workflows and API responses. The decision does not settle the final executable structure, package layout, endpoint grouping, or technology; detailed responsibilities remain subject to approved design.

The following are not established by D-051 alone:
- Exact location and package structure of the Composition layer.
- Whether clients have separate API surfaces or share endpoints.
- API framework, transport, schema, and versioning.
- Division of responsibilities between API handlers, Application Services, and coordinators.
- Client-specific aggregation and caching contracts.

Frontend clients must consume documented interfaces and must not reach into module internals or databases.

## 4. State Ownership

Treat state according to its authority and lifetime.

Potential categories include:
- Server-owned domain state: prices, inventory, orders, payments, fulfillment, permissions, and business records.
- Client interaction state: open panels, selected tabs, temporary filters, and unsubmitted form input.
- Cached/read-model state: server data retained to improve responsiveness.
- Local operational state: approved offline POS/Inventory work.
- Authentication/session state: governed by the approved security and API contracts.

These categories are conceptual guidance, not a selection of a particular state-management library.

Rules:
- Do not let a client cache become the authoritative source for server-owned facts.
- Define freshness and invalidation behavior from the API contract.
- Avoid multiple competing copies of the same mutable state.
- Preserve recoverable user input during validation and transient network errors.
- Do not persist sensitive information without an approved reason and protection model.

## 5. API Client Boundaries

If the repository has an established API client boundary, follow it.

Otherwise, propose a small explicit boundary rather than scattering transport details through presentation components.

The client boundary should make it possible to reason about:
- Base URL and environment configuration.
- Authentication/session behavior.
- Request serialization and response parsing.
- Error normalization.
- Timeouts, cancellation, and retry rules.
- Pagination and large result sets.
- Contract versioning and compatibility.
- Observability without leaking sensitive information.

Do not invent retry semantics for non-idempotent operations. Do not automatically retry payments, orders, stock changes, or other consequential writes unless the API contract explicitly supports safe idempotency.

## 6. Navigation and Application Boundaries

Navigation should reflect approved product journeys and permissions.

Do not:
- Treat hidden navigation as access control.
- assume every client shares the same route tree.
- create separate deployables without a product or technical requirement.
- introduce cross-client shared state without a clear owner and lifecycle.

Route guards may improve user experience but backend authorization remains authoritative.

## 7. Offline and PWA Architecture

The approved product direction requires the installed PWA for the Business Management Suite to open during internet outages and support essential core POS and Inventory operations for all businesses.

This requirement is scoped to the approved business operational use cases; it does not make the entire platform or all four experiences offline-first.

The approved product direction distinguishes seller operating modes:
- Non-online sellers use a local-only operational inventory database; their local inventory is not loaded into central Marketplace inventory resources.
- Online sellers synchronize only selected data required for Marketplace operation and retain local operational data to support outage operation. This is not full-database synchronization or blanket transfer of ordinary in-store sales, cash-register, or shift records to the central platform.

The frontend must preserve this distinction and must not infer that every seller follows the same data or synchronization model. Exact offline operations, local data subsets, and sync behavior still require their approved contracts.

Architecture questions still requiring approved design include:
- Exact offline-capable operations and data subsets.
- Browser storage/database technology.
- Service-worker lifecycle, update, and cache policy.
- Local data ownership and device/user separation.
- Queue format and synchronization trigger.
- Idempotency and duplicate submission protection.
- Conflict detection and resolution.
- Multi-device behavior.
- Offline authorization and permission expiry.
- Recovery, backup, and device-loss behavior.

Until these are decided, Codex may implement an explicitly scoped prototype or approved slice but must not present its technical choices as platform standards.

A network error must not silently erase confirmed local work. User-visible sync state should reflect the authoritative sync contract.

## 8. Localization, RTL, and Responsive Layout

The platform targets Iran. Frontend work must account for Persian content and right-to-left layouts where required.

Guidance:
- Prefer layout primitives that adapt to writing direction.
- Avoid hard-coded left/right assumptions where logical start/end properties are appropriate.
- Test mixed Persian and Latin text, numbers, identifiers, and phone/address values.
- Keep date, time, number, and currency formatting aligned with approved product rules.
- Do not invent locale, calendar, rounding, or currency conversion policies.
- Test relevant screens at supported viewport sizes.
- Ensure operational workflows remain usable on the device classes required by the product.

Exact locale coverage, formatting standards, and supported device matrix remain product/design decisions unless documented elsewhere.

## 9. Shared UI and Design System

No specific design-system library or component framework is approved by this document.

Before introducing shared UI foundations:
- Inspect existing components and visual conventions.
- Identify repeated needs across client experiences.
- Separate reusable visual primitives from domain-specific workflows.
- Define component states, keyboard behavior, and accessible names.
- Avoid creating a broad design system before real use cases justify it.
- Do not make shared components so generic that they obscure product intent.

## 10. Performance and Resilience

Consider performance in the context of user journeys:
- Avoid unnecessary rendering and duplicate requests.
- Paginate or virtualize large datasets where appropriate.
- Load noncritical resources progressively.
- Provide useful feedback for slow networks.
- Avoid blocking essential interaction on unrelated requests.
- Handle stale, unavailable, and partial data explicitly.
- Measure before introducing complex optimizations.

Do not sacrifice correctness, security, or accessibility for perceived speed.

## 11. Unresolved Frontend Architecture Decisions

Unless authoritative project records approve them, treat the following as open:
- Web and mobile framework selection.
- Native versus PWA scope for each experience.
- Codebase and deployable boundaries.
- Language and type system.
- Routing and navigation technology.
- Client state and server-state management.
- UI library, styling, theming, and design system.
- API client generation and contract tooling.
- Build, package manager, and workspace strategy.
- Offline persistence and synchronization implementation.
- Browser/device support matrix.
- Analytics and frontend observability standards.

Codex must identify the decision, explain why it is needed, present alternatives and consequences, and request owner approval where consequential.
