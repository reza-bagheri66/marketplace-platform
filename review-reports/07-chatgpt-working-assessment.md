# AUDIT-07 — ChatGPT Working Assessment (Non-authoritative)

> **Status:** Initial working analysis; no architecture finding or remediation has been approved.
> **Started:** 2026-12-26, following the owner's explicit authorization.
> **Working branch:** `audit-07-working-2026-12-26` (fresh branch created from current `main` after the legacy branch diverged)
> **AUDIT-06 accepted baseline:** `main`; final report `review-reports/06-audit-final-report.md`, SHA `07c7f70761c566ecfa4936ac7fe69e6375accd42`. The graph content baseline referenced by that final report is the corrected graph SHA `c3a8a5a72cd56c8a2527cbfed95e9fb19b02420b`.
> **Architecture sequence source:** `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` from current `main` (reviewed after PR #118; this working note does not treat the historical blob SHA as current).

## 1. Authorized scope and boundaries

AUDIT-07 is defined in the architecture design sequence as **review of cycles and dependency direction**. Its expected output is a list of architecture concerns, proposed treatments, and owner decisions still required.

The review will examine:
- strongly connected components (SCCs) and concrete directed paths that produce them;
- reverse or ambiguous dependency direction;
- unclear data/capability ownership;
- unnecessary or overly broad dependencies;
- whether a graph cycle represents an actual module-contract cycle, a data/reference relationship, an orchestrated workflow, or only a graph-theoretic path.

The graph convention remains **Consumer → Provider**. A graph SCC is only a candidate requiring analysis; it does not by itself prove a runtime call cycle, forbidden dependency, or violation of module boundaries.

No code, module document, API, schema, service interface, event contract, or architecture decision is being changed or approved by this review. All findings are provisional until the owner decides.

## 2. Baseline inherited from AUDIT-06

The accepted AUDIT-06 working graph has 29 module nodes, 169 relationship rows, and 167 unique directed pairs. Evidence labels are:
- 51 confirmed;
- 99 one-sided documented;
- 19 hypotheses.

The SCC cuts recorded in the accepted graph are:
- R+O with confirmed/one-sided evidence: 124 unique pairs; non-trivial components `{organizations, verification}`, `{b2b, commerce, logistics, orders, payments, platform_promotions, pricing, returns, store_promotion}`, and `{settlements, support}`.
- R+O+U including hypotheses/unknown relationships: 136 unique pairs; one large component `{b2b, catalog, commerce, inventory, logistics, orders, organizations, payments, platform_promotions, pricing, returns, store_promotion, stores, verification}`, plus `{settlements, support}`.
- All relationships including shared infrastructure: 167 unique pairs; components `{accounts, audit, notifications}`, the large domain component above, and `{settlements, support}`.

These are candidate sets only. AUDIT-07 must trace the actual edge paths and qualify every edge by evidence, relationship type, scenario, and direction before assessing risk.

## 3. Review method

For each candidate:
1. Reconstruct the smallest relevant directed cycle/path from the matrix.
2. Read the current source documents for every participating module, including the exact ownership and interaction sections.
3. Distinguish:
   - domain/data reference from a capability dependency;
   - synchronous request/response from asynchronous information flow;
   - direct module contract from orchestration through API/Application Composition;
   - required dependency from optional/scenario-dependent interaction;
   - current evidence from hypothesis or owner-decision-dependent material.
4. Determine whether the path implies mutual runtime knowledge or whether it can be implemented without cyclic module calls.
5. Record severity only where evidence supports a concrete architecture risk; otherwise retain an open question.
6. Do not edit the source graph or module documents as part of analysis. Any correction proposal must be shown to the owner first.

## 4. Batch 1 — Commerce / Pricing / Promotions cycle candidates

### 4.1 Relevant graph edges

| Edge | Direction | AUDIT-06 classification | Evidence summary |
|---|---|---|---|
| E-046 | `commerce → pricing` | Required domain/contract; one-sided documented | Commerce refers to Offer prices through an ID/contract. |
| E-049 | `pricing → commerce` | Optional/scenario-dependent; one-sided documented; owner-decision-dependent | Pricing may consume Offer conditions in Marketplace calculation scenarios; the exact input model/contract remains open. |
| E-050 | `pricing → store_promotion` | Required domain/contract; confirmed | Pricing consumes seller-promotion rules; Promotions owns rules, Pricing owns calculation. |
| E-051 | `pricing → platform_promotions` | Required domain/contract; confirmed | Pricing consumes platform-promotion rules for Marketplace calculations. |
| E-052 | `store_promotion → commerce` | Optional/scenario-dependent; confirmed | Store Promotion uses Offer reference/conditions to determine Marketplace eligibility; not required for POS. |
| E-057 | `platform_promotions → commerce` | Required domain/contract; one-sided documented | Platform Promotions consumes Offer reference data to determine campaign eligibility. |

The graph report identifies candidate paths:
- `commerce → pricing → platform_promotions → commerce` (E-046, E-051, E-057).
- `commerce → pricing → store_promotion → commerce` (E-046, E-050, E-052).
- A separate reciprocal pair `commerce ↔ pricing` (E-046/E-049), where E-049 is scenario-dependent and its validity is owner-decision-dependent.

### 4.2 Source evidence read in this batch

| Source | Blob SHA | Relevant evidence |
|---|---|---|
| `app-docs/commerce.md` | `7eb94a834e3c3e10b3ad070c015b04323420dfe4` | §§ Responsibility/Scope, Offer boundary, Principles, discount/pricing boundary. Commerce owns Offer and non-price conditions; price values are held/calculated by Pricing and referenced by ID/contract; Promotions may consume Offer references. |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` | §§ Responsibility and Boundaries. Pricing owns price data/calculation; seller/platform Promotions own their rules; Pricing consumes those rules. The document explicitly says neither Promotions module should depend on Pricing to execute its own rules. |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` | § Other-module interactions. Store Promotion uses Commerce Offer references only for Marketplace eligibility; it owns discount rules and provides them to Pricing; POS use does not require Commerce Offer. |
| `app-docs/platform_promotions.md` | `d82dcb22f1bb1deb85dcc22834c528c899b3cef3` | §§ Scope and Other-module interactions. Platform Promotions may target Offer conditions by reference; it provides rules to Pricing; Pricing owns calculation. |

### 4.3 Initial analysis — provisional

**Finding A — the two Promotions paths are not yet proven to be forbidden runtime cycles.**

The documented responsibilities are directionally coherent at the capability level:
- Commerce owns Offer and non-price commercial conditions.
- Promotions modules own campaign/discount rules and may consume Offer reference data to decide eligibility.
- Pricing owns price calculation and consumes eligible promotion rules.
- The Pricing document explicitly prohibits Promotions from depending on Pricing to execute their own rules; the observed direction is Pricing → Promotions, not the prohibited reverse.

However, the graph paths are real under the current Consumer → Provider convention. Whether they represent an architectural cycle depends on the still-unspecified contract shape: for example, whether Offer facts are passed as immutable input/reference data, fetched through a direct Commerce service, or orchestrated by Composition. The documents do not yet define enough to conclude that no cycle exists.

**Finding B — E-046 needs a sharper distinction between reference and capability dependency.**

Commerce states that it refers to prices through an identifier/contract. This may be a legitimate data reference, but it does not by itself establish that Commerce calls Pricing or requires Pricing to execute its own domain operations. The edge may be correctly retained as a domain relationship while being too strong if interpreted as a runtime dependency. This requires clarification, not automatic deletion.

**Finding C — E-049 remains the most sensitive edge in the reciprocal Commerce/Pricing pair.**

Pricing's responsibility includes calculation based on valid prices, Offer conditions, and permitted discounts. Commerce owns Offer conditions. That supports a scenario-specific input relationship in principle, but the exact direction, payload, and whether the relationship is direct or mediated are not yet specified. Since E-049 is marked owner-decision-dependent in the graph, AUDIT-07 must not silently upgrade it to a confirmed mandatory dependency.

### 4.4 Provisional risk assessment

| Concern | Initial severity | Why | What would resolve it |
|---|---|---|---|
| Promotion eligibility consumes Commerce Offer facts while Pricing consumes Promotions rules | Medium / open | Produces a graph SCC, but source docs do not prove cyclic service invocation | Define whether Offer facts are passed as immutable input, queried directly, or composed by an application layer; verify no Promotions→Pricing call exists |
| Commerce ↔ Pricing reciprocal pair (E-046/E-049) | Medium / open | E-046 may be only a price reference; E-049 is conditional and owner-decision-dependent | Clarify reference semantics and the exact calculation input contract |
| Promotion modules depending on Pricing | No evidence of violation in this batch | Pricing doc explicitly states the reverse dependency should not exist; current graph has Pricing→Promotions | Preserve this boundary in any future contract design |

**No architecture violation is confirmed in Batch 1.** The current evidence supports a real graph-level cycle candidate and unresolved contract questions, not a proven runtime circular dependency.

### 4.5 Owner decisions not requested yet

No decision is needed at this point. The current task is evidence analysis. If later evidence shows that the graph classification or direction itself is inaccurate, a narrowly scoped correction proposal will be presented before any repository change.

## 5. Batch 2 — Organizations / Verification reciprocal relationship candidates

### 5.1 Relevant graph edges in the accepted AUDIT-06 baseline

| Edge | Direction | AUDIT-06 classification | Evidence summary |
|---|---|---|---|
| E-005 | `organizations → verification` | Optional/scenario-dependent; one-sided documented; current; medium confidence | Organizations receives verification results for organization-related review scenarios; exact direction/consumption mechanism remains open. |
| E-009 | `verification → organizations` | Required domain/contract; confirmed; current; high confidence | Verification consumes organization and related membership references as the subject/context of identity or qualification review; it does not own those records. |

Both edges are present in the accepted graph and form a reciprocal graph-level pair. Under the Consumer → Provider convention, the pair expresses two distinct needs: Verification needs authoritative organization/membership context; Organizations may consume a verification result in relevant scenarios.

### 5.2 Current source evidence read in this batch

| Source | Current `main` blob SHA | Relevant evidence |
|---|---|---|
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` | Ownership section assigns organization, membership, roles and permissions to Organizations; Verification owns document review/qualification. The communication section says Organizations provides organization and related membership references for review and receives verification results through a contract or event. |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` | Verification consumes organization and membership references; explicitly does not own organization or membership. It owns verification cases, evidence associations, decisions and qualification state. The result is communicated through a defined contract; operational restrictions/effects belong to the relevant operational module. |

### 5.3 Initial analysis — provisional

**Finding D — E-009 is a clear input dependency, not a transfer of ownership.**

Verification requires authoritative organization identity and relevant membership context to assess an organization/person in the appropriate case. Organizations remains the sole owner of organization and membership records. The dependency is legitimate at the domain/contract level; the exact contract shape, data minimization and whether the context is fetched synchronously or supplied as an immutable snapshot remain unspecified.

**Finding E — E-005 describes a result/information flow, but its consumer and operational purpose are underspecified.**

The Organizations document says it receives the verification result through a contract or event. The Verification document says the result is communicated to relevant modules and that the module responsible for the operational resource applies any restriction or operational effect. These statements do not yet establish:
- which verification result types Organizations itself must consume;
- whether Organizations stores any derived status/read model or merely receives an event for coordination;
- whether the result is delivered asynchronously as a Domain Event or requested synchronously;
- whether the relevant operational effect belongs to Organizations or to another domain module for each qualification type.

The graph edge is therefore a documented, scenario-dependent relationship, but it should not be interpreted as proof that Verification calls back into Organizations or that Organizations owns qualification state.

**Finding F — the reciprocal pair is a graph SCC candidate, not a proven runtime call cycle.**

The two directions represent different semantics: authoritative input data flowing from Organizations to Verification, and a verification outcome flowing back to a consumer. The cycle can potentially be implemented without mutual synchronous calls—for example, a bounded read contract for organization context plus a result event consumed only where needed. This is an architectural possibility, not an approved design. The current documents do not specify enough to conclude that this is the chosen implementation.

### 5.4 Provisional risk assessment

| Concern | Initial severity | Why | What would resolve it |
|---|---|---|---|
| Verification consumes organization/membership context (E-009) | Low / understood at responsibility level; contract open | Ownership and consumer purpose are clear; payload and access scope are not | Define the minimum organization/membership context and access contract during detailed design |
| Organizations consumes verification result (E-005) | Medium / open | Result type, purpose, persistence/read-model need and operational responsibility are unclear | Clarify which result types Organizations consumes and whether delivery is event-based or request/response |
| Organizations ↔ Verification graph cycle | No confirmed runtime violation | Opposite edges describe input data and result flow; no evidence of mutual synchronous invocation | Preserve separate direction/semantics in contract design and verify no callback cycle is introduced |

**No architecture violation is confirmed in Batch 2.** E-009 is a supported dependency. E-005 is a documented optional result-consumption relationship with unresolved semantics. The reciprocal graph pair alone does not justify removing either edge or declaring a runtime cycle.

### 5.5 Owner decisions not requested yet

No new domain or architecture decision is requested at this stage. The unresolved points are contract and responsibility clarifications for later detailed design. No source module document or graph is changed by this assessment.

## 6. Batch 3 — Settlements / Support discrepancy and case-handling cycle candidates

### 6.1 Relevant graph edges in the accepted AUDIT-06 baseline

| Edge | Direction | AUDIT-06 classification | Evidence summary |
|---|---|---|---|
| E-102 | `settlements → support` | Required domain/contract; one-sided documented; current; high confidence | Settlements receives the outcome of Support's investigation into a financial discrepancy or dispute. |
| E-161 | `support → settlements` | Optional/scenario-dependent; confirmed; current; high confidence | Support may consume financial-obligation/discrepancy context from Settlements while handling a financial case; it does not own or change financial state. |

The pair is a reciprocal graph-level candidate, but the directions have distinct purposes: Support may read relevant financial context; Settlements receives the result of the case investigation.

### 6.2 Current source evidence read in this batch

| Source | Current `main` blob SHA | Relevant evidence |
|---|---|---|
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` | §4.8 explicitly assigns financial discrepancy records/status to Settlements, case investigation, communication and evidence gathering to Support, and requires the investigation result to be transferred to Settlements through a defined contract. Support may not directly change obligations, amounts, allocations or balances. |
| `app-docs/support.md` | `dc858e984844c236745d532c670458f22a310148` | §3 distinguishes Support's case follow-up from Payments' transaction/refund authority and Settlements' obligation/balance/settlement authority. It may investigate financial questions but must not independently determine or rewrite specialist financial status. |

### 6.3 Initial analysis — provisional

**Finding G — the reciprocal pair describes a bounded collaboration, not shared ownership.**

Settlements owns the financial discrepancy record and its financial state. Support owns the customer/business-facing case workflow: communication, evidence collection, follow-up and investigation. This is a meaningful separation of financial truth from case management.

**Finding H — E-161 is an optional context-read relationship; E-102 is the result handoff.**

The current documents support Support consulting Settlements for relevant financial context and Settlements receiving the investigation outcome. They do not establish that Support can decide whether an obligation, allocation or balance changes. Any financial state transition remains a Settlements responsibility, based on the received result and its own rules.

**Finding I — the cycle does not prove mutual synchronous invocation.**

The interaction can be implemented as a read/query of limited financial context followed by a result command/event from Support to Settlements. That is a possible contract shape, not an approved implementation. No evidence in the reviewed documents requires either module to synchronously call back into the other.

### 6.4 Provisional risk assessment

| Concern | Initial severity | Why | What would resolve it |
|---|---|---|---|
| Support needs financial context (E-161) | Low / scenario-dependent | Support may need to explain or investigate a financial issue, but financial authority remains in Settlements | Define the minimum read-only context Support may access and the case scenarios that justify it |
| Support investigation result updates Settlements (E-102) | Medium / contract open | Result handoff is required, but result schema, validation, idempotency and permitted financial consequences are unspecified | Define a narrow result contract; Settlements validates and applies any financial change under its own rules |
| Settlements ↔ Support graph cycle | No confirmed runtime violation | One edge is contextual reading; the other is an investigation-result handoff | Keep the read and result directions separate; avoid reciprocal synchronous callbacks and preserve ownership boundaries |

**No architecture violation is confirmed in Batch 3.** The current documents distinguish financial records from support cases and prohibit Support from changing Settlements-owned financial state. Contract details remain open.

### 6.5 Owner decisions not requested yet

No new domain or architecture decision is requested. The open items are implementation-contract details: read scope, result payload, validation, idempotency and the exact effect a case outcome may have on a discrepancy.

## 7. Remaining AUDIT-07 work

The next batches should examine, in order of risk and evidence:
1. `settlements ↔ support` — discrepancy handling and referral/result feedback.
2. The large domain SCC — split into smaller scenario paths and evaluate confirmed/one-sided edges separately from hypotheses and optional relationships.
3. Infrastructure SCC `accounts ↔ audit ↔ notifications` — distinguish event/audit/notification flow from true provider dependencies.
4. Re-check all direction-uncertain and owner-decision-dependent edges identified in AUDIT-06.

The stage will not propose architectural refactoring or approve new contracts until concrete paths and ownership evidence have been reviewed.
