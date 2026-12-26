# AUDIT-07 — ChatGPT Working Assessment (Non-authoritative)

> **Status:** Initial working analysis; no architecture finding or remediation has been approved.
> **Started:** 2026-12-26, following the owner's explicit authorization.
> **Working branch:** `audit-07-working-notes`
> **AUDIT-06 accepted baseline:** `audit-06-working-notes`; corrected graph report SHA `c3a8a5a72cd56c8a2527cbfed95e9fb19b02420b`.
> **Architecture sequence source:** `docs/ARCHITECTURE_DESIGN_SEQUENCE.md`, blob SHA `9393e68b3da327eef7e498a3cb43b4c2548e691d`.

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

## 5. Remaining AUDIT-07 work

The next batches should examine, in order of risk and evidence:
1. `organizations ↔ verification` — reciprocal eligibility/identity interactions.
2. `settlements ↔ support` — discrepancy handling and referral/result feedback.
3. The large domain SCC — split into smaller scenario paths and evaluate confirmed/one-sided edges separately from hypotheses and optional relationships.
4. Infrastructure SCC `accounts ↔ audit ↔ notifications` — distinguish event/audit/notification flow from true provider dependencies.
5. Re-check all direction-uncertain and owner-decision-dependent edges identified in AUDIT-06.

The stage will not propose architectural refactoring or approve new contracts until concrete paths and ownership evidence have been reviewed.
