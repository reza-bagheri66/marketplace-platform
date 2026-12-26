# AUDIT-06 — ChatGPT Working Assessment (Non-authoritative)

> **Status:** Working notes for the owner's ongoing review. Not an approved architecture decision, not a replacement for the Claude review report, and not yet suitable for merging into `main`.
> **Last updated:** 2026-12-26
> **Working branch:** `audit-06-working-notes`
> **Base branch / starting commit:** `main` at `8ad69e156988110b8da5b637450eb4f4f19671d3`
> **Primary report under review:** `review-reports/06-module-dependency-graph-review.md` (blob SHA: `aae1674a88035731933996897d9ac98fb83b0cfc`)
> **Follow-up review:** `review-reports/06-audit-follow-up-review.md` (Claude's submitted report; see conversation-provided copy where applicable).

## 1. Purpose and handling rules

This file preserves interim findings from the independent owner/ChatGPT review of AUDIT-06 so work can resume without relying on chat history alone.

- These notes are provisional and may change as source documents and all relevant relationships are re-checked.
- A relationship assessment here does not itself approve a dependency, data ownership rule, API contract, event, or architecture decision.
- Do not treat any proposed correction as accepted until the owner explicitly approves it.
- Do not merge this branch into `main), and do not edit official architecture decisions or module documents based only on these notes.
- Record evidence with source paths and the exact source blob SHAs where available.
- Keep the original AUDIT-06 relationship IDs (E-xxx), concept IDs (K-xx), and Composition IDs (C-xx) for traceability.
- The review is being conducted internally first; do not consume Claude's limited allowance unless a genuinely independent external review is necessary.

## 2. Review baseline and known report limitations

The primary AUDIT-06 report contains 172 relationship rows and 170 unique directed module pairs. Two pairs occur twice and may represent distinct concerns:
- `commerce → inventory`: E-045 and E-170 (availability versus reservation).
- `cart → inventory`: E-070 and E-171 (availability checking versus reservation).

The report labels 54 relationships as confirmed. The label methodology appears to rely substantially on the number of cited source documents. Multiple citations alone do not necessarily establish a direct dependency, its direction, or whether it is mandatory. The 54 labelled-confirmed relationships therefore require evidence-based revalidation.

The initial Claude follow-up did not re-open every relevant module document for all 54 relationships. It also identified unresolved presentation and classification questions around K-01..K-13, E-123, E-128, E-145, E-155, E-170/E-171, E-172..E-175, and C-03.

## 3. Interim relationship assessments

The following are preliminary outcomes from the first small review batch. They are not final dispositions.

| ID | Relationship | Interim assessment | Evidence / reasoning | Remaining work |
|---|---|---|---|---|
| E-001 | accounts → geo | Evidence needs qualification; direct dependency not yet established | Geo provides general location capabilities, while Accounts owns address information. The available evidence does not yet clearly establish the precise interaction as a direct, two-sided module dependency. | Re-check the exact relationship wording and both module documents; distinguish use of a shared geo capability from ownership of address data. |
| E-004 | organizations → accounts | Supported as a direct relationship | Accounts owns person identity; Organizations models organization membership in relation to a person identity. | Confirm exact contract wording and retain evidence references in the detailed ledger. |
| E-009 | verification → organizations | Relationship supported; detailed contract remains open | Verification needs organization and membership context; Organizations is the source of organization and membership records. | Clarify the precise data/capability consumed and avoid implying an unapproved workflow contract. |
| E-011 / E-016 | verification ↔ stores | Both directions appear meaningful and supported, with distinct responsibilities | Verification provides an eligibility/approval outcome; Stores applies that outcome to its operational status. These are not necessarily duplicate edges because the responsibilities differ by direction. | Re-check exact source sections and document the contract without implying direct table access. |

## 4. Previously reviewed high-risk relationships (provisional)

| ID | Relationship | Interim assessment | Evidence / reasoning | Remaining work |
|---|---|---|---|---|
| E-123 | pos → store_promotion | Direct mandatory edge is unsupported by current evidence | POS obtains price/discount results through Pricing. Pricing owns the calculation/orchestration and consumes valid seller/platform promotion rules. Store Promotion's support for POS as a discount channel does not by itself prove POS directly consumes Store Promotion. | Revalidate the exact graph row and decide whether the graph should show POS → Pricing and Pricing → Store Promotion only. |
| E-128 | pos → audit | Scenario-dependent; not a blanket dependency | POS operational records such as ordinary in-store sales and shifts are business-internal. Platform audit covers platform-controlled operations/events. | Define which platform-relevant POS events, if any, cross the audit boundary; keep D-049 in view. |
| E-145 | logistics → inventory | Coordination principle supported; direction and trigger details open | Logistics owns transport/custody operations; Inventory owns physical stock and reservations. The exact direction, event, and inventory effect at physical handoff are not fully established. | Identify the initiating actor, event/contract, and precise stock transition from both module documents. |
| E-155 | reviews → audit | Hypothesis; insufficient evidence for a confirmed edge | Reviews owns review data and may expose it to authorized consumers, but that does not prove a Reviews-to-Audit event-publishing contract. | Seek explicit evidence of audit events and publisher/consumer responsibilities. |
| E-170 | commerce → inventory | Hypothesis / contract question, not confirmed | Availability and reservation are distinct. Commerce consumes availability information; reservation ownership and initiation are unresolved. | Separate availability read from reservation command and identify the owner/initiator. |
| E-171 | cart → inventory | Hypothesis / contract question, not confirmed | Cart validates purchase conditions and availability before checkout; this does not establish that Cart reserves inventory. | Verify whether Cart has any direct Inventory contract beyond availability checking. |
| E-172..E-174 | As listed in the primary report | Unconfirmed hypotheses pending publisher/consumer evidence | The initial follow-up did not establish event publishers and consumers from explicit module contracts. | Review each row individually; do not merge distinct event hypotheses without evidence. |
| E-175 | As listed in the primary report | Weakest hypothesis; candidate for removal from confirmed graph or conversion to an open question | Available evidence is especially weak and the event publisher/consumer is not established. | Re-read the exact row and source context before proposing disposition. |

## 5. Composition and concept-view findings

### C-03 — Composition / Advertising

The available Advertising documentation supports Marketplace experience composition consuming advertising campaigns, placements, or sponsored content. The reverse dependency (Advertising depending on Composition) has not been established. The previously reported “direction conflict” and related severity may therefore be overstated.

**Status:** Provisional; re-check the exact C-03 text and Composition description before final disposition.

### K-01..K-13 — conceptual relationships

The initial follow-up suggests these are largely domain-concept relationships rather than module prerequisites under the definition used for the dependency graph. They appear to include:
- concepts already represented by module dependency edges;
- relationships internal to a single module; and
- concepts whose owning module or provider is not established.

The current concept view appears to cover only part of the 29 active modules. This is a coverage/presentation issue, not evidence that every uncovered module has a missing dependency.

**Status:** Open. Re-evaluate the definition of “conceptual prerequisite” and choose a representation only after checking all K-IDs and the 29-module inventory.

## 6. Source documents consulted so far

The following blob SHAs were captured during the read-only review. Re-fetch before making any repository edit because the branch/main may have advanced.

| Path | Blob SHA |
|---|---|
| `review-reports/06-module-dependency-graph-review.md` | `aae1674a88035731933996897d9ac98fb83b0cfc` |
| `review-reports/AUDIT-06-FOLLOW-UP-CLAUDE-MANDATE.md` | `a212531db5409ab161e24477f1c9e0321323f905` |
| `docs/DECISIONS.md` | `40a4462b7d1e9df26418182b56ab045ca82eff09` |
| `app-docs/pos.md` | `251f43de2956ec1f7719989f09cc8f38119a20bd` |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` |
| `app-docs/commerce.md` | `7eb94a834e3c3e10b3ad070c015b04323420dfe4` |
| `app-docs/cart.md` | `519d93f4e51592a88d6ae8343ec2879681b9acc7` |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` |
| `app-docs/audit.md` | `0cff0191d9a23b202afbaa20bdde572c589169e9` |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16e0e5e335d3b781` |
| `app-docs/reviews.md` | `e1c20ecd71feb3c45c86c465572d6709a5b666ac` |
| `app-docs/advertising.md` | `8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e` |

Additional documents already opened during the same review include `app-docs/accounts.md`, `geo.md`, `organizations.md`, `verification.md`, `media_assets.md`, `stores.md`, and `notifications.md`; their exact SHAs must be re-fetched and recorded before relying on detailed claims from them.

## 7. Next review sequence

1. Extract the complete list of 54 relationships labelled confirmed from the primary report.
2. Revalidate them in small batches, checking consumer and provider documents and capturing exact source SHAs.
3. For each relationship, record one of: direct and documented; documented but mediated; scenario-dependent; direction/contract unclear; hypothesis/insufficient evidence.
4. Complete the K-01..K-13 and C-01..C-12 review, including graph counts and duplicate directed pairs.
5. Reconcile every proposed correction with the primary report and Claude follow-up.
6. Present a consolidated owner assessment for explicit approval.
7. Only after owner approval, prepare any official updates on `main`. AUDIT-07 remains blocked until AUDIT-06 is completed and accepted.

## 8. Decision log

| Item | Status |
|---|---|
| Use a dedicated working branch for interim AUDIT-06 notes | Approved by owner |
| Create this initial working assessment file | Approved by owner |
| Accept any graph correction or module dependency change | Not approved |
| Change official architecture/module documents | Not approved |
| Merge this branch into `main` | Not approved |
| Start AUDIT-07 | Not approved; blocked pending AUDIT-06 completion |


## 9. Revalidation batch 1 — first 10 confirmed relationships

**Review method:** Both consumer and provider module documents were checked where applicable. “Supported” means the direction and domain responsibility are evidenced; it does not authorize direct table access or settle the implementation-level API/event contract.

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-001 | accounts → geo | Supported, with contract details open | `accounts.md` describes address validation and use of a shared location helper; `geo.md` §3.1 explicitly says Accounts may use Geo for required location services while retaining ownership of personal addresses. This supports the consumer-to-provider direction. The exact service boundary and whether all address operations need Geo remain open. |
| E-004 | organizations → accounts | Supported | `organizations.md` assigns person identity/account ownership to Accounts and organization membership to Organizations; its module communication section explicitly consumes the authoritative person identity through a defined contract. |
| E-009 | verification → organizations | Supported | `organizations.md` says Verification receives organization and related membership references for review; `verification.md` distinguishes the verification case from ownership of organization and membership records. The exact contract/result shape remains open. |
| E-010 | verification → media_assets | Supported | `verification.md` distinguishes the evidence file reference from the verification case; Media Assets owns the file, technical metadata, and file lifecycle. The edge must not imply that Verification owns or mutates the asset itself. |
| E-011 | verification → stores | Supported, scenario-based | `verification.md` and `stores.md` establish that eligibility/approval outcomes from Verification inform Stores' operational decisions. Stores retains its own operational status; the edge is not a transfer of that status or ownership. |
| E-013 | verification → notifications | Supported | `notifications.md` §5 explicitly identifies Verification as the source of case/document/result/expiry-related notification requests; Notifications handles delivery and does not own verification state. |
| E-015 | stores → organizations | Supported | `stores.md` §§1, 3 and 6 require each active seller business/store to be associated with an Organization and consume organization identity through a stable identifier/contract. Organizations retains ownership of the organization and memberships. |
| E-016 | stores → verification | Supported, scenario-based | `stores.md` §§2, 5 and 6 says a store's category assignment is owned by Stores but additions/changes must pass Verification review before becoming valid for B2B eligibility; Verification owns the review/approval decision. This is a distinct direction and responsibility from E-011. |
| E-017 | stores → geo | Supported | `stores.md` §§2 and 6 assigns operational store/branch locations and service areas to Stores and explicitly identifies Geo as the provider of geographic data and capabilities. |
| E-019 | stores → media_assets | Supported, with split ownership | `media_assets.md` §“ارتباط با Stores” assigns the file, derivatives, technical metadata and technical lifecycle to Media Assets, while Stores owns the semantic association of a logo with a store/branch and its profile role. Coordination must use explicit contracts. |

### Batch 1 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/accounts.md` | `ecdffbd031ba68141a93c9c60312278d773d700d` |
| `app-docs/geo.md` | `7a6e29a258506250dbd64e502c6f8fbced12a8f9` |
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` |
| `app-docs/media_assets.md` | `b7a1b18375aa42072fc6e1c96d6a7230585ede64` |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` |
| `app-docs/notifications.md` | `f6f2a938bd01490b66ca270720143d6788f881da` |

**Batch 1 disposition:** 10/10 relationships supported at the domain-responsibility/direction level. No architecture decision or official module document is changed by this assessment. The open API/event details are not blockers for classifying the edges as supported.



## 10. Revalidation batch 2 — next 10 confirmed relationships

**Review method:** Consumer/provider module documents were re-read on the working branch. The assessment separates a supported domain interaction from whether it is mandatory in every channel or scenario. A confirmed interaction does not imply direct table access.

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-020 | catalog → measurement | Supported | `catalog.md` §2.6 explicitly says Catalog may use a specific published Measurement Unit Revision; `measurement.md` identifies standard units, dimensions and conversion rules as its ownership. Catalog owns product sales/package units; Measurement owns standard physical units. |
| E-021 | catalog → media_assets | Supported | `catalog.md` assigns semantic attachment of media to Product/Variant revisions to Catalog; `media_assets.md` §“ارتباط با Catalog” confirms Media Assets owns the physical file and technical lifecycle while Catalog owns the relation to its exact revision. |
| E-036 | search → reviews | Supported, optional/contract-dependent | `search.md` §3.5 explicitly permits Search to consume review summaries/derived signals for filtering or ranking if needed and after a contract is defined; Reviews retains ownership. This is not a mandatory dependency for all search requests. |
| E-040 | advertising → payments | Supported, conditional on paid charges | `advertising.md` says Payments owns the advertising charge transaction and Advertising consumes payment status/result through a contract; `payments.md` explicitly includes advertising cost as a payment subject. This interaction applies when an advertising payment is due, not to every advertising operation. |
| E-045 | commerce → inventory | Supported, scenario/channel-dependent; reservation remains separate | `commerce.md` says Commerce owns Offer status/conditions and consumes availability results from Inventory; `inventory.md` owns physical stock, availability and reservation. This supports an availability interaction for eligible/online Offer flows, but does not establish that Commerce owns or initiates reservation. Availability and reservation must remain separate edges/contracts. |
| E-050 | pricing → store_promotion | Supported | `pricing.md` assigns calculation/execution of price and discount results to Pricing; `store_promotion.md` explicitly provides seller promotion rules to Pricing for calculation. Store Promotion owns eligibility/rules, not price calculation. |
| E-051 | pricing → platform_promotions | Supported | `pricing.md` assigns calculation to Pricing; `platform_promotions.md` explicitly provides platform-funded promotion rules to Pricing. Platform Promotions owns campaign/rules and funding source, not calculation. |
| E-052 | store_promotion → commerce | Supported, Marketplace-only/optional by channel | `store_promotion.md` explicitly consumes Offer reference data and offer conditions from Commerce only for Marketplace-channel eligibility; it says this dependency is not required for POS, where Business Item information comes from Inventory. The edge must remain channel-qualified and must not imply that POS requires Commerce Offer. |
| E-060 | b2b → commerce | Supported | `b2b.md` says B2B evaluates Offer eligibility and consumes offer/conditions from Commerce through a contract; Commerce owns Offer and non-price commercial conditions (minimum/maximum, step, packaging, seller credit terms). B2B owns buyer qualification and trade rules, not Offer data. |
| E-062 | b2b → stores | Supported | `b2b.md` explicitly assigns business activity categories to Stores and says B2B consumes approved categories to evaluate category matching and access; `stores.md` confirms it owns category assignments and Verification approves changes. B2B owns the matching/eligibility rule, not the category source data. |

### Batch 2 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/catalog.md` | `fdd0bcbb06d5d81fc055d7bfec12cc5c956f6903` |
| `app-docs/measurement.md` | `350ce9f0b3bf38c28f3a52b8d8fe942c402d4a0f` |
| `app-docs/media_assets.md` | `b7a1b18375aa42072fc6e1c96d6a7230585ede64` |
| `app-docs/search.md` | `d4085c4524ef0b9e2a57eb1b75cc9ff80c396326` |
| `app-docs/reviews.md` | `e1c20ecd71feb3c45c86c465572d6709a5b666ac` |
| `app-docs/advertising.md` | `8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e` |
| `app-docs/payments.md` | `9c12fc8f0135442654371568bb06a64f5d795014` |
| `app-docs/commerce.md` | `7eb94a834e3c3e10b3ad070c015b04323420dfe4` |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` |
| `app-docs/platform_promotions.md` | `d82dcb22f1bb1deb85dcc22834c528c899b3cef3` |
| `app-docs/b2b.md` | `231cbdc9fb284e904d7ffbd2ff324817ab73db8d` |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` |

**Batch 2 disposition:** 10/10 relationships are supported at the domain-responsibility/direction level, with explicit channel/scenario qualifications for E-036, E-040, E-045 and E-052. No new architecture decision is made. The Commerce–Inventory availability interaction does not resolve who initiates or owns reservation.



## 11. Revalidation batch 3 — next 10 confirmed relationships

**Review method:** The source module documents were re-read on the working branch. The classification validates the domain interaction and direction separately from any unapproved implementation detail. In particular, availability checks are not treated as reservations.

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-063 | b2b → verification | Supported | `b2b.md` §§30–41 requires both sides of a B2B relationship to have valid business qualification and says Verification owns qualification review and category-change approval; B2B consumes the approved qualification state for eligibility. Verification decides qualification; B2B applies the trade-access rule. |
| E-064 | b2b → organizations | Supported | `b2b.md` §§19–23 and 46–51 distinguishes B2B commercial cooperation from organizational membership and consumes organization identity/membership references; `organizations.md` explicitly provides organization and membership data to B2B. The edge must not imply B2B creates or modifies organizational membership. |
| E-070 | cart → inventory | Supported for availability; reservation by Cart is not established | `cart.md` explicitly consumes availability and says reserve/release requests are only “if approved by design”; `inventory.md` explicitly assigns Cart availability checks but states Cart does not create or own reservations. The edge is valid for availability checks. Any Cart-initiated reservation remains unapproved/open and must not be inferred from this edge. |
| E-071 | cart → b2b | Supported, optional/scenario-dependent | `cart.md` explicitly consumes B2B eligibility/cooperation results to display purchaseability of wholesale Offers and prepare Checkout. Final validation remains with Orders/B2B at order acceptance; Cart does not own qualification or cooperation rules. |
| E-072 | cart → orders | Supported | `cart.md` explicitly sends Checkout request and selected items to Orders; `orders.md` says Cart converts the customer's cart/selections into a Checkout request and Orders owns the persisted order and final Snapshot. The interaction is a clear handoff; Cart does not own order lifecycle. |
| E-075 | orders → accounts | Supported | `orders.md` explicitly consumes customer identity and controlled access to the personal address book; Orders stores the selected destination details as an immutable order Snapshot and does not own the address book. `accounts.md` confirms personal address book ownership remains in Accounts. |
| E-076 | orders → organizations | Supported, access-control scenario | `orders.md` explicitly consumes organization identity, membership and roles to control business-member access to relevant seller orders; `organizations.md` owns those records and provides the membership/permission contract. Orders remains responsible for authorization within its own order resources. |
| E-080 | orders → pricing | Supported | `orders.md` explicitly consumes accepted Offer/commercial conditions and price components from Commerce/Pricing for the order Snapshot; `pricing.md` identifies Orders as a consumer of price/discount results and requires accepted price components to be preserved in the Snapshot. |
| E-083 | orders → b2b | Supported, only for B2B orders | `orders.md` explicitly receives B2B buyer qualification, valid cooperation and wholesale purchase eligibility before accepting a B2B order; `b2b.md` states the domain decision must be available to the order process before finalization. B2B owns eligibility rules; Orders owns order lifecycle. |
| E-084 | orders → inventory | Supported; reservation orchestration details remain open | `orders.md` explicitly coordinates reservation, release and inventory effects through an Inventory contract; `inventory.md` says Orders coordinates creation, confirmation and release of reservations while Inventory owns stock/reservation truth. The interaction is supported, but exact trigger, timing, idempotency, failure recovery and state transition details remain open. |

### Batch 3 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/b2b.md` | `231cbdc9fb284e904d7ffbd2ff324817ab73db8d` |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` |
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` |
| `app-docs/cart.md` | `519d93f4e51592a88d6ae8343ec2879681b9acc7` |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` |
| `app-docs/orders.md` | `634306158852f2ae9d8c06afd27fe7e2846f1e62` |
| `app-docs/accounts.md` | `ecdffbd031ba68141a93c9c60312278d773d700d` |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` |

**Batch 3 disposition:** 10/10 relationships are supported at the domain-interaction/direction level. E-070 is confirmed only for availability checking; it does not confirm reservation initiation by Cart. E-084 is confirmed for Orders–Inventory reservation coordination, while the operational contract remains open. E-071 and E-083 are limited to B2B scenarios. No new architecture decision is made.



## 12. Revalidation batch 4 — next 10 confirmed relationships

**Review method:** Re-read the current source documents for both sides of each relationship. The assessment below validates the documented domain interaction and its direction; it does not imply direct database access or that every interaction is mandatory in every business scenario.

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-085 | orders → payments | Supported | `orders.md` identifies Payments as the owner of payment/refund transactions and says Orders receives transaction status/reference and coordinates the payment outcome; `payments.md` confirms Orders owns the order and accepted amount while Payments owns payment attempts, transactions and provider results. The dependency is for Marketplace/platform payment flows, not a transfer of order ownership. |
| E-086 | orders → logistics | Supported | `orders.md` says Orders coordinates delivery execution while Logistics owns missions and physical transport; `logistics.md` says Orders remains owner of order lifecycle and must receive valid delivery results from Logistics. This is a coordination relationship with distinct state ownership, not one shared lifecycle. |
| E-091 | orders → notifications | Supported, event/notification-dependent | `orders.md` provides selected order lifecycle events for notification; `notifications.md` confirms Orders is the source of order events and Notifications owns message preparation, delivery attempts and delivery records. Notifications must not change order state. |
| E-094 | payments → notifications | Supported, event/notification-dependent | `payments.md` explicitly includes Notifications for informing recipients of valid payment/refund outcomes; `notifications.md` confirms Payments is authoritative for transaction outcomes and Notifications only communicates those outcomes. Notifications is not a payment verifier or transaction owner. |
| E-098 | settlements → payments | Supported | `settlements.md` §4.1 and §5 explicitly receive valid payment/refund transaction information from Payments and allocate it to obligations; `payments.md` confirms Payments owns the transaction while Settlements owns obligations, allocations, balances and settlement status. Successful payment alone does not mean settlement is complete. |
| E-099 | settlements → logistics | Supported, conditional on courier/transport obligations | `settlements.md` §4.6 says verified delivery and mission-performance data from Logistics provide the operational basis for courier obligations; `logistics.md` confirms it owns mission/delivery evidence while Settlements calculates and maintains the resulting financial obligation. This does not make every Logistics activity a settlement event. |
| E-116 | inventory → measurement | Supported, where standardized quantities/conversions are needed | `measurement.md` owns standard units, dimensions, revisions and valid conversions; `inventory.md` requires quantities and movements to use a clear product-unit contract and explicitly lists Measurement as a reference dependency. Inventory consumes standardized measurement capability; it must not redefine standard units or conversion rules. |
| E-118 | inventory → stores | Supported, optional/scenario-dependent | `inventory.md` uses Stores for business/store context; `stores.md` owns stores and branches and says any warehouse-to-store/branch association is established through identifiers and contracts, while Inventory owns warehouses and stock. The edge is valid when the business/branch context or an explicit association is needed; it is not evidence that Stores owns inventory or that every Inventory deployment requires a Marketplace Store. |
| E-119 | inventory → catalog | Supported, optional by business/Marketplace connection; required for Marketplace listing linkage | `inventory.md` says a Business Item may be operated locally without a Catalog link, but connection to an approved Catalog product is required if the business lists that item in Marketplace; `catalog.md` owns reference product identity while Inventory owns the Business Item and stock. The original matrix's blanket “mandatory” label is too broad; the dependency is conditional on the online Marketplace channel. |
| E-121 | pos → inventory | Supported, required for integrated POS + Inventory sales | `pos.md` says POS sends the finalized in-person sale effect to Inventory through a contract and forbids direct table changes; `inventory.md` says POS reports physical-sale effects and Inventory remains the stock/movement source of truth. This interaction is central to the integrated POS + Inventory product, while ownership of the sale stays with POS and ownership of stock stays with Inventory. |

### Batch 4 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/orders.md` | `634306158852f2ae9d8c06afd27fe7e2846f1e62` |
| `app-docs/payments.md` | `9c12fc8f0135442654371568bb06a64f5d795014` |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16e0e5e335d3b781` |
| `app-docs/notifications.md` | `f6f2a938bd01490b66ca270720143d6788f881da` |
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` |
| `app-docs/measurement.md` | `350ce9f0b3bf38c28f3a52b8d8fe942c402d4a0f` |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` |
| `app-docs/catalog.md` | `fdd0bcbb06d5d81fc055d7bfec12cc5c956f6903` |
| `app-docs/pos.md` | `251f43de2956ec1f7719989f09cc8f38119a20bd` |

### Batch 4 disposition

**10/10 relationships are supported** at the documented domain-interaction level. Three classifications need explicit qualification in the final graph/report: E-099 is limited to courier/transport obligations; E-118 is conditional on business/store/branch context; E-119 is optional for local-only Business Items but required to link an item for Marketplace listing. E-121 is a core integration contract for the integrated POS + Inventory product. No new architecture decision is made.


## 13. Revalidation batch 5 — next 10 confirmed relationships

**Review method:** Re-read both source documents for each relationship on the working branch. This batch found two material overstatements in the original “confirmed” set: E-123 and E-135 do not establish direct edges in the dependency graph. A domain concept may be financially or operationally related without being a direct module dependency.

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-122 | pos → pricing | Supported | `pos.md` identifies Pricing as the source of valid in-person sale prices/discount results and requires POS to preserve the accepted price in the sale Snapshot; `pricing.md` explicitly lists POS as a consumer of in-person pricing results. This is a direct domain dependency for POS sale calculation. |
| E-123 | pos → store_promotion | **Direct edge not supported; mediated path identified** | `pos.md` states POS obtains price and permitted discount results from Pricing. `pricing.md` says Pricing consumes valid seller-promotion rules from Store Promotion, while `store_promotion.md` says POS consumes permitted discounts and Pricing executes calculation. The documented path is POS → Pricing → Store Promotion; it does not establish a direct POS → Store Promotion dependency. Preserve the business relationship, but remove/downgrade E-123 as a direct graph edge unless a distinct direct contract is later documented. |
| E-124 | pos → organizations | Supported | `pos.md` says POS does not own organization identity/membership and relies on organizational membership/permissions for operational access; `organizations.md` explicitly lists POS as a consumer of organization identifiers and membership/permission contracts. This is an access-control dependency, not ownership of membership by POS. |
| E-125 | pos → measurement | Supported | `pos.md` consumes valid units/conversions for in-person sale quantities; `measurement.md` explicitly states POS uses the standard measurement contract and must not duplicate standard units or conversion logic. |
| E-127 | pos → stores | Supported, optional Marketplace/store-context scenario | `pos.md` says Business Management Suite can operate without Marketplace membership and that POS/Inventory use store/branch identifiers only when connected to Marketplace; `stores.md` confirms it owns store/branch operational records and POS consumes their identifiers/contracts for configuration and in-person operations. Do not model this as mandatory for standalone local business use. |
| E-133 | platform_accounting → returns | Supported, conditional on platform-company accounting impact | `platform_accounting.md` §4.3 says valid Orders/Returns information may be consumed through contracts as input to financial calculations and accounting entries; `returns.md` confirms Returns owns the return decision/workflow while platform_accounting records only the platform company's accounting effects. This edge applies only where a return creates an accounting effect belonging to the platform; it does not transfer return workflow ownership. |
| E-135 | platform_accounting → platform_promotions | **Direct edge not established; source data is mediated** | `platform_promotions.md` owns platform-funded campaigns and requires the platform-funded share to be identified in the order calculation/Snapshot. `platform_accounting.md` records platform-company accounting effects from valid source data and explicitly says it does not own campaigns or access Platform Promotions' internal data directly. The reviewed evidence points to accounting consuming the financial effect from transaction/order source data, not a proven direct dependency on the campaign module. Retain the conceptual financial relationship, but do not count E-135 as a confirmed direct edge without a documented direct contract. |
| E-140 | logistics → stores | Supported | `logistics.md` consumes operational store/branch and pickup/drop-off point information; `stores.md` explicitly provides pickup/delivery point data for Logistics. Stores owns location records; Logistics owns physical transport operations. |
| E-141 | logistics → accounts | Supported | `logistics.md` consumes courier identity/account references while owning only the operational courier profile and mission readiness; `accounts.md` owns person identity and user account. Logistics must use the Accounts contract rather than duplicate identity data. |
| E-142 | logistics → organizations | Supported, conditional on fleet-affiliated courier | `organizations.md` says an independent courier does not require organizational membership, while a courier working through a transport company/fleet is connected through Membership; `logistics.md` consumes organizational membership references where applicable. This is a valid conditional edge, not a universal prerequisite for every courier. |

### Batch 5 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/pos.md` | `251f43de2956ec1f7719989f09cc8f38119a20bd` |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` |
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` |
| `app-docs/measurement.md` | `350ce9f0b3bf38c28f3a52b8d8fe942c402d4a0f` |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` |
| `app-docs/platform_accounting.md` | `dea10100ee5d886aba4df47d44d1f33407c45d95` |
| `app-docs/returns.md` | `bca30275546e60cb39db094120ec326d65480c22` |
| `app-docs/platform_promotions.md` | `d82dcb22f1bb1deb85dcc22834c528c899b3cef3` |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16e0e5e335d3b781` |
| `app-docs/accounts.md` | `ecdffbd031ba68141a93c9c60312278d773d700d` |

### Batch 5 disposition

**8/10 relationships are supported as direct or explicitly conditional domain dependencies.** E-123 and E-135 are not validated as direct edges: E-123 is mediated through Pricing; E-135's accounting effect is evidenced through transaction/order source data rather than direct access to Platform Promotions. These two rows require graph/report reclassification, not a new architecture decision. E-127 and E-142 are conditional and must not be presented as universal mandatory dependencies.


## 14. Revalidation batch 6 — final 4 confirmed relationships

| ID | Relationship | Outcome | Evidence and qualification |
|---|---|---|---|
| E-143 | logistics → verification | Supported, conditional on courier/vehicle eligibility checks | `logistics.md` states that Verification owns document review and eligibility for persons/vehicles, while Logistics consumes the authoritative eligibility result for operational readiness and must not own or duplicate the verification record. `verification.md` establishes the independent eligibility domain and the need to publish a result to operational modules. The dependency is conditional on the relevant courier/vehicle and operation; Logistics remains owner of mission readiness and dispatch. |
| E-144 | logistics → geo | Supported | `logistics.md` identifies Geo as the provider of shared geographic data and location services consumed by Logistics. `geo.md` defines common geographic/location capabilities. This supports a domain dependency, but does not imply that Geo already provides road-network routing, traffic-aware ETA, or multi-stop route optimization; the reviewed Geo evidence distinguishes direct-distance calculation from full routing. |
| E-145 | logistics → inventory | Supported as a conditional coordination contract; operational trigger remains open | `logistics.md` explicitly says Logistics records physical pickup/Custody evidence, while Inventory owns stock, reservations, release, and definitive inventory movements. A physical handoff alone is not an inventory movement; any required stock effect must be coordinated with Inventory through a contract. This validates the coordination relationship, not an unconditional direct stock update at pickup. The exact event, timing, idempotency, and cases that require an Inventory effect remain open. |
| E-161 | support → settlements | Supported, optional/referral scenario | `support.md` says Support may manage a financial dispute or inquiry while Settlements remains the authoritative owner of obligations, balances, and settlement discrepancies. `settlements.md` explicitly describes Support as handling the case, communications, evidence, and follow-up while Settlements owns the financial discrepancy and status. This is a valid optional collaboration/referral dependency; Support must not determine or overwrite financial status. |

### Batch 6 source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16e0e5e335d3b781` |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` |
| `app-docs/geo.md` | `7a6e29a258506250dbd64e502c6f8fbced12a8f9` |
| `app-docs/support.md` | `dc858e984844c236745d532c670458f22a310148` |
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` |

### Batch 6 disposition

All 4 rows are supported at the domain-interaction level. E-143 and E-145 are conditional/scenario-based; E-145's operational trigger and stock-effect contract remain open. E-161 is an optional case-referral relationship, not transfer of financial ownership to Support.

**Confirmed-row revalidation complete: 54/54 rows reviewed across six batches.** This does not mean all 54 are accepted as direct graph edges: E-123 and E-135 were found to be unsupported as direct dependencies and require reclassification; conditional and mediated relationships must retain their qualifications. The next step is a consolidated reconciliation of the 54 rows against the graph, plus separate completion of K-01..K-13, C-01..C-12, unknown U-xx relations, and structural graph checks. No owner decision or official architecture change is implied by this working assessment.


## 15. Independent assessment of conceptual relationships K-01…K-13

**Scope and interpretation:** The K-series in the Claude report is placed in a conceptual view, not the module dependency matrix. Revalidation confirms that these entries are not all “prerequisites” in the architectural/dependency sense. Most are relationships between domain concepts/entities. They must not be counted as module-to-module dependency edges or used to infer Django app boundaries. The separate P-01…P-07 list in the report is the actual list of conceptual prerequisites/open design topics.

| ID | Conceptual relationship | Independent assessment | Remaining uncertainty / correction |
|---|---|---|---|
| K-01 | Offer ↔ Catalog Product/Variant | Valid conceptual association for Marketplace listing; not proven as a direct Offer→CatalogVariant record. The online path requires an approved Catalog product, while the Business Item also has its own Catalog association. | Exact reference path, target level (Product vs Variant), cardinality, and snapshot/revision pinning remain open. Do not depict a definitive direct foreign-key-like edge. |
| K-02 | Offer ↔ Business Item | Valid business relationship in the Marketplace online-sale path, but the mapping is explicitly unresolved. | Owner, identifier/key, cardinality, and whether the relationship is persisted by Commerce, Inventory, or coordinated elsewhere remain open. Keep as an unresolved mapping, not a confirmed dependency. |
| K-03 | Business Item ↔ Catalog Product | Confirmed optional mapping. Inventory owns the Business Item; Catalog owns public product identity. A local-only Business Item may exist without Catalog mapping; Marketplace listing requires mapping to an approved Catalog product. | Exact mapping record/ownership and variant-level precision remain open. |
| K-04 | Reservation ↔ Business Item | Confirmed domain relationship owned by Inventory. Reservation concerns the Business Item's stock, not an Offer-owned stock record. | Initiator, reservation point, lifecycle timing, idempotency, and orchestration between Cart/Orders/Commerce/Inventory remain open. |
| K-05 | Store Order ↔ Customer Order | Confirmed structural relationship: Store Orders are the seller-specific components of a Customer Order. | Exact aggregate/data representation and lifecycle coordination are design details; do not infer a finalized schema. |
| K-06 | Shipment ↔ Store Order | Confirmed conceptual association: Logistics creates/owns shipment commitments for the seller-side fulfillment of an order. | One-to-one vs one-to-many cardinality and split/partial-shipment rules remain open. |
| K-07 | Mission ↔ Shipment | Confirmed grouping concept: a Mission may group multiple Shipments for operational execution. | Grouping constraints, compatibility rules, creation timing, and whether a Shipment can be regrouped/reassigned remain open. |
| K-08 | Assignment ↔ Mission | Confirmed relationship: Assignment records a courier's acceptance/assignment to a Mission. Assignment is distinct from the Mission and is not proof of physical pickup. | Assignment cardinality, reassignment, competing acceptance, and state machine remain design topics. |
| K-09 | Custody ↔ Shipment | Confirmed conceptual association: Custody records physical possession/responsibility evidence in the shipment journey. | Exact aggregate linkage and event cardinality need detailed design. Custody evidence must not be conflated with inventory movement; Logistics explicitly says pickup/Custody alone does not change stock. |
| K-10 | Payment Transaction ↔ Customer Order | Confirmed business association: Payments manages transactions whose subject may be a Marketplace order; Orders retains the order and payment references/status coordination. | Multi-store order/payment structure, one-to-many attempts, split/combined transactions, and parent-vs-store-order reference model remain open. |
| K-11 | Settlement Obligation ↔ Store Order / return result / delivery | Confirmed that obligations can be based on valid commercial/order, return, and delivery facts. | The original single edge to Store Order is incomplete. Represent separate source relationships to order/seller obligation, approved return financial effect, and delivery/courier performance as applicable. Settlements owns the obligation; source modules retain their domain facts. |
| K-12 | Service permit / Marketplace connection state | The grouped concept is not sufficiently defined and has no confirmed single owner. Evidence distinguishes at least the online-selling authorization/eligibility, actual Marketplace connection state, and Advertising availability after connection. | Split the concepts and resolve U-18…U-21 individually. Do not create a generic Permit entity or assign it to Verification/Stores/Commerce without an explicit owner decision. |
| K-13 | Delivery policy / fee quote / payer rule / delivery remuneration | The grouped node combines distinct concepts and is not a valid single domain entity. Existing U-01…U-08 and U-10…U-11 indicate multiple consumers/providers and unresolved ownership. | Separate seller delivery policy/eligibility, delivery-fee calculation/quote, quote/order Snapshot, payer rule/financial obligation, actual collection/payment flow, and courier remuneration. D-009 establishes that delivery fee collected from customer/seller and courier remuneration are distinct amounts; it does not settle all owners or calculation rules. |

### Key evidence and source blob SHAs

| Source path | Blob SHA |
|---|---|
| `app-docs/commerce.md` | `7eb94a834e3c3e10b3ad070c015b04323420dfe4` |
| `app-docs/catalog.md` | `fdd0bcbb06d5d81fc055d7bfec12cc5c956f6903` |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` |
| `app-docs/orders.md` | `634306158852f2ae9d8c06afd27fe7e2846f1e62` |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16e0e5e335d3b781` |
| `app-docs/payments.md` | `9c12fc8f0135442654371568bb06a64f5d795014` |
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` |
| `app-docs/returns.md` | `bca30275546e60cb39db094120ec326d65480c22` |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` |
| `docs/DECISIONS.md` | `40a4462b7d1e9df26418182b56ab045ca82eff09` |
| `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` | `9393e68b3da327eef7e498a3cb43b4c2548e691d` |
| `review-reports/06-module-dependency-graph-review.md` | `aae1674a88035731933996897d9ac98fb83b0cfc` |

### K-series disposition

- K-01…K-11: retain as conceptual domain relationships, with the qualifications and open cardinalities above; do not count them as module dependency edges.
- K-12 and K-13: split into separately defined concepts and unresolved ownership/contract questions; do not retain either as a single generic node/edge.
- The report's actual prerequisite questions P-01…P-07 should be handled separately from K-01…K-13. Several K relationships are evidence relevant to P-01, P-05, P-06 and P-07, but they are not themselves the prerequisite list.
- No new architecture decision is made here. This is a working assessment for owner review only.


## 16. Independent assessment of conceptual prerequisites P-01…P-07

The P-series is distinct from K-01…K-13. These are cross-cutting design prerequisites/open questions, not module dependency edges. Their value is to identify which contracts or workflows cannot be finalized until a shared concept is clarified.

| ID | Prerequisite | Independent assessment | Status / next clarification |
|---|---|---|---|
| P-01 | Identity/mapping model for Business Item, Offer, and Catalog product | Valid and important prerequisite for online listing, search, checkout, inventory availability, and price/promotion eligibility. D-052 establishes the channel rules: Business Item can exist independently; Marketplace listing requires an approved Catalog mapping and a valid Offer. | **Partially resolved.** Business Item and Offer ownership is clear (Inventory and Commerce respectively); Catalog owns public product identity. The persisted mapping, key/owner, Product vs Variant target, cardinality, and snapshot/revision semantics remain open (U-12…U-17). |
| P-02 | Service permission / Marketplace connection | Valid prerequisite for enabling Marketplace-only capabilities, but the phrase combines distinct states. D-047/D-050 distinguish the additional online-selling authorization from local business operations; D-036 makes Advertising access conditional on a valid Marketplace connection. | **Open; must be decomposed.** Distinguish business eligibility/online-sales authorization, actual connection/activation state, store public-registration/publication state, and feature-specific access such as Advertising. U-18…U-21 do not establish one owner or one record. Do not assign all of these to Verification, Stores, Commerce, or Organizations without an owner decision. |
| P-03 | Platform staff identity and authorization model | Valid cross-cutting prerequisite for privileged operations in Catalog, Verification, Support, Audit, Promotions, and Advertising. It is distinct from customer identity and from business-organization Membership/roles. Existing module-local roles/permissions and legacy Django staff flags do not establish a single approved platform-staff model. | **Open.** Define staff identity source, role/permission ownership, scope/delegation, module-local policy boundaries, and auditability. U-22…U-27 remain unresolved; do not assume Organizations owns platform staff authorization. |
| P-04 | Local/central data boundary and inventory source of truth | Valid prerequisite for integration and synchronization contracts between local POS/Inventory and central Marketplace capabilities. D-047 and D-048 already approve the high-level boundary: local operational continuity for both business types; local-only Inventory for physical-only businesses; central services for shared identity/organization/measurement/pricing; selective synchronization after online authorization. | **High-level decision approved; technical design open.** Remaining items include exact replicated data, authoritative fields per context, synchronization direction, offline behavior, conflict handling, versioning, and reservation consistency. This is not a reason to make POS/Inventory depend on live central responses for every local operation. |
| P-05 | Delivery concepts: seller policy, fee quote, payer rule, courier remuneration | Valid prerequisite, but the original label is too compressed. U-01…U-08 and U-10/U-11 concern different consumers/providers and should not be represented as one delivery dependency. | **Partially resolved.** D-009 confirms that the delivery fee is collected from the customer or seller before transport according to scenario, while courier remuneration is paid by the platform after confirmed final delivery; these are distinct amounts. Seller delivery policy/eligibility, quote calculation, quote Snapshot, payer determination, collection/payment transaction, refund treatment, and courier remuneration calculation/obligation require separate ownership and contracts. |
| P-06 | Reservation point and initiator | Valid prerequisite for checkout/order/inventory consistency. Inventory owns reservation and stock truth; Cart checks availability before checkout; Orders coordinates reservation/release through a contract. Commerce consumes availability and reservation capabilities but does not own stock. | **Open.** Identify the authoritative initiator, reservation timing (cart/checkout/order acceptance/payment), expiry/release rules, idempotency, partial fulfillment, and failure compensation. Do not infer Cart owns reservation merely because it checks availability. |
| P-07 | Order state machine and Shipment/Store Order relationship | Valid prerequisite for the fulfillment workflow. Orders owns Customer Order and Store Order lifecycles; Logistics owns Shipment, Mission, Assignment, and Custody/physical delivery evidence. | **Partially resolved.** Customer Order and Store Order are distinct; Shipment/Mission/Assignment/Custody are distinct. D-006 explicitly leaves Shipment-to-Store-Order cardinality, multiple Shipments, Mission grouping, and failure/stop/cancel effects on order lifecycle open. Define the state ownership and cross-module events before finalizing E-086/E-139 and fulfillment sequence. |

### P-series source blob SHAs

| Source path | Blob SHA |
|---|---|
| app-docs/accounts.md | ecdffbd031ba68141a93c9c60312278d773d700d |
| app-docs/organizations.md | ecd8ea0abd29281ae01ee97b93a519662f34e884 |
| app-docs/platform_promotions.md | d82dcb22f1bb1deb85dcc22834c528c899b3cef3 |
| app-docs/advertising.md | 8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e |
| app-docs/support.md | dc858e984844c236745d532c670458f22a310148 |
| app-docs/audit.md | 0cff0191d9a23b202afbaa20bdde572c589169e9 |
| app-docs/verification.md | 648a59f0fc81e16f5ea58367af2da05fe9239b90 |
| app-docs/pos.md | 251f43de2956ec1f7719989f09cc8f38119a20bd |
| app-docs/cart.md | 519d93f4e51592a88d6ae8343ec2879681b9acc7 |
| app-docs/measurement.md | 350ce9f0b3bf38c28f3a52b8d8fe942c402d4a0f |
| app-docs/commerce.md | 7eb94a834e3c3e10b3ad070c015b04323420dfe4 |
| app-docs/inventory.md | 952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c |
| app-docs/orders.md | 634306158852f2ae9d8c06afd27fe7e2846f1e62 |
| app-docs/logistics.md | 1a5bfbcb1549fbeafddb405f16e0e5e335d3b781 |
| app-docs/payments.md | 9c12fc8f0135442654371568bb06a64f5d795014 |
| app-docs/settlements.md | 8de4f6291c46a51a713a5bccf00b5f0999ea07e3 |
| app-docs/returns.md | bca30275546e60cb39db094120ec326d65480c22 |
| app-docs/pricing.md | 9872647094d41c381b3dba55afcb4e40d8070f6b |
| docs/DECISIONS.md | 40a4462b7d1e9df26418182b56ab045ca82eff09 |

### P-series disposition

- P-01 and P-05: partially resolved at domain level; detailed mapping/ownership/contracts remain open.
- P-02 and P-03: unresolved cross-cutting ownership and authorization questions.
- P-04: high-level boundary is already approved by D-047/D-048; technical synchronization design remains open.
- P-06: reservation owner is known (Inventory), but initiator and reservation point are unresolved.
- P-07: conceptual ownership boundaries are known; state machine and shipment cardinality/grouping remain unresolved.
- No new architecture decision is made here. These are working assessment findings for owner review.

## 17. Independent assessment of Composition relationships C-01…C-12

**Interpretation rule:** D-051 approves a shared API/Application Composition layer inside the Django Modular Monolith. It does not create a new Django app, data owner, or automatic mandatory dependency on every domain module. The C-series should be read as composition/use-case interactions, not as ordinary module-to-module domain dependency edges. Each relation must retain its scenario and evidence strength.

| ID | Original relation | Independent assessment | Disposition / qualification |
|---|---|---|---|
| C-01 | Composition → pricing | Supported explicitly. pricing.md names the Marketplace experience as a consumer of valid price/discount results through Pricing and related module contracts. | Retain as an explicit composition interaction. Conditional on experiences/use cases that display or calculate prices; not every API request. |
| C-02 | Composition → platform_promotions | Supported explicitly. platform_promotions.md states that the Marketplace experience applies/displays valid platform promotions through owner-module contracts and API/Application Composition. | Retain as an explicit, Marketplace-only interaction when a platform promotion applies. Pricing remains the calculation owner; Composition does not own promotion rules. |
| C-03 | Composition → advertising | Supported explicitly and directionally. advertising.md says the Marketplace experience consumes valid campaigns/placements through owner-module contracts and API/Application Composition. The wording in ARCHITECTURE_DESIGN_SEQUENCE §5 places the contract in Advertising's dependencies, which is consistent with Advertising exposing a capability to be consumed by Composition; it does not establish the reverse direction. | Retain Composition → Advertising. Remove/close the alleged direction conflict; do not add Advertising → Composition as a domain dependency. Interaction is conditional on ad-enabled Marketplace surfaces. |
| C-04 | Composition → search | Supported by the architecture sequence: Search identifies API/Composition and B2B experiences as consumers of search/retrieval. | Retain as a composition interaction for search-enabled experiences. Search remains owner of retrieval/indexing; Composition presents/combines results. |
| C-05 | Composition → catalog | Supported for a specific coordinated workflow, not as a universal dependency. D-050 and the Catalog/Inventory documentation require an approved Catalog mapping for Marketplace publication; Inventory explicitly assigns coordination of this precondition to API/Application Composition. | Retain as scenario-specific orchestration: validate/use approved Catalog product mapping before online publication. Do not mark as mandatory for local-only Business Items or ordinary POS. |
| C-06 | Composition → inventory | Supported for the same specific publication workflow. Inventory owns Business Item and stock truth; Composition coordinates the Catalog/Inventory/Commerce contracts for Marketplace publication. | Retain as scenario-specific orchestration, not a general requirement that every Composition request call Inventory. |
| C-07 | Composition → commerce | Supported for the same workflow. Commerce owns Offer and online commercial availability; a valid Offer is part of the Marketplace publication path. | Retain as scenario-specific orchestration. Offer is not a prerequisite for physical POS sales (D-052). |
| C-08 | Composition → catalog | Supported as a broader presentation/data-composition interaction by ARCHITECTURE_DESIGN_SEQUENCE §6.4, but it overlaps the same module pair as C-05 with a different stated purpose (displaying owner-held data rather than publication precondition). | Keep only if the graph explicitly distinguishes use-case/contract purpose. Otherwise merge into a single Composition–Catalog relation with multiple scenarios; do not count as a second independent dependency edge. |
| C-09 | Composition → stores | Supported as a broad presentation interaction by ARCHITECTURE_DESIGN_SEQUENCE §6.4: client experiences combine owner-held store data through Composition. | Retain as a presentation interaction, but not a domain dependency and not mandatory for all endpoints. Stores remains owner of store/branch data. |
| C-10 | Composition → commerce | Supported as a broad Offer-display interaction by ARCHITECTURE_DESIGN_SEQUENCE §6.4. It overlaps C-07's Commerce module pair but represents a different use case (Offer display vs publication orchestration). | Same treatment as C-08: merge by module pair unless the graph intentionally models distinct use-case edges and labels them clearly. |
| C-11 | Composition → cart | Plausible from the client/API boundary and Cart's user-facing role, but the reviewed evidence does not explicitly define a Composition-to-Cart contract or say all Cart access must pass through this named layer. | Keep as an inferred API/use-case interaction only; downgrade confidence and do not call it a confirmed dependency. Confirm the intended API boundary in detailed design. |
| C-12 | Composition → orders | Plausible from the client/API boundary and Orders' user-facing order/checkout workflows, but the reviewed evidence does not explicitly define a Composition-to-Orders contract or make this route mandatory. | Keep as an inferred API/use-case interaction only; downgrade confidence and do not call it a confirmed dependency. Confirm the intended API boundary in detailed design. |

### C-series findings

1. **No C-relation creates a new domain owner or Django app.** The Composition layer remains an interface/orchestration boundary under D-051.
2. **C-01…C-04 have explicit evidence** for the relevant Marketplace experiences, with scenario qualifications. C-03's supposed reverse-direction conflict is a reading error: Advertising exposes its capability; Composition consumes it.
3. **C-05…C-07 are a single coordinated publication scenario** spanning Catalog, Inventory, and Commerce. They are not three unconditional dependencies of the whole Composition layer.
4. **C-08 and C-10 overlap the module pairs in C-05 and C-07.** They can remain separate only if the graph explicitly represents distinct use cases/contracts; otherwise consolidate each module pair and list the separate scenarios under it. This is a graph-modeling choice, not a new architecture decision.
5. **C-09 is a supported presentation interaction** with Stores data, but its exact endpoint/use-case contracts remain for detailed design.
6. **C-11 and C-12 remain inferences.** A shared API boundary makes them plausible, but the reviewed sources do not prove the specific mandatory edges. They should not be counted among confirmed relationships.
7. These findings do not authorize a new API technology, folder layout, Django app, service contract, or direct database access. Those remain governed by D-051 and detailed design.

### C-series source blob SHAs

| Source path | Blob SHA |
|---|---|
| review-reports/06-module-dependency-graph-review.md | aae1674a88035731933996897d9ac98fb83b0cfc |
| docs/DECISIONS.md | 40a4462b7d1e9df26418182b56ab045ca82eff09 |
| docs/ARCHITECTURE.md | fe9bfec4acfd9e8e118aba21fdf30f3ed1622030 |
| docs/ARCHITECTURE_DESIGN_SEQUENCE.md | 9393e68b3da327eef7e498a3cb43b4c2548e691d |
| app-docs/pricing.md | 9872647094d41c381b3dba55afcb4e40d8070f6b |
| app-docs/platform_promotions.md | d82dcb22f1bb1deb85dcc22834c528c899b3cef3 |
| app-docs/advertising.md | 8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e |
| app-docs/search.md | d4085c4524ef0b9e2a57eb1b75cc9ff80c396326 |
| app-docs/catalog.md | fdd0bcbb06d5d81fc055d7bfec12cc5c956f6903 |
| app-docs/inventory.md | 952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c |
| app-docs/commerce.md | 7eb94a834e3c3e10b3ad070c015b04323420dfe4 |
| app-docs/stores.md | 65145f821e927ab475c8b492f804158daea4a98c |
| app-docs/cart.md | 519d93f4e51592a88d6ae8343ec2879681b9acc7 |
| app-docs/orders.md | 634306158852f2ae9d8c06afd27fe7e2846f1e62 |

**Status:** This section is a provisional independent assessment on the working branch. It does not amend the original AUDIT-06 report, main, or any approved architecture decision.

## 18. Structural integrity recheck and Codex cross-validation

**Scope:** Independent parsing of the relationship matrix, Mermaid views, adjacency tables, U-series, and SCC calculations; the owner's earlier approval to remove E-123/E-135; and the read-only Codex cross-check completed on 2026-12-26. These are working-branch report corrections, not new architecture decisions.

### 18.1 Semantic corrections

| Edge / item | Previous treatment | Corrected treatment | Evidence / qualification |
|---|---|---|---|
| E-123 `pos → store_promotion` | Unsupported direct dependency | Removed from the matrix and Mermaid graph. The supported path is `pos → pricing → store_promotion`. | `pos.md` says POS supplies sale context/Business Item to Pricing; Pricing consumes seller-promotion rules and returns the calculation result. Owner-approved earlier. |
| E-135 `platform_accounting → platform_promotions` | Unsupported direct dependency | Removed from the matrix and Mermaid graph; retain only the conceptual financial effect. | `platform_accounting.md` §4.7 does not establish direct access to campaign data. Owner-approved earlier. |
| E-011 `verification → stores` | Reverse dependency edge | Removed from the dependency graph; preserve the information flow in the report. Verification announces its decision; Stores consumes the result and applies the operational effect. | `verification.md` §9; `stores.md` §§5–6. The consumer→provider dependency is represented by E-016. |
| E-016 `stores → verification` | Required dependency | Retained as optional/scenario-dependent: relevant to adding/changing business categories and applying qualification outcomes, not every Stores operation. | `stores.md` §§5–6; `verification.md` §§2, 9. Detailed effect and contract remain open. |
| E-006 `organizations → geo`; E-088 `orders → geo` | Hypotheses | Reclassified as one-sided documented, current, scenario-dependent interactions. | `geo.md` explicitly identifies Organizations and Orders as consumers of location services; the consumer documents do not repeat the dependency as explicitly. Contract details remain open. |
| E-128 `pos → audit` | Unknown/disputed | Reclassified as a conditional shared-infrastructure interaction; one-sided documented/current. Moved from View 4 to View 5. | POS uses Audit for sensitive operations within platform-controlled services. Ordinary in-store sales, cash-drawer activity, and shifts remain business-internal under D-049 and `audit.md` §1. Event list and minimum payload remain open. |
| E-040, E-093, E-097, E-104, E-105, E-152 | Required domain/contract dependencies | Reclassified as optional/scenario-dependent. | Respectively: paid advertising charges; Marketplace order-payment references; returns with a financial effect; seller/platform-funded discount components relevant to settlement; and delivery/picker reviews. Direct versus mediated paths and detailed contracts remain open where noted in the graph. |
| E-078 | Direction conflict with E-072 | No direction conflict. ARCH_SEQ's statement that Orders receives Cart input describes the same `cart → orders` interaction in `cart.md`; E-078 is not a separate edge. | `cart.md` and ARCH_SEQ §5. |

These corrections refine evidence, direction, classification, and presentation only. They do not approve new module ownership, API/service contracts, event payloads, database access, or implementation choices.

### 18.2 Corrected matrix counts

| Check | Recalculated result |
|---|---:|
| Relationship rows in the module matrix | 169 |
| Unique directed module pairs | 167 |
| Parallel pair `commerce → inventory` | E-045 and E-170 |
| Parallel pair `cart → inventory` | E-070 and E-171 |
| Required domain/contract dependencies | 73 |
| Optional/scenario relationships | 57 |
| Shared infrastructure relationships | 31 |
| Unknown/disputed relationships | 8 |
| Evidence: confirmed | 51 |
| Evidence: one-sided documented | 99 |
| Evidence: hypothesis | 19 |
| Validity: documented/current | 147 |
| Validity: proposal/hypothesis | 19 |
| Validity: owner decision dependent | 1 |
| Validity: conflicting/insufficient evidence | 2 |
| Confidence: high / medium / low | 113 / 34 / 22 |

All category totals sum to 169. The two retained parallel pairs represent distinct concerns, not duplicate rows.

### 18.3 Graph views, Mermaid and adjacency

| View | Relationship IDs |
|---|---:|
| View 1 — identity, structure, reference data | 21 |
| View 2 — market and commerce | 45 |
| View 3 — order, payment, logistics, returns, finance and trust | 61 |
| View 4 — Business Management Suite | 11 |
| View 5 — shared infrastructure | 31 |
| **Total** | **169** |

The 169 matrix relationship IDs appear exactly once across the five Mermaid views; there are no missing, extra, or repeated IDs. Mermaid `linkStyle` indices were regenerated and checked to remain within each view's edge range. E-128 is represented in the shared-infrastructure view.

The 29-row outgoing adjacency list sums to 169, and incoming counts/distinct consumer lists were regenerated from the matrix. The node-degree table reflects the removal of E-011 and the reclassification of E-128: Verification has one fewer domain outgoing edge; Stores has one fewer domain incoming edge; POS has one fewer domain outgoing edge and one infrastructure outgoing edge; Audit has one fewer domain incoming edge and one additional infrastructure incoming edge.

### 18.4 U-series and module coverage

All U-01 through U-27 identifiers remain present exactly once and in sequence; no U-series item was converted into a confirmed dependency. The graph still has 29 module nodes: 28 participate in at least one relationship and `common` remains isolated.

### 18.5 Independent SCC recalculation

Tarjan SCC analysis was rerun on the corrected matrix, collapsing only parallel edges with identical directed endpoints for topology:

| Cut | Unique directed pairs | Non-trivial SCCs |
|---|---:|---|
| R+O with confirmed/one-sided evidence (CB/OS) | 124 | {organizations, verification}; {b2b, commerce, logistics, orders, payments, platform_promotions, pricing, returns, store_promotion}; {settlements, support} |
| R+O+U including hypotheses/unknown relations | 136 | {b2b, catalog, commerce, inventory, logistics, orders, organizations, payments, platform_promotions, pricing, returns, store_promotion, stores, verification}; {settlements, support} |
| All matrix relations, including shared infrastructure | 167 | {accounts, audit, notifications}; {b2b, catalog, commerce, inventory, logistics, orders, organizations, payments, platform_promotions, pricing, returns, store_promotion, stores, verification}; {settlements, support} |

These are graph-theoretic results only. They do not prove an architectural cycle, a forbidden dependency, or a module ownership violation. Paths containing optional, one-sided, or hypothetical edges must not be interpreted as confirmed mandatory dependencies.

### 18.6 Source and write verification

| Source path | Blob SHA on `audit-06-working-notes` |
|---|---|
| `app-docs/geo.md` | `7a6e29a258506250dbd64e502c6f8fbced12a8f9` |
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` |
| `app-docs/orders.md` | `634306158852f2ae9d8c06afd27fe7e2846f1e62` |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` |
| `app-docs/pos.md` | `251f43de2956ec1f7719989f09cc8f38119a20bd` |
| `app-docs/audit.md` | `0cff0191d9a23b202afbaa20bdde572c589169e9` |
| `app-docs/payments.md` | `9c12fc8f0135442654371568bb06a64f5d795014` |
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` |
| `app-docs/returns.md` | `bca30275546e60cb39db094120ec326d65480c22` |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` |
| `app-docs/platform_promotions.md` | `d82dcb22f1bb1deb85dcc22834c528c899b3cef3` |
| `app-docs/reviews.md` | `e1c20ecd71feb3c45c86c465572d6709a5b666ac` |
| `app-docs/advertising.md` | `8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e` |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16f0e5e335d3b781` |
| `app-docs/cart.md` | `519d93f4e51592a88d6ae8343ec2879681b9acc7` |

- Corrected graph report: `review-reports/06-module-dependency-graph-review.md`
- Graph report blob SHA after GitHub read-back: `c3a8a5a72cd56c8a2527cbfed95e9fb19b02420b`
- Graph update commit: `6cbbebecde15f34c95b6ac707aab525417f20536`

**Disposition:** The graph, counts, Mermaid views, adjacency tables, module degrees, and SCC cuts were updated and independently re-read from GitHub. All changes remain on `audit-06-working-notes`; `main` was not changed and AUDIT-07 has not started.

## 19. Classification of U-01…U-27 — unresolved consumers, not graph edges

**Interpretation:** U-01…U-27 are unresolved consumer-side requirements or references whose provider/owner is not established by the cited material. They are not confirmed module-to-module edges and must not be added to the 169-edge matrix merely to complete the picture.

| U IDs | Theme | Classification | Open point / safe treatment |
|---|---|---|---|
| U-01…U-02 | Seller delivery policy / delivery eligibility | Shared business concept with unresolved provider | Separate seller policy/eligibility from delivery execution. Do not assign ownership to Stores, Logistics, or another module without evidence. |
| U-03…U-06 | Delivery-fee quote and its use in cart, price, order snapshot, and return/refund | Cross-module commercial/financial workflow, not one generic dependency | Distinguish quote/calculation, presentation in Cart, accepted amount in Order Snapshot, and refund treatment in Returns. Owner of the quote/rule and calculation path remains open. |
| U-07 | Rule determining who pays delivery cost | Financial policy/obligation question | Settlements consumes/maintains obligations, but that does not prove it owns the business payer rule. Keep rule ownership open. |
| U-08 | Possible Payments consumption for pre-shipment collection | Unconfirmed possible consumer | The source labels Payments as a possible consumer only. Do not create a Payments edge or assume pre-shipment collection is required. |
| U-09 | Commission, fees, and deductions policy | Unresolved commercial/financial rule ownership | Separate rate/eligibility policy from obligation calculation, collection, and accounting treatment. No owner is established by this U item. |
| U-10…U-11 | Platform logistics margin/subsidy and its financial treatment | Cross-domain financial concept spanning Settlements and Platform Accounting | Distinguish operational/commercial calculation, settlement obligation, and platform-company accounting effect. Do not infer a direct Settlements ↔ Platform Accounting contract beyond already documented edges. |
| U-12…U-15 | Offer ↔ Business Item mapping | Unresolved identity/mapping model | Commerce and Inventory are the principal domains named, but mapping owner, key, cardinality, and lifecycle are open. U-14 (Orders) and U-15 (Search) are explicitly inferred consumers, not confirmed provider edges. |
| U-16…U-17 | Business Item ↔ Catalog product mapping record | Unresolved cross-module reference/association | Inventory owns Business Item and Catalog owns public product identity; the mapping record's owner, target level (Product/Variant), and revision semantics remain open. |
| U-18…U-20 | Online-sales authorization, Marketplace connection/activation, and public store registration/publication | Three related but distinct state concepts | Do not collapse into one generic “Marketplace status” or assign all ownership to Verification, Stores, or Commerce. Eligibility/license, connection state, and public publication require separate definitions. |
| U-21 | Business service/license request record | Unresolved application/case concept | Distinguish a request/application record from the approval/eligibility result and from the actual online-sales authorization. Provider/owner remains open. |
| U-22…U-27 | Platform staff identity and authorization | One cross-cutting access-control model referenced by six modules | This is not six separate dependencies or six providers. Define staff identity source, role/permission ownership, scope/delegation, and auditability separately from customer Accounts and business Organization membership. Module-local permissions remain distinct unless a shared model is approved. |

**Count reconciliation:** 2 + 4 + 1 + 1 + 1 + 2 + 4 + 2 + 3 + 1 + 6 = 27 U items. U-08 and U-14/U-15 carry explicit “possible/inferred consumer” qualifications. No U item was promoted to a confirmed graph edge and no provider was invented.

### 19.1 U-series disposition

- U-01…U-11: delivery and financial-policy topics; they need decomposition into separate concepts before provider ownership can be decided.
- U-12…U-17: product/offer identity and mapping topics; they are central to Marketplace listing and inventory consistency, but mapping ownership and record shape remain open.
- U-18…U-21: authorization, activation, publication, and application concepts; they must not be conflated.
- U-22…U-27: shared platform-staff authorization question; not six independent edges.
- This classification closes the structural task of categorizing the U-series for AUDIT-06. It does not resolve the business/architecture questions, which remain inputs to the relevant later design/audit stages.

## 20. Consolidated AUDIT-06 owner assessment — recommendation pending owner approval

### 20.1 Work completed

1. Revalidated all 54 relationships initially labelled “confirmed” in six batches. E-123 and E-135 were removed as unsupported direct edges with the owner's explicit approval; the Codex cross-check then identified E-011 as an information-flow statement rather than a reverse dependency, so it was also removed from the dependency graph. The remaining matrix has 51 confirmed evidence labels.
2. Reviewed K-01…K-13 and separated conceptual associations from module dependencies; K-12 and K-13 require decomposition.
3. Reviewed P-01…P-07 and recorded which concepts are partly resolved versus still open.
4. Reviewed C-01…C-12. C-01…C-10 are supported with scenario qualifications or overlap notes; C-11 and C-12 remain inferred/plausible interactions, not confirmed dependencies.
5. Recalculated the corrected graph structure: 169 relationship rows, 167 unique directed pairs, two intentional parallel pairs, five Mermaid views, adjacency tables, module degrees, and three SCC cuts.
6. Classified all 27 U items without inventing providers.
7. Completed the independent read-only Codex cross-check of all 29 active module documents and the graph report; incorporated the accepted semantic corrections and verified the updated graph report by GitHub read-back.

### 20.2 Material limitations and residual risks

- The original Claude report did not fully reopen all 29 module documents during AUDIT-06. Codex subsequently reviewed all 29 active module documents, but that cross-check does not mean every one of the 99 one-sided documented rows was independently revalidated edge by edge. Those 99 retain their evidence classification and must not be described as individually revalidated in this pass.
- The 19 hypothesis rows remain hypotheses. E-168 and E-172…E-175 in particular must not be interpreted as established event contracts.
- The U-series remains unresolved by design; classification is complete, provider ownership is not.
- K/P questions concerning Offer/Business Item/Catalog mapping, authorization/connection, platform staff access, local/central synchronization, delivery financial policy, reservation initiation, and order/Shipment cardinality remain open.
- SCC membership is a graph-theoretic result, not proof of an architectural cycle or a violation. Resolving cycles belongs to AUDIT-07.
- No API, schema, event payload, transaction boundary, technology, module boundary, or implementation sequence has been approved by this assessment.

### 20.3 Recommended disposition

**Recommendation: PASS WITH CONDITIONS for the AUDIT-06 graph-synthesis deliverable; not unconditional architecture approval.**

Conditions:
1. Accept the corrected 169-row graph only as a traceable working dependency map, not as a final approved architecture or a claim that every edge is fully revalidated.
2. Preserve all one-sided, hypothesis, conditional, and unresolved labels and qualifications.
3. Keep U-01…U-27 outside the module-edge matrix until a provider/owner is evidenced and explicitly approved.
4. Keep C-11/C-12 as plausible Composition interactions rather than confirmed module dependencies.
5. Carry unresolved P-series and graph-cycle questions into their designated later stages; do not solve them by editing AUDIT-06.
6. The independent read-only Codex cross-check of all 29 active module documents has been completed. No further cross-check is currently required unless a new material discrepancy is identified.

### 20.4 Owner decision — approved 2026-12-26

The owner explicitly approved all three requested items:
1. Accept AUDIT-06 with the disposition **PASS WITH CONDITIONS** and close the stage.
2. Accept the corrected graph report and this assessment as the AUDIT-06 working-branch outputs. This acceptance does not merge either report into `main` and does not approve every relationship as a final architecture decision.
3. Authorize the start of AUDIT-07.

**Closure boundary:** AUDIT-06 is closed as a graph-synthesis deliverable only. Its qualifications remain binding inputs: the 169-row graph is traceable working evidence, not final architecture; one-sided/hypothesis/conditional labels remain; U-series and P-series questions remain open; C-11/C-12 are not confirmed dependencies; SCCs are graph-theoretic and do not by themselves prove architectural cycles. AUDIT-07 will examine cycle paths and direction/ownership risks without assuming every SCC is a forbidden cycle.

**Repository handling:** the accepted AUDIT-06 reports remain on `audit-06-working-notes`; no merge to `main` is authorized. AUDIT-07 work begins on the separate `audit-07-working-notes` branch. The roadmap update on that branch is a working-branch status update; `main` remains unchanged.

## 21. Owner approval record — AUDIT-06 closure and AUDIT-07 authorization

- **Date:** 2026-12-26
- **Owner decision:** approved
- **AUDIT-06 disposition:** PASS WITH CONDITIONS; closed as graph-synthesis deliverable.
- **Accepted outputs:** `review-reports/06-module-dependency-graph-review.md` and `review-reports/06-chatgpt-working-assessment.md` on `audit-06-working-notes`.
- **Merge status:** not merged to `main`; no merge authorization was given.
- **Next stage:** AUDIT-07 — review cycles and dependency direction.
- **Authorized working branch:** `audit-07-working-notes`.
- **Scope boundary:** AUDIT-07 may analyze cycle paths, dependency direction, potential reverse dependencies, ambiguous ownership, and unnecessary dependencies. It must distinguish confirmed/one-sided/conditional/hypothetical edges and must not infer that every graph SCC is an architectural violation.

