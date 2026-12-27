# AUDIT-07 — Codex independent verification

## 1. Record and authority

Baseline 2026-12-27. Repository `reza-bagheri66/marketplace-platform`, GitHub branch `audit-07-working-2026-12-26`, HEAD `e185ffc47ee5b563ae72f9fb53f7a656c23be542`. GitHub comparison with `main` (`0559d3e4d675c1b3695471c826b1985766d1609a`) reports ahead 5, behind 0. The local checkout was clean on `audit-07-working-notes` at `8d0bc11d644adf18572906257a06d278caf68107`, divergent from the specified branch. It was left untouched. All source content below came from the pinned GitHub branch commit. The requested report blobs matched before analysis.

- Claude: `review-reports/07-claude-independent-review.md` — `a127188ec5b2fe6cd3adcb1ea814b8bdbed03bae`.
- ChatGPT: `review-reports/07-chatgpt-working-assessment.md` — `633fa0dea88a57e7af505f48b83c13df412e71a8`.
- Accepted AUDIT-06 report and matrix: `review-reports/06-audit-final-report.md` — `07c7f70761c566ecfa4936ac7fe69e6375accd42`.
- Referenced earlier graph blob `c3a8a5a72cd56c8a2527cbfed95e9fb19b02420b` was fetched by SHA. All 169 matrix rows match the accepted final report in all eleven columns. The final report is the current authority. The earlier blob is retained as provenance.

AUDIT-07 remains provisional and requires owner review. No architecture, contract, implementation, or graph change is approved here.

## 2. Executive summary

The accepted graph reproduces the reported SCC memberships. Its edges mix data references, capability needs and result flows. No inspected source establishes a forbidden runtime call cycle. Orders/Logistics is the highest-priority contract risk because cancellation, fulfillment authorization and delivery evidence cross an important state boundary. The historical import concern is reported in the Logistics document, with a limited static review and unexecuted tests. Current or legacy runtime behavior was not independently inspected.

The clearest documentation issue is the mismatch between the sequence's tentative Commerce/Pricing ordering and the graph's classification. The sequence expressly calls its table a hypothesis. The other important open matters are verification result use, financial approval authority, reservation initiation, and conditional return transport. These need clarification at the appropriate design stage. None justifies changing the accepted graph without owner review.

## 3. Method and scope

Read the two reports against the pinned source documents, the accepted matrix, decision records and module ownership/interaction sections. Historical and proposed sections were distinguished from current decisions. Source coverage and limitations appear below. The roadmap is used only for phase/status. Graph calculations used the matrix in §3 of the final report, with the convention in §1 and §10 of that report. A→B means A needs data or capability owned by B. It does not imply code import, table access, synchronous call, or the direction of message delivery.

Rows were parsed by ID and endpoints. Directed pairs were deduplicated for SCCs and node-simple cycles. Tarjan's algorithm found SCCs. Depth-first search enumerated simple directed cycles once, starting at the lexicographically smallest node. For the nine-node component, exhaustive combinations of its cycle edges found minimum feedback sets. Removal was analytical only. Source hashes were checked by computing Git's blob hash over UTF-8 bytes. No repository code was changed. No runtime tests were run.

## 4. Graph results

The active top-level `app-docs/` files number 29. The four `future/` documents are excluded. Twenty-eight modules participate in edges and `common` is isolated. The active names are listed in the coverage table. There are 169 rows and 167 distinct directed pairs. E-045/E-170 both connect commerce→inventory and E-070/E-171 both connect cart→inventory. Their classifications differ. They must not be counted as separate pairs or collapsed into a single evidence label without a decision.

Row types are R 73, O 57, infrastructure 31 and unknown U 8. Evidence is confirmed 51, one-sided 99 and hypothesis 19. These are row counts. R means required domain/contract, O optional/scenario, U unknown. Evidence and relationship type are separate axes. The 51 confirmed rows across all types form a DAG. This does not make one-sided documented evidence false.

| Cut | Rows | Pairs | Nontrivial SCCs | Node-simple cycles, whole cut |
|---|---:|---:|---|---:|
| Confirmed, all types | 51 | 51 | 0 | 0 |
| R+O, confirmed or one-sided | 124 | 124 | 3 | 14 |
| R+O+U, confirmed or one-sided | 126 | 124 | 3 | 14 |
| R only, documented | 73 | 73 | 2 | 2 |
| R+O, all evidence | 130 | 130 | 3 | 16 |
| R+O+U, all evidence | 138 | 136 | 2 | 172 |
| All types and evidence | 169 | 167 | 3 | 175 |

The 124-pair R+O documented cut has the nine-node component {b2b, commerce, logistics, orders, payments, platform_promotions, pricing, returns, store_promotion}, plus {organizations, verification} and {settlements, support}. The 14 cycles comprise 12 in the nine-node component and one in each pair. The R+O+U cut has the 14-node component {b2b, catalog, commerce, inventory, logistics, orders, organizations, payments, platform_promotions, pricing, returns, store_promotion, stores, verification}, plus {settlements, support}. Its 171 large-component cycles exclude the latter pair. All types add {accounts, audit, notifications}, with three more cycles. These counts describe the graph, not 171 business workflows.

Removing E-012 analytically from R+O+U leaves the nine-node component and separate {catalog, inventory}, {organizations, verification}, {settlements, support}. E-025 also participates in the 14-node connectivity. Removing E-058 from the documented R+O cut separates {commerce, platform_promotions, pricing, store_promotion} and {logistics, orders, payments, returns}; b2b is no longer in a nontrivial SCC. Other edges still connect these areas in one direction. E-058 is a bridge for strong connectivity, not the only cross-area relationship.

The nine-node documented component has exactly three minimum four-edge feedback sets under this pair graph. They are {E-046,E-086,E-087,E-093}, {E-046,E-087,E-093,E-139}, and {E-046,E-093,E-109,E-139}. No set of one, two or three edges hits all 12 cycles. This is a structural result. Removing these edges from a drawing does not prove that business requirements disappear or that a proposed contract is sufficient.

### K paths in Claude §5.1

Each list below is in consumer→provider order. The edges close the path with the endpoints in the matrix. R/O and C/D denote type and confirmed/one-sided evidence respectively.

| Path | Edges in order | Verification |
|---|---|---|
| K1 commerce→pricing→commerce | 046 RD, 049 OD | Valid, 049 owner-dependent |
| K2 commerce→pricing→platform_promotions→commerce | 046 RD, 051 RC, 057 RD | Valid |
| K3 commerce→pricing→store_promotion→commerce | 046 RD, 050 RC, 052 OC | Valid, 052 scenario-only |
| K4 commerce→pricing→platform_promotions→payments→orders→commerce | 046 RD, 051 RC, 058 OD, 093 OD, 079 RD | Valid, 058 conditional |
| K5 b2b→commerce→pricing→platform_promotions→payments→orders→b2b | 060 RC, 046 RD, 051 RC, 058 OD, 093 OD, 083 RC | Valid |
| K6 b2b→pricing→platform_promotions→payments→orders→b2b | 061 RD, 051 RC, 058 OD, 093 OD, 083 RC | Valid |
| K7 orders→pricing→platform_promotions→payments→orders | 080 RC, 051 RC, 058 OD, 093 OD | Valid |
| K8 orders→payments→orders | 085 RC, 093 OD | Valid |
| K9 logistics→orders→logistics | 139 RD, 086 RC | Valid |
| K10 logistics→orders→returns→logistics | 139 RD, 087 OD, 112 OD | Valid |
| K11 orders→returns→orders | 087 OD, 109 RD | Valid |
| K12 orders→returns→payments→orders | 087 OD, 113 RD, 093 OD | Valid |

Prefixes are E-. Other verified paths include verification→logistics→stores→verification (012 UH, 140 RC, 016 OC), catalog→inventory→catalog (025 UH, 119 OC), organizations→verification→organizations (005 OD, 009 RC), and settlements→support→settlements (102 RD, 161 OC). U here is the graph's unknown relationship type, distinct from the U-series of unresolved providers.

Infrastructure cycles are accounts→audit→accounts (002 IH, 167 OD), accounts→notifications→accounts (003 IH, 147 RD), and accounts→notifications→audit→accounts (003 IH, 148 ID, 167 OD). Each needs a hypothesis. These are not documented runtime cycles.

### Reproduction

The following Python uses the final report's Persian table headings and requires no third-party package. It counts node-simple cycles after pair deduplication. The isolated node is added separately when counting active modules.

```python
import re, collections
from pathlib import Path
s = Path("review-reports/06-audit-final-report.md").read_text()
s = s.split("## ۳.", 1)[1].split("\n## ۴.", 1)[0]
rows = []
for line in s.splitlines():
    a = [v.strip() for v in line.split("|")[1:-1]]
    if len(a) != 11 or not re.fullmatch(r"E-\d+", a[0]):
        continue
    if not all(re.fullmatch(r"`\w+`", a[i]) for i in (1, 2)):
        continue
    t = {"وابستگی":"R","همکاری":"O","زیرساخت":"I","نامشخص":"U"}[
        a[3].split("/")[0].split()[0]]
    e = {"تأییدشده":"C","مستند":"D","فرضیه/نیازمند":"H"}[
        a[4].replace("\u200c", " ").split()[0]]
    rows.append((a[0], a[1].strip("`"), a[2].strip("`"), t, e))
def adjacency(rs):
    g = collections.defaultdict(set)
    for _, u, v, _, _ in rs:
        g[u].add(v)
        g[v]
    return g
def cycles(g):
    out = []
    for start in sorted(g):
        def walk(v, path):
            for w in g[v]:
                if w == start:
                    out.append(path + [w])
                elif w > start and w not in path:
                    walk(w, path + [w])
        walk(start, [start])
    return out
for name, rs in [
    ("confirmed", [r for r in rows if r[4] == "C"]),
    ("RO documented", [r for r in rows if r[3] in "RO" and r[4] in "CD"]),
    ("ROU", [r for r in rows if r[3] in "ROU"]),
    ("all", rows)]:
    g = adjacency(rs)
    print(name, len(rs), sum(map(len, g.values())), len(cycles(g)))
```

For SCCs, group vertices by mutual reachability or use Tarjan. For the four-edge result, convert each of the 12 cycles to its set of edge IDs and enumerate combinations of their union, retaining combinations intersecting every cycle. Check sizes 1 through 4. The table above excludes no hypotheses from the ROU and all-edge counts.

## 5. Orders and Logistics

**Likely contract risk, high potential impact, medium confidence in the risk scenario; occurrence unknown.** E-086 orders→logistics (RC) represents fulfillment execution; E-139 logistics→orders (RD) represents the order authorization/context. K9 closes the graph pair. `app-docs/orders.md` §§Responsibility, Scope, Principles and Interactions assigns Order, Store Order, accepted items, amounts and destination snapshots, cancellation and order state to Orders. `app-docs/logistics.md` §§1–3 assigns Shipment, Mission, Assignment, Custody, physical handoff and delivery evidence to Logistics. Assignment acceptance is not custody. Orders is informed of the delivery result and owns the order transition. `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` §6.5 and `docs/DECISIONS.md` D-006 records the replacement boundary. The earlier Delivery Job/Task proposal is superseded.

The direction of fulfillment authorization is Orders→Logistics in the historical description, and delivery evidence flows Logistics→Orders. The consumer graph draws the latter as Orders→Logistics. Logistics §3 does not require Logistics to call an Orders service synchronously. Its §6 historical note says old Integration imported Orders' Outbox and Pickup imported Stores' `StorePackageHandover`, and the reviewed consumer was synchronous and transaction-scoped. The note records a static legacy finding, not current repository code or an independently reproduced runtime failure. The same note describes authorization and revocation patterns. The repository baseline contains documentation and environment files; no legacy application was inspected or executed for this review.

The contract gap concerns authorization/revocation, late or duplicate delivery results, cancellation and reconciliation. `app-docs/logistics.md` §9 and `docs/LOGISTICS_MODEL.md` §§1–4 leave contract mechanics open. A command with sufficient order context and a result event is one possible design. It still needs authority, version and failure handling. A Composition coordinator or separate event contracts are alternatives. None is selected. Composition has a general role under D-051; it is not prescribed for this pair.

## 6. Commerce, Pricing and Promotions

`app-docs/commerce.md` §§Scope, Offer with POS, Principle and D-033 boundary assign Offer, commercial non-price terms, quantity steps and seller credit terms to Commerce. `app-docs/pricing.md` §§Responsibility, Boundaries and Discount traceability assigns price values and calculation to Pricing. `app-docs/store_promotion.md` §§Ownership and Interactions and `app-docs/platform_promotions.md` §§Financial ownership and Interactions assign seller and platform rules respectively to their owners. Pricing consumes valid rules (E-050 RC, E-051 RC). Neither Promotions module should depend on Pricing to execute its rules. Seller Promotion can use Offer data only for Marketplace eligibility (E-052 OC); POS uses Business Item, without Offer, under D-052. Platform Promotions consumes Offer reference data (E-057 RD).

E-046 commerce→pricing (RD) is explicitly a price identifier/contract reference. E-049 pricing→commerce (OD, owner-decision-dependent) is supported as a possible Marketplace calculation input. Neither establishes a direct service call. The exact payload, validation and source of Offer facts remain open. `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` §5 lists Pricing as optional for Commerce and Commerce as required for Pricing, while the matrix labels E-046 required and E-049 optional. The discrepancy is real, but §5 expressly describes a hypothesis. The module documents and D-052 limit channel scope. No automatic reversal or reclassification follows. K1–K3 and K4–K5 have different meanings. Passing Offer facts as input could avoid a direct capability dependency, but does not erase the existing graph reference by itself. D-051 permits Composition generally and `app-docs/platform_promotions.md` explicitly uses it for the Marketplace experience. It does not specify a mediator for each eligibility calculation.

## 7. Organizations and Verification

E-009 verification→organizations (RC) represents authoritative organization and membership context. E-005 organizations→verification (OD) reflects the stated receipt of results. `app-docs/organizations.md` §§Scope, Ownership and Module interactions assigns organizations, memberships, roles and permissions to Organizations. `app-docs/verification.md` §§2, 7, 9 and 10 assigns cases, evidence associations, decisions, qualification state and review history to Verification. Organizations does not own qualification decisions. The document says results may arrive through a contract or event. Which organization-specific results Organizations uses, for what action, whether a derived view is needed and the delivery mechanism remain unclear. Verification §9 separately specifies Stores' category assignment and Logistics' operational effects. A result flowing to a module does not prove a callback or two synchronous calls. Confidence is high in ownership, medium in the exact E-005 contract.

## 8. Settlements and Support

E-102 settlements→support (RD) is result consumption; E-161 support→settlements (OC) is contextual reading. `app-docs/settlements.md` §§2–3, 4.8, 5.5, 6–7 and 9 assign obligations, allocations, balances, financial discrepancies and financial state to Settlements. §6 says Support creates and manages the case, communicates, gathers evidence, records and transfers its result. Settlements receives it and applies an approved financial effect in its own domain. `app-docs/support.md` §§2–4 says case closure follows a valid received result and forbids Support from independently determining or rewriting specialist financial status.

A case result may inform a financial adjustment. No source specifies an automatic adjustment on receipt, nor grants Support authority to approve it. The approving actor, validation, idempotency, exact effects and case-closure ordering are open. Ownership of financial state does not establish who authorizes every adjustment. Claude's two-message interpretation is plausible and useful as a question, but distinct named messages and a separate Settlements approval are proposals. Medium potential financial impact, high confidence in the documentation gap, unknown runtime likelihood. The ChatGPT assertion that any transition remains Settlements responsibility is supported as ownership, with the approval qualification above.

## 9. Large domain component

The following paths are graph paths, not a single execution. Edge types and evidence are given in the K table and the edge register. RC/OC are confirmed, RD/OD one-sided. Each scenario is limited by the source's stated scope.

| Scenario | Directed paths and needs | Assessment |
|---|---|---|
| Offer and eligibility | E-043 commerce→catalog for product identity; E-044 commerce→stores for seller context; E-045 commerce→inventory for availability, with duplicate E-170 unknown type. E-119 inventory→catalog for optional reference. | `app-docs/commerce.md` §§Scope, unit boundaries; `app-docs/inventory.md` approved Catalog connection; `app-docs/catalog.md` approved Catalog governance. D-050/D-052 separate ownership. Inventory owns Business Item, Catalog reference identity, Commerce Offer. Inventory §approved local connection explicitly uses Composition to check publication prerequisites. It does not make catalog→inventory E-025 a confirmed read. |
| Pricing and promotion | K1–K3 use E-046/049/050/051/052/057. K4–K7 additionally use E-058, E-093 and the relevant order edges. | Price reference, rule consumption and eligibility data are distinct. E-058 is only conditional in `app-docs/platform_promotions.md` §Interactions, with no named scenario in Payments. Keep the existing one-sided label pending review. E-089/090 are hypotheses and the sequence §5 and Pricing describe discount consumption via Pricing. |
| B2B qualification | E-060 b2b→commerce RC for Offer terms; E-061 b2b→pricing RD for prices; b2b→organizations/verification and stores for identity, approved qualification and category; E-083 orders→b2b RC for eligibility. K5/K6 return through E-093 and E-058. | `app-docs/b2b.md` §§MVP, Boundaries, Category eligibility and Cooperation relationship. B2B owns matching and relationship state, Stores owns approved categories, Verification owns decisions, Commerce owns terms. Shared category alone does not grant access. The long payment route is a graph possibility, not the qualification workflow. Direct Checkout invocation remains open. |
| Orders, Payments, Returns | E-085 orders→payments RC requests/receives payment; E-093 payments→orders OD references accepted subject, without proving a call to Orders. E-109 returns→orders RD uses original items; E-087 orders→returns OD may show summary; E-113 returns→payments RD requests refund. E-096 settlements→orders and E-097 settlements→returns consume financial inputs. | `app-docs/orders.md` §§Principles/Interactions, `app-docs/payments.md` §§Ownership/Interactions and `app-docs/returns.md` §§4–7. Orders preserves accepted snapshots, Returns decides entitlement, Payments executes/refunds, Settlements owns obligations. K8/K11/K12 do not prove reciprocal runtime invocation. Composition for display is possible, not established for E-087. |
| Reservation, delivery | E-084 orders→inventory RC for reservation; E-086 orders→logistics RC and E-139 logistics→orders RD for authorization/context; E-145 logistics→inventory OC for stock effects; E-112 returns→logistics OD for conditional reverse transport. | Inventory owns reservation and stock changes. Logistics records custody and evidence, with inventory effect through contract. `app-docs/logistics.md` §§2–3, `app-docs/inventory.md` §Interactions, `app-docs/returns.md` §§4–7. K9/K10 do not establish direct mutual calls. |
| Store, Catalog, Inventory | E-140 logistics→stores RC for operational locations; E-016 stores→verification OC for qualification; E-012 verification→logistics UH for possible vehicle data. E-025 catalog→inventory UH and E-119 inventory→catalog OC close the other pair. | `app-docs/verification.md` §9 says Logistics owns operational vehicle data and Verification decides document qualification. No mandatory Logistics read is established. `app-docs/catalog.md` approved governance describes a seller submission, not Catalog reading Inventory. D-050 and `app-docs/inventory.md` explicitly document Composition for publication checks. E-012 and E-025 are hypotheses. |

The broad SCC combines paths with different scenarios and evidence. No boundary violation is demonstrated by membership. D-051 permits presentation coordination and forbids transferring domain rules to Composition. A snapshot or event may reduce direct coupling, but only a specified contract can establish the code dependency direction.

## 10. Infrastructure component

`app-docs/accounts.md` §§Responsibility, Ownership and Current interactions owns personal identity and account data. `app-docs/audit.md` §§2, 4–5 owns audit validation and records, and recommends stable actor identifiers rather than mandatory foreign keys. `app-docs/notifications.md` §§2, 4–5 owns message preparation, permitted recipient/channel and delivery records. Source modules own their event and business need.

E-002 accounts→audit and E-003 accounts→notifications are IH hypotheses based on the sequence table. E-147 notifications→accounts RD has documented contact data consumption. E-148 notifications→audit ID describes audit-event provision. E-167 audit→accounts OD has a stable actor reference, not necessarily a lookup. The three graph cycles each require E-002 or E-003. The convention mixes source-to-provider dependency with event publication; publishing an audit event does not prove Audit calls the publisher or that the publisher imports Audit. No confirmed infrastructure runtime cycle is demonstrated. D-049 limits central audit to platform-controlled events and relevant Marketplace effects, including package handoff, rather than all private business activity.

## 11. Reservation and return logistics

E-070 cart→inventory RC and duplicate E-171 cart→inventory UD describe different strengths of relationship. `app-docs/cart.md` §Interactions permits a reservation request **if design is approved**, and §Open questions asks when and for how long. `app-docs/inventory.md` §Interactions explicitly limits Cart to availability without creating or owning reservations, and assigns order lifecycle coordination to Orders. Inventory remains reservation owner; E-084 supports Orders coordination. The text is a tension between a conditional proposal and the current boundary, not proof of two approved initiators. `app-docs/commerce.md` §Scope consumes availability; its legacy open questions cannot establish E-170 as a new approved reservation command. D-047 and `docs/SELLER_ONLINE_OFFLINE_MODES.md` require local POS/Inventory continuity. Authority and reconciliation during disconnection remain open. A central synchronous read is not guaranteed.

E-112 returns→logistics OD is explicitly conditional in `app-docs/returns.md` §§2, 4, 5, 7. Logistics owns physical transport, Inventory owns receipt and disposition, Returns owns entitlement, Payments owns refund execution. The Logistics document does not define a current reverse-transport command or result. Its historical Return Inspection test reference does not define that contract. This is a documentation gap for the conditional scenario, with scope and MVP relevance still open. No reverse workflow is approved.

## 12. Verification of Claude's findings

| Claude finding | Codex disposition | Evidence and qualification |
|---|---|---|
| F-001 | Partly supported | `docs/ARCHITECTURE.md` §2 calls for avoiding dependency cycles and the sequence §3 distinguishes domain dependency from import. The graph cannot test a code-only rule. High impact is conditional, not a proven violation. D-051 permits coordination. D-047 raises availability concerns without proving a central call. |
| F-002 | Confirmed discrepancy, proposed fix unapproved | Sequence §5 versus E-046/049 as in §6 above. The sequence is expressly hypothetical. Calling the entire pair contradictory overstates the authority of the table. |
| F-003 | Confirmed conditional wording, reclassification unproven | `app-docs/platform_promotions.md` §Interactions says Payments only if needed. One-sided evidence is not invalid because Payments is silent. The path has weak scenario support, not necessarily a hypothesis under the existing evidence taxonomy. |
| F-004 | Partly supported | E-085/093 and `app-docs/payments.md` §§Ownership/Interactions distinguish payment transaction and order reference. A direct callback is unproven. A generic subject ID, amount and idempotency key is a possible contract. Validation and authority must be decided. |
| F-005 | Priority risk supported, runtime claim unverified | E-086/139 and Logistics §§2–3, 6, 9 support the boundary and reported historical imports. High impact is plausible; current runtime occurrence is unknown. Historical evidence is not a new code inspection. |
| F-006 | Supported with scope correction | E-087/109/113 and Orders §Principles say display is optional and Returns owns state. Composition for display is possible. Removing E-087 analytically breaks K10–K12, but a display requirement remains. |
| F-007 | Supported | E-046/050/051/052/057 and Pricing §Boundaries preserve rule ownership. Absence of a reverse Pricing dependency in the graph cannot prove future implementation behavior. |
| F-008 | Supported ambiguity | E-005/009 and Organizations §Interactions, Verification §9 support context and result. The precise result use remains open. Event delivery is an option. |
| F-009 | Supported ambiguity | E-102/161, Settlements §6 and Support §2 distinguish case outcome and valid received result. Two named messages and financial approval authority are not explicitly defined. Do not infer automatic financial action. |
| F-010 | Supported graph sensitivity | E-012 is UH; Verification §§2, 9 names ownership of vehicle data. Removing it splits the 14-node SCC. E-025 also matters to the 14-node membership. |
| F-011 | Supported hypothesis, possible solution only | E-025/119, D-050 and Inventory §approved Catalog connection distinguish submission and publication. Composition is documented for publication, not every request. Snapshot staleness is a potential tradeoff. |
| F-012 | Supported graph classification | E-002/003 hypotheses, E-147/148/167 documented. The event and identifier directions do not establish calls. OTP and profile scenarios are open in Accounts §Open decisions. |
| F-013 | Partly supported | E-070/170/171, Cart §Interactions and Inventory §Interactions distinguish conditional request from current boundary. A hard contradiction or approved multiple initiators is not established. Orders-only initiation is a proposal. |
| F-014 | Supported conditional gap | E-112 and Returns §§4–7 require transport only when needed. Logistics lacks a current reverse-transport contract. The gap does not prove MVP inclusion or a new reverse edge. |
| F-015 | Partly supported | E-089/090 are hypotheses. Pricing §Discount traceability and Sequence §5 support the indirect route. E-104/105 have source financial-data obligations; direct settlement consumption versus snapshots remains open. Do not silently remove edges. |

## 13. Verification of ChatGPT's assessment

| Working finding | Codex disposition |
|---|---|
| A, promotion paths | Supported at graph and ownership level. K2/K3 are valid, with different channel scope. The larger K4–K7 routes also exist. |
| B, E-046 | Supported. Price reference does not prove a Pricing invocation. Sequence §5 classification mismatch should be added. |
| C, E-049 | Supported as conditional, owner-dependent input. Sequence §5 lists the opposite required/optional strengths. No settled contract shape. |
| D, E-009 | Supported. Organization context is needed for review. Data minimization and retrieval are open. |
| E, E-005 | Supported. The explicit receipt of results does not define which result changes which Organizations behavior. |
| F, reciprocal pair | Supported as graph observation. A bounded read plus event is a possible implementation. |
| G, financial ownership | Supported. Support case records and Settlements financial records remain distinct. |
| H, result handoff | Supported with qualification. Settlements receives the outcome and applies approved effects. Support §2 also refers to a valid received result for closure. The approval actor and ordering remain open. |
| I, no proven synchronous cycle | Supported. Neither documents nor graph prove mutual synchronous invocation. |

The working assessment explicitly left Orders/Logistics, the larger component and infrastructure for later work. Claude adds them. The substantive difference concerns the confidence and priority of risk, and the interpretation of the Support result. Both reports correctly decline to declare a confirmed runtime violation. No changes were made to either existing report.

## 14. Source coverage register

SHA values are Git blob SHAs at the pinned baseline. Section and line references use those blobs. Complete means the whole file was reviewed. Partial denotes targeted review of relevant sections, including decision text where applicable. Historical implementation narratives are reported evidence. No external code is included.

| Exact path | Blob SHA | Sections reviewed | Status | Limitation / finding supported |
|---|---|---|---|---|
| `app-docs/accounts.md` | `ecdffbd031ba68141a93c9c60312278d773d700d` | Responsibility, ownership, architecture; open decisions and current interactions §§1–4, 220–247 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/advertising.md` | `8c7bf4f419f3d6ebe5e0d249ed6516545b466d2e` | Responsibility, ownership, interactions §§1–6 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/audit.md` | `0cff0191d9a23b202afbaa20bdde572c589169e9` | Responsibility, ownership, principles §§1–6 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/b2b.md` | `231cbdc9fb284e904d7ffbd2ff324817ab73db8d` | MVP, boundaries, category eligibility and cooperation §§1–52 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/cart.md` | `519d93f4e51592a88d6ae8343ec2879681b9acc7` | Responsibility, interactions, proposals and open questions §§1–35, 98–135 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/catalog.md` | `fdd0bcbb06d5d81fc055d7bfec12cc5c956f6903` | Mission, approved Catalog governance and reference updates §§1, 421–449 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/commerce.md` | `7eb94a834e3c3e10b3ad070c015b04323420dfe4` | Scope, POS boundary, principle, interactions, D-033 boundary §§1–39, 147–153 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/common.md` | `d9031cafe84742e1c121e87eb3bfbc2b08926146` | Responsibility, boundaries and dependency rules §§1–7 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/geo.md` | `7a6e29a258506250dbd64e502c6f8fbced12a8f9` | Purpose, ownership, dependencies and decision status §§1–75, 204–231, 334–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/inventory.md` | `952d554b8f5fb8ad447a8df1bba9aa7e8f9b7b8c` | Scope, interactions, reservation, approved local connection and Catalog link §§1–29, 60–70, 188–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/logistics.md` | `1a5bfbcb1549fbeafddb405f16f0e5e335d3b781` | Ownership, principles, historical findings and open contracts §§1–4, 5–10 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/measurement.md` | `350ce9f0b3bf38c28f3a52b8d8fe942c402d4a0f` | Mission, ownership and inter-module relations §§1–4 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/media_assets.md` | `b7a1b18375aa42072fc6e1c96d6a7230585ede64` | Responsibility, ownership, interactions and open questions §§1–45, 122–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/notifications.md` | `f6f2a938bd01490b66ca270720143d6788f881da` | Responsibility, data, processing and interactions §§1–6 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/orders.md` | `634306158852f2ae9d8c06afd27fe7e2846f1e62` | Responsibility, scope, principles and interactions §§1–43 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/organizations.md` | `ecd8ea0abd29281ae01ee97b93a519662f34e884` | Ownership, boundaries and module interactions §§1–47, 47–162 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/payments.md` | `9c12fc8f0135442654371568bb06a64f5d795014` | Responsibility, ownership and interactions §§1–43; proposed boundaries 144–151 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/platform_accounting.md` | `dea10100ee5d886aba4df47d44d1f33407c45d95` | Ownership and boundaries §§1–6, especially 4.1–4.7 and 5 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/platform_promotions.md` | `d82dcb22f1bb1deb85dcc22834c528c899b3cef3` | Ownership, funding and interactions §§1–6 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/pos.md` | `251f43de2956ec1f7719989f09cc8f38119a20bd` | Responsibility, Offer boundary, integrations and local decisions §§1–98 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/pricing.md` | `9872647094d41c381b3dba55afcb4e40d8070f6b` | Responsibility, boundaries, consumers, traceability and open questions §§1–54 | complete | Whole file; pricing boundaries |
| `app-docs/returns.md` | `bca30275546e60cb39db094120ec326d65480c22` | Responsibilities, boundaries, data and interactions §§1–9 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/reviews.md` | `e1c20ecd71feb3c45c86c465572d6709a5b666ac` | Ownership, rules and module boundaries §§1–5, 89–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/search.md` | `d4085c4524ef0b9e2a57eb1b75cc9ff80c396326` | Responsibility, ownership and inter-module boundaries §§1–3, 105–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/settlements.md` | `8de4f6291c46a51a713a5bccf00b5f0999ea07e3` | Ownership, financial boundaries, disputes and interactions §§1–10 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/store_promotion.md` | `b3f95f39265edee0a143a02880a7c4722d7aeee9` | Ownership, channels and interactions §§1–end | complete | Whole file; seller promotion boundary |
| `app-docs/stores.md` | `65145f821e927ab475c8b492f804158daea4a98c` | Ownership, organization relationship, qualification and interactions §§1–8 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/support.md` | `dc858e984844c236745d532c670458f22a310148` | Responsibilities, financial boundaries and examples §§1–4; open questions §6 | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `app-docs/verification.md` | `648a59f0fc81e16f5ea58367af2da05fe9239b90` | Ownership, decisions, interactions and limits §§2–12, 113–end | partial | Targeted ownership/interaction review; historical audit not exhaustively reviewed |
| `docs/ARCHITECTURE_DESIGN_SEQUENCE.md` | `b12af3187a744fbdc094c5eb1713508a96b3702a` | §§3, 5, 6, AUDIT-07 checklist | partial | F-001/002, graph cuts; targeted review of cited material |
| `docs/DECISIONS.md` | `40a4462b7d1e9df26418182b56ab045ca82eff09` | D-006, D-009, D-033, D-045, D-047–052 | partial | ownership, channel and Composition; targeted review of cited material |
| `docs/ARCHITECTURE.md` | `fe9bfec4acfd9e8e118aba21fdf30f3ed1622030` | §§2–4, 7 | partial | F-001, boundaries and Composition; targeted review of cited material |
| `docs/LOGISTICS_MODEL.md` | `8dc0fa6d4694cc2d48813e76370329d9f4c3b718` | §§1–4 | partial | F-005/014, open delivery contracts; targeted review of cited material |
| `docs/SELLER_ONLINE_OFFLINE_MODES.md` | `22eff152c06f896af8297e44e2863f33796192f8` | reservation, local/central boundaries, SOD-OPEN-13 | partial | F-001/013, offline limitations; targeted review of cited material |
| `roadmap.md` | `3292fe996623d18bf7acdf1a4a7e602f9a2bd43a` | §§1–3, 6 | partial | phase/status context only; targeted review of cited material |
| `review-reports/03-inter-module-dependencies-review.md` | `85fa17ecdc768133c840ceecb7b1d8555add8cb8` | §§3, 6–9, 12–14 | partial | historical pair meanings and evidence limits; targeted review of cited material |
| `review-reports/04-audit-owner-assessment.md` | `776eb8a9ef6c0bbb6b55fbc1375ce08b606e1c92` | §§2–4 | partial | D-052 and reservation open question; targeted review of cited material |
| `review-reports/05-audit-final-report.md` | `e35263d9468159baa29ffd4816279a184ec8064b` | §§3–9, appendices A–B | partial | interaction scenarios and unresolved questions; targeted review of cited material |
| `review-reports/06-audit-final-report.md` | `07c7f70761c566ecfa4936ac7fe69e6375accd42` | §§1–3, 4–11, especially 10.6 and 10.7 | partial | accepted matrix, graph cuts, U series; targeted review of cited material |
| `review-reports/07-claude-independent-review.md` | `a127188ec5b2fe6cd3adcb1ea814b8bdbed03bae` | §§1–11 | complete | F-001…015 and K paths; targeted review of cited material |
| `review-reports/07-chatgpt-working-assessment.md` | `633fa0dea88a57e7af505f48b83c13df412e71a8` | §§1–7 | complete | A–I and scope; targeted review of cited material |

The earlier graph blob `c3a8a5a72cd56c8a2527cbfed95e9fb19b02420b` was read as the historical version of `review-reports/06-module-dependency-graph-review.md` (§9.3), partially reviewed for matrix equivalence. Future documents were excluded from the active count. No full semantic review of every legacy section is claimed.


## 15. Unresolved relationships and direction review

The accepted report §10.6 keeps U-01…U-27 outside the module graph. They have no provider endpoint and therefore cannot currently close a graph cycle. The following review preserves their unresolved status.

| Items | Source and conclusion |
|---|---|
| U-01/02 | Seller delivery policy and eligibility are separate from transport execution. `docs/LOGISTICS_MODEL.md` and D-009 do not settle the policy owner. |
| U-03…06 | Quote, Cart display, accepted Order snapshot and refund treatment are distinct. Their calculation/ownership remains open. |
| U-07/08 | Payer policy is separate from the obligation and actual collection. Payments is only a possible consumer. |
| U-09 | Commission, fee and deduction rules need a policy owner distinct from collection, settlement and accounting. |
| U-10/11 | Platform logistics margin/subsidy and accounting treatment span domains. D-009 distinguishes collected delivery amount from courier remuneration. |
| U-12…15 | Offer/Business Item mapping remains open. Orders and Search are inferred consumers, not confirmed edges. D-052 fixes domain ownership, not mapping keys or cardinality. |
| U-16/17 | Inventory owns Business Item and its optional Catalog reference; Catalog owns public identity. `app-docs/inventory.md` approved Catalog connection and D-050 support that reference. A separate mapping record, target level and revision semantics remain open. Claude's suggestion to close ownership is supported only for the existing reference. |
| U-18…21 | Online eligibility, actual connection, public publication and the application record are distinct. D-047/D-050/D-052 do not identify a single owner for all four. |
| U-22…27 | Platform staff identity and permissions span six consumers. Module-local roles do not establish a shared staff authority. Business membership in Organizations is a different concern. |

The direction review also found the following distinctions. These are review recommendations, not changes to accepted data.

- E-002/003 are sequence hypotheses. E-147 has a contact-read need; E-148 is audit-event provision and E-167 is an actor identifier reference. A source event does not imply a reverse provider call.
- E-012 has no proven Logistics read. Verification §§2,9 explicitly distinguishes ownership of operational vehicle data and qualification. E-025 describes a seller submission and does not establish a Catalog read of Inventory. D-050 and Inventory's publication section document coordination of publication through Composition.
- E-041 and E-048 lack established required Advertising→Organizations or Commerce→Organizations contracts. A reference via Stores is possible. E-168 draws on historical Cart/Stores behavior. E-129 is not a mandatory POS→Catalog call under D-052.
- E-089/090 are hypotheses. Sequence §5 and Pricing describe discount consumption via Pricing; Orders retains accepted snapshots. E-104/105 have financial component transfer language in the promotion documents, but direct consumption by Settlements versus order snapshots is open. E-106 and E-136/137 remain conditional or future model questions.
- E-120 inventory→notifications has no demonstrated direct need. `app-docs/catalog.md` approved reference updates names Catalog as event origin and Notifications as delivery owner. D-050 does not establish Inventory as a notification requester. A correction proposal would distinguish origin and consumer before any owner-approved graph change.
- E-155 says Audit can be used, which is not an implemented contract. E-172…175 distinguish approved platform audit scope from unconfirmed event publishers. D-049 establishes handoff and relevant Marketplace effects, not automatic publication by every named module. Audit §§1,5 requires the source to identify auditable operations.
- E-170/171 duplicate the same pairs as E-045/070 with unknown type. Current availability reads and conditional reservation commands should be recorded separately in any proposed clarification. E-093 and E-102 are particularly sensitive to confusing result flow with consumer direction.
- Platform Accounting §5 receives source information. The consumer graph can legitimately point from Accounting to the source even when information travels toward Accounting. The precise event subscription and code dependency direction remain open. Search/Advertising display similarly does not establish mutual invocation.

Several one-sided rows have meaningful support in the opposite module. E-061 has Pricing's B2B consumer entry, E-096 Orders' financial information entry, E-097 Returns' financial effects, E-109 Orders' returns reference and E-113 Payments' refund request boundary. These strengthen the evidence for the relationship but do not establish matching contract mechanics. Review evidence labels separately from relationship types before proposing any promotion.

## 16. Findings and severity

| Finding | Status | Potential severity | Confidence |
|---|---|---|---|
| Offer, price and promotion ownership | Confirmed | Low | High in domain boundaries |
| Sequence versus graph E-046/049 | Confirmed documentation discrepancy | Medium | High in mismatch, low in any specific remedy |
| Orders/Logistics authorization and result | Likely contract risk | High if stale/unauthorized results affect orders | High in gap, medium in impact, runtime likelihood unknown |
| Organizations/Verification result use | Contract ambiguity | Medium | High in ownership, medium in purpose |
| Settlements/Support approval and closure | Authority ambiguity | Medium, potentially high if money changes without authorization | High in gap, no evidence of automatic change |
| Cart reservation initiation | Conditional proposal versus current boundary | Medium | High in text, low in claim of two active initiators |
| Returns transport | Conditional documentation gap | Low to medium, depending on scope | High in missing Logistics contract, unknown MVP need |
| Infrastructure cycle | Graph observation with hypotheses | Informational | High in graph, unknown in runtime |
| Large domain SCC | Graph observation | Informational | High in calculation |
| Legacy import concern | Historical documented finding | High if repeated | High in existence of the note, unverified against code |

## 17. Proposals and owner decisions

All options are non-approved. Existing decisions remain authoritative.

1. **D7-1, dependency rule.** Clarify whether the no-cycle rule applies to code/public contract dependencies, all domain references, or both with separate checks. Separate reference, command, event and orchestration evidence to make the rule testable. A stricter rule on all current edges is simpler to state but may force unnecessary indirection.
2. **D7-2, Offer/Pricing.** Clarify whether the price reference requires a capability call and how Offer facts reach calculation. Passing validated context can reduce direct coupling, with freshness and validation costs. Direct public reads may simplify callers while increasing coupling. D-052 leaves identifier mapping open.
3. **D7-3, Orders/Logistics.** Decide which contract owns authorization, revocation, result correlation and failure handling before detailed fulfillment design. Commands plus result events, coordinated calls, and independent event contracts have different consistency and recovery costs. D-051 permits coordination and keeps domain rules with their owners.
4. **D7-4, financial authority.** Name the approval authority and the effect of a Support result. Settlements owns financial state, but the actor approving an adjustment is not documented. Independent approval can improve control while adding work and delay. Decide closure ordering and safe retries.
5. **Existing open items.** Confirm reservation timing and initiator, the disconnected inventory authority/reconciliation model, the need for return transport in scope, and the particular Organizations result consumers. Resolve at the appropriate design gate. No new business rule follows from this report.
6. **Graph corrections for owner review only.** Consider separate fields for data reference, command, result and implementation dependency. Review E-046/049, E-058, E-089/090, E-120 and duplicate pairs individually. Retain the accepted matrix until the owner authorizes a revision.

## 18. Differences and limitations

Claude extends the working assessment from three batches to all SCCs. Its K paths and structural sensitivity results reproduce. Its high Orders/Logistics priority is reasonable as potential impact, with historical evidence and uncertain runtime likelihood. Its F-013 is better characterized as conditional design tension. Its F-009 two-result interpretation is an inference. Its F-003 proposed downgrade and F-015 indirect-route proposals need owner review. ChatGPT's A–I assessments are substantially supported within their stated scope. Its claim of Settlements applying financial changes is an ownership statement, with approval still open. Neither report establishes a forbidden runtime cycle.

This review uses repository documents and the accepted graph, not deployed behavior. Legacy code, external repositories, test execution, actual imports and transaction traces were not independently inspected. Source sections describing past audits are secondary evidence. Contract payloads, timing, transaction boundaries, retries, authorization and offline reconciliation remain open. Partial document review is identified below. The edge index provides navigation to source mentions and inherited graph classifications. A text mention alone does not establish a contract or bilateral confirmation.

## 19. Handoff

ChatGPT and the owner can use the K paths and source register to review each proposed clarification. Prioritize Orders/Logistics and financial approval authority, then clarify the graph's mixed semantics and reservation boundaries. The verified graph does not authorize module redesign. AUDIT-07 is not owner-approved or finalized.

## Appendix A — Edge register and source navigation

Each row cites the accepted `review-reports/06-audit-final-report.md` §3 (SHA in the coverage register). Type/evidence are inherited, not upgrades. The two path columns give literal counterpart-name matches in the current endpoint documents, with line numbers at the registered blob SHA. These are navigation aids, not proof of a contract. A dash means no literal match. Some matches are historical or proposals. The substantive findings above distinguish these cases. Unresolved directions remain unresolved where only textual references exist.

| Edge | Consumer → provider | Type/evidence | Consumer source | Provider source |
|---|---|---|---|---|
| E-001 | accounts → geo | OC | `app-docs/accounts.md:L129,160,191` | `app-docs/geo.md:L61,65,83` |
| E-002 | accounts → audit | IH | `app-docs/accounts.md` — | `app-docs/audit.md:L52` |
| E-003 | accounts → notifications | IH | `app-docs/accounts.md` — | `app-docs/notifications.md:L23,48` |
| E-004 | organizations → accounts | RC | `app-docs/organizations.md:L28,30,40` | `app-docs/accounts.md:L14,15,16` |
| E-005 | organizations → verification | OD | `app-docs/organizations.md:L31,32,42` | `app-docs/verification.md:L60,138,147` |
| E-006 | organizations → geo | OD | `app-docs/organizations.md` — | `app-docs/geo.md:L68,210` |
| E-007 | organizations → audit | ID | `app-docs/organizations.md:L45,54,60` | `app-docs/audit.md:L53` |
| E-008 | verification → accounts | RD | `app-docs/verification.md:L55,60,96` | `app-docs/accounts.md:L17,199,244` |
| E-009 | verification → organizations | RC | `app-docs/verification.md:L60,138,147` | `app-docs/organizations.md:L31,32,42` |
| E-010 | verification → media_assets | RC | `app-docs/verification.md:L36,38,58` | `app-docs/media_assets.md` — |
| E-012 | verification → logistics | UH | `app-docs/verification.md:L142,206` | `app-docs/logistics.md:L15,27,76` |
| E-013 | verification → notifications | IC | `app-docs/verification.md:L207,227` | `app-docs/notifications.md:L57` |
| E-014 | verification → audit | ID | `app-docs/verification.md:L8,140,203` | `app-docs/audit.md` — |
| E-015 | stores → organizations | RC | `app-docs/stores.md:L10,31,45` | `app-docs/organizations.md:L34,50,63` |
| E-016 | stores → verification | OC | `app-docs/stores.md:L17,32,61` | `app-docs/verification.md:L20,27,56` |
| E-017 | stores → geo | RC | `app-docs/stores.md:L24,38,72` | `app-docs/geo.md:L74,160,168` |
| E-018 | stores → accounts | OD | `app-docs/stores.md:L30,69,186` | `app-docs/accounts.md:L48,105,150` |
| E-019 | stores → media_assets | OC | `app-docs/stores.md:L208` | `app-docs/media_assets.md:L91,93,97` |
| E-020 | catalog → measurement | RC | `app-docs/catalog.md:L21,101,117` | `app-docs/measurement.md:L7,17,24` |
| E-021 | catalog → media_assets | RC | `app-docs/catalog.md:L22,232,286` | `app-docs/media_assets.md:L20,29,59` |
| E-022 | catalog → accounts | OD | `app-docs/catalog.md:L284` | `app-docs/accounts.md:L28,137,138` |
| E-023 | catalog → notifications | ID | `app-docs/catalog.md:L252,293,445` | `app-docs/notifications.md:L74,82` |
| E-024 | catalog → audit | ID | `app-docs/catalog.md:L241,244,252` | `app-docs/audit.md:L54,88,91` |
| E-025 | catalog → inventory | UH | `app-docs/catalog.md:L20,297,298` | `app-docs/inventory.md:L18,23,80` |
| E-026 | media_assets → accounts | OD | `app-docs/media_assets.md:L100,103` | `app-docs/accounts.md` — |
| E-027 | media_assets → audit | ID | `app-docs/media_assets.md:L25,106,109` | `app-docs/audit.md` — |
| E-028 | search → catalog | RD | `app-docs/search.md:L25,41,82` | `app-docs/catalog.md:L23,252,291` |
| E-029 | search → commerce | RD | `app-docs/search.md:L26,42` | `app-docs/commerce.md` — |
| E-030 | search → pricing | RD | `app-docs/search.md:L27,43` | `app-docs/pricing.md` — |
| E-031 | search → stores | RD | `app-docs/search.md:L28,48,82` | `app-docs/stores.md` — |
| E-032 | search → inventory | OD | `app-docs/search.md:L29,73,75` | `app-docs/inventory.md` — |
| E-033 | search → geo | RD | `app-docs/search.md:L30,49,114` | `app-docs/geo.md` — |
| E-034 | search → b2b | RD | `app-docs/search.md:L8,31,52` | `app-docs/b2b.md` — |
| E-035 | search → advertising | OD | `app-docs/search.md:L32,61,62` | `app-docs/advertising.md:L34,59` |
| E-036 | search → reviews | OC | `app-docs/search.md:L33,68,69` | `app-docs/reviews.md:L51,99` |
| E-037 | advertising → catalog | OD | `app-docs/advertising.md:L35` | `app-docs/catalog.md` — |
| E-038 | advertising → commerce | OD | `app-docs/advertising.md:L36` | `app-docs/commerce.md` — |
| E-039 | advertising → stores | OD | `app-docs/advertising.md:L37` | `app-docs/stores.md` — |
| E-040 | advertising → payments | OC | `app-docs/advertising.md:L19,38,59` | `app-docs/payments.md:L25,32` |
| E-041 | advertising → organizations | UH | `app-docs/advertising.md` — | `app-docs/organizations.md` — |
| E-042 | advertising → notifications | ID | `app-docs/advertising.md` — | `app-docs/notifications.md:L52` |
| E-043 | commerce → catalog | RD | `app-docs/commerce.md:L13,17,24` | `app-docs/catalog.md:L18,120,129` |
| E-044 | commerce → stores | RD | `app-docs/commerce.md:L36,50,72` | `app-docs/stores.md:L34,74,165` |
| E-045 | commerce → inventory | RC | `app-docs/commerce.md:L7,12,36` | `app-docs/inventory.md:L18,22,23` |
| E-046 | commerce → pricing | RD | `app-docs/commerce.md:L7,12,17` | `app-docs/pricing.md:L20,51` |
| E-047 | commerce → measurement | OD | `app-docs/commerce.md:L23,29,33` | `app-docs/measurement.md:L18,25,148` |
| E-048 | commerce → organizations | UH | `app-docs/commerce.md` — | `app-docs/organizations.md:L119` |
| E-049 | pricing → commerce | OD | `app-docs/pricing.md:L20,51` | `app-docs/commerce.md:L7,12,17` |
| E-050 | pricing → store_promotion | RC | `app-docs/pricing.md:L22` | `app-docs/store_promotion.md:L47,69` |
| E-051 | pricing → platform_promotions | RC | `app-docs/pricing.md:L23` | `app-docs/platform_promotions.md:L23,35,64` |
| E-052 | store_promotion → commerce | OC | `app-docs/store_promotion.md:L45` | `app-docs/commerce.md:L151` |
| E-053 | store_promotion → accounts | RD | `app-docs/store_promotion.md:L51` | `app-docs/accounts.md` — |
| E-054 | store_promotion → organizations | RD | `app-docs/store_promotion.md:L51` | `app-docs/organizations.md` — |
| E-055 | store_promotion → audit | ID | `app-docs/store_promotion.md:L68` | `app-docs/audit.md` — |
| E-056 | platform_promotions → catalog | RD | `app-docs/platform_promotions.md:L34,46` | `app-docs/catalog.md` — |
| E-057 | platform_promotions → commerce | RD | `app-docs/platform_promotions.md:L34` | `app-docs/commerce.md:L36,152` |
| E-058 | platform_promotions → payments | OD | `app-docs/platform_promotions.md:L41` | `app-docs/payments.md` — |
| E-059 | platform_promotions → audit | ID | `app-docs/platform_promotions.md:L40,63` | `app-docs/audit.md` — |
| E-060 | b2b → commerce | RC | `app-docs/b2b.md:L19,20,28` | `app-docs/commerce.md:L17,83,107` |
| E-061 | b2b → pricing | RD | `app-docs/b2b.md:L20,28,51` | `app-docs/pricing.md:L32` |
| E-062 | b2b → stores | RC | `app-docs/b2b.md:L32,36,41` | `app-docs/stores.md:L16,17,65` |
| E-063 | b2b → verification | RC | `app-docs/b2b.md:L22,41` | `app-docs/verification.md:L132,133,205` |
| E-064 | b2b → organizations | RC | `app-docs/b2b.md:L22,50` | `app-docs/organizations.md:L53` |
| E-065 | b2b → notifications | ID | `app-docs/b2b.md` — | `app-docs/notifications.md:L59` |
| E-066 | cart → accounts | RD | `app-docs/cart.md:L23,131` | `app-docs/accounts.md:L119,129,150` |
| E-067 | cart → catalog | RD | `app-docs/cart.md:L24,35,100` | `app-docs/catalog.md:L25,289,339` |
| E-068 | cart → commerce | RD | `app-docs/cart.md:L25,79,89` | `app-docs/commerce.md:L36,50,73` |
| E-069 | cart → pricing | RD | `app-docs/cart.md:L26` | `app-docs/pricing.md:L30,51` |
| E-070 | cart → inventory | RC | `app-docs/cart.md:L27,75,79` | `app-docs/inventory.md:L18,165` |
| E-071 | cart → b2b | OC | `app-docs/cart.md:L29` | `app-docs/b2b.md` — |
| E-072 | cart → orders | RC | `app-docs/cart.md:L19,28,29` | `app-docs/orders.md:L30,70,86` |
| E-075 | orders → accounts | RC | `app-docs/orders.md:L27,74,75` | `app-docs/accounts.md:L120,121,129` |
| E-076 | orders → organizations | RC | `app-docs/orders.md:L28,110` | `app-docs/organizations.md:L52,119` |
| E-077 | orders → stores | RD | `app-docs/orders.md:L29,64,67` | `app-docs/stores.md:L188,192` |
| E-079 | orders → commerce | RD | `app-docs/orders.md:L31,86,105` | `app-docs/commerce.md:L7,36,50` |
| E-080 | orders → pricing | RC | `app-docs/orders.md:L31` | `app-docs/pricing.md:L30,42,51` |
| E-081 | orders → catalog | RD | `app-docs/orders.md:L32,55,105` | `app-docs/catalog.md:L25,290,339` |
| E-082 | orders → measurement | RD | `app-docs/orders.md:L33` | `app-docs/measurement.md` — |
| E-083 | orders → b2b | RC | `app-docs/orders.md:L34` | `app-docs/b2b.md:L12,23,28` |
| E-084 | orders → inventory | RC | `app-docs/orders.md:L15,35,45` | `app-docs/inventory.md:L14,18,83` |
| E-085 | orders → payments | RC | `app-docs/orders.md:L16,36,45` | `app-docs/payments.md:L21,32,36` |
| E-086 | orders → logistics | RC | `app-docs/orders.md:L15,37,45` | `app-docs/logistics.md:L12,29,49` |
| E-087 | orders → returns | OD | `app-docs/orders.md:L14,23,38` | `app-docs/returns.md:L53,75,101` |
| E-088 | orders → geo | OD | `app-docs/orders.md` — | `app-docs/geo.md:L80,218,357` |
| E-089 | orders → store_promotion | OH | `app-docs/orders.md` — | `app-docs/store_promotion.md:L41,49,69` |
| E-090 | orders → platform_promotions | OH | `app-docs/orders.md` — | `app-docs/platform_promotions.md:L37,64` |
| E-091 | orders → notifications | IC | `app-docs/orders.md:L40` | `app-docs/notifications.md:L49` |
| E-092 | orders → audit | ID | `app-docs/orders.md:L41,52` | `app-docs/audit.md:L56` |
| E-093 | payments → orders | OD | `app-docs/payments.md:L21,32,36` | `app-docs/orders.md:L16,36,45` |
| E-094 | payments → notifications | IC | `app-docs/payments.md:L32` | `app-docs/notifications.md:L50` |
| E-095 | payments → audit | ID | `app-docs/payments.md:L32,60` | `app-docs/audit.md:L57` |
| E-096 | settlements → orders | RD | `app-docs/settlements.md:L106,108,254` | `app-docs/orders.md:L17,39` |
| E-097 | settlements → returns | OD | `app-docs/settlements.md:L114,116,255` | `app-docs/returns.md:L24,57,78` |
| E-098 | settlements → payments | RC | `app-docs/settlements.md:L31,61,63` | `app-docs/payments.md:L23,24,32` |
| E-099 | settlements → logistics | RC | `app-docs/settlements.md:L122,124,132` | `app-docs/logistics.md:L17,28,30` |
| E-100 | settlements → commerce | OD | `app-docs/settlements.md:L134,136,140` | `app-docs/commerce.md` — |
| E-101 | settlements → b2b | OD | `app-docs/settlements.md:L134,138,140` | `app-docs/b2b.md:L51,78` |
| E-102 | settlements → support | RD | `app-docs/settlements.md:L144,148,152` | `app-docs/support.md:L33,45,56` |
| E-103 | settlements → pos | OD | `app-docs/settlements.md:L83,85,87` | `app-docs/pos.md` — |
| E-104 | settlements → store_promotion | OD | `app-docs/settlements.md` — | `app-docs/store_promotion.md:L41,50` |
| E-105 | settlements → platform_promotions | OD | `app-docs/settlements.md` — | `app-docs/platform_promotions.md:L29,38,65` |
| E-106 | settlements → advertising | OH | `app-docs/settlements.md` — | `app-docs/advertising.md:L39,59` |
| E-107 | settlements → notifications | ID | `app-docs/settlements.md` — | `app-docs/notifications.md:L58` |
| E-108 | settlements → audit | ID | `app-docs/settlements.md:L154,156,160` | `app-docs/audit.md` — |
| E-109 | returns → orders | RD | `app-docs/returns.md:L53,75,101` | `app-docs/orders.md:L14,23,38` |
| E-110 | returns → media_assets | RD | `app-docs/returns.md:L81,102` | `app-docs/media_assets.md` — |
| E-111 | returns → inventory | RD | `app-docs/returns.md:L21,55,76` | `app-docs/inventory.md` — |
| E-112 | returns → logistics | OD | `app-docs/returns.md:L22,54,80` | `app-docs/logistics.md` — |
| E-113 | returns → payments | RD | `app-docs/returns.md:L23,56,77` | `app-docs/payments.md:L22,32,37` |
| E-114 | returns → notifications | ID | `app-docs/returns.md:L59,108,134` | `app-docs/notifications.md:L56` |
| E-115 | returns → audit | ID | `app-docs/returns.md:L60,109,133` | `app-docs/audit.md` — |
| E-116 | inventory → measurement | RC | `app-docs/inventory.md:L18,132,136` | `app-docs/measurement.md:L158,185` |
| E-117 | inventory → organizations | RD | `app-docs/inventory.md:L18,180` | `app-docs/organizations.md:L34,51` |
| E-118 | inventory → stores | OC | `app-docs/inventory.md:L18,83,89` | `app-docs/stores.md:L35,56,75` |
| E-119 | inventory → catalog | OC | `app-docs/inventory.md:L18,23,80` | `app-docs/catalog.md:L20,297,298` |
| E-120 | inventory → notifications | IH | `app-docs/inventory.md` — | `app-docs/notifications.md` — |
| E-121 | pos → inventory | RC | `app-docs/pos.md:L7,9,35` | `app-docs/inventory.md:L3,12,14` |
| E-122 | pos → pricing | RC | `app-docs/pos.md:L88,89,100` | `app-docs/pricing.md:L29,51` |
| E-124 | pos → organizations | RC | `app-docs/pos.md:L42,59,93` | `app-docs/organizations.md:L34,51` |
| E-125 | pos → measurement | RC | `app-docs/pos.md:L72,95,100` | `app-docs/measurement.md:L153,155,156` |
| E-126 | pos → accounts | OD | `app-docs/pos.md:L59,100` | `app-docs/accounts.md` — |
| E-127 | pos → stores | OC | `app-docs/pos.md:L96` | `app-docs/stores.md:L36,76,85` |
| E-128 | pos → audit | ID | `app-docs/pos.md:L25,76,93` | `app-docs/audit.md` — |
| E-129 | pos → catalog | UH | `app-docs/pos.md:L31,72` | `app-docs/catalog.md` — |
| E-130 | platform_accounting → payments | RD | `app-docs/platform_accounting.md:L54,72,74` | `app-docs/payments.md:L26,32,39` |
| E-131 | platform_accounting → settlements | RD | `app-docs/platform_accounting.md:L54,76,78` | `app-docs/settlements.md:L17,39,98` |
| E-132 | platform_accounting → orders | OD | `app-docs/platform_accounting.md:L80,82,116` | `app-docs/orders.md` — |
| E-133 | platform_accounting → returns | OC | `app-docs/platform_accounting.md:L80,82,116` | `app-docs/returns.md:L58,79,107` |
| E-134 | platform_accounting → advertising | OD | `app-docs/platform_accounting.md:L84,86,117` | `app-docs/advertising.md:L39` |
| E-136 | platform_accounting → pos | OH | `app-docs/platform_accounting.md:L88,90,118` | `app-docs/pos.md:L43` |
| E-137 | platform_accounting → inventory | OH | `app-docs/platform_accounting.md:L88,90,119` | `app-docs/inventory.md` — |
| E-138 | platform_accounting → audit | ID | `app-docs/platform_accounting.md:L44,92,94` | `app-docs/audit.md:L43,59` |
| E-139 | logistics → orders | RD | `app-docs/logistics.md:L12,29,49` | `app-docs/orders.md:L15,37,45` |
| E-140 | logistics → stores | RC | `app-docs/logistics.md:L13,85,139` | `app-docs/stores.md:L39,77,205` |
| E-141 | logistics → accounts | RC | `app-docs/logistics.md:L15,27,87` | `app-docs/accounts.md:L201,235,246` |
| E-142 | logistics → organizations | OC | `app-docs/logistics.md:L15,27` | `app-docs/organizations.md:L33,43,55` |
| E-143 | logistics → verification | RC | `app-docs/logistics.md:L15,27,76` | `app-docs/verification.md:L142,206` |
| E-144 | logistics → geo | RC | `app-docs/logistics.md:L16,88,139` | `app-docs/geo.md:L86,90,222` |
| E-145 | logistics → inventory | OC | `app-docs/logistics.md:L14,139` | `app-docs/inventory.md` — |
| E-146 | logistics → notifications | ID | `app-docs/logistics.md` — | `app-docs/notifications.md:L51` |
| E-147 | notifications → accounts | RD | `app-docs/notifications.md:L23,48` | `app-docs/accounts.md` — |
| E-148 | notifications → audit | ID | `app-docs/notifications.md:L54,72` | `app-docs/audit.md:L61` |
| E-149 | notifications → geo | OD | `app-docs/notifications.md:L55` | `app-docs/geo.md` — |
| E-150 | reviews → accounts | RD | `app-docs/reviews.md:L49` | `app-docs/accounts.md` — |
| E-151 | reviews → orders | RD | `app-docs/reviews.md:L47,93` | `app-docs/orders.md` — |
| E-152 | reviews → logistics | OD | `app-docs/reviews.md:L48,93` | `app-docs/logistics.md` — |
| E-153 | reviews → catalog | OD | `app-docs/reviews.md:L45,60,67` | `app-docs/catalog.md` — |
| E-154 | reviews → stores | OD | `app-docs/reviews.md:L46,61,72` | `app-docs/stores.md` — |
| E-155 | reviews → audit | OH | `app-docs/reviews.md:L52,65` | `app-docs/audit.md` — |
| E-156 | support → accounts | RD | `app-docs/support.md:L28,43` | `app-docs/accounts.md` — |
| E-157 | support → organizations | RD | `app-docs/support.md:L29,43` | `app-docs/organizations.md` — |
| E-158 | support → orders | OD | `app-docs/support.md:L31,44,55` | `app-docs/orders.md` — |
| E-159 | support → logistics | OD | `app-docs/support.md:L35,44,55` | `app-docs/logistics.md` — |
| E-160 | support → payments | OD | `app-docs/support.md:L32,45,56` | `app-docs/payments.md` — |
| E-161 | support → settlements | OC | `app-docs/support.md:L33,45,56` | `app-docs/settlements.md:L144,148,152` |
| E-162 | support → reviews | OD | `app-docs/support.md:L36,46,57` | `app-docs/reviews.md:L50` |
| E-163 | support → verification | OD | `app-docs/support.md:L50,59` | `app-docs/verification.md` — |
| E-164 | support → media_assets | RD | `app-docs/support.md:L39,49` | `app-docs/media_assets.md` — |
| E-165 | support → notifications | ID | `app-docs/support.md:L37,47` | `app-docs/notifications.md:L53` |
| E-166 | support → audit | ID | `app-docs/support.md:L38,48` | `app-docs/audit.md:L60` |
| E-167 | audit → accounts | OD | `app-docs/audit.md:L52` | `app-docs/accounts.md` — |
| E-168 | cart → stores | UH | `app-docs/cart.md:L46,79,89` | `app-docs/stores.md:L187,192` |
| E-169 | store_promotion → inventory | OD | `app-docs/store_promotion.md:L46` | `app-docs/inventory.md` — |
| E-170 | commerce → inventory | UD | `app-docs/commerce.md:L7,12,36` | `app-docs/inventory.md:L18,22,23` |
| E-171 | cart → inventory | UD | `app-docs/cart.md:L27,75,79` | `app-docs/inventory.md:L18,165` |
| E-172 | logistics → audit | IH | `app-docs/logistics.md:L62,104` | `app-docs/audit.md` — |
| E-173 | inventory → audit | IH | `app-docs/inventory.md:L76` | `app-docs/audit.md:L58` |
| E-174 | pricing → audit | IH | `app-docs/pricing.md` — | `app-docs/audit.md` — |
| E-175 | commerce → audit | IH | `app-docs/commerce.md:L42` | `app-docs/audit.md` — |

## Appendix B — Recalculation

Run the following standard-library Python from the repository root at the recorded baseline. It reads the accepted matrix and prints cut counts, SCCs, simple cycles and minimum feedback sets for the nine-node component. Duplicate pairs use the first row ID for path display.

```python
import collections
import itertools
import re
from pathlib import Path

s = Path("review-reports/06-audit-final-report.md").read_text()
s = s.split("## ۳.", 1)[1].split("\n## ۴.", 1)[0]
rows = []
for line in s.splitlines():
    a = [v.strip() for v in line.split("|")[1:-1]]
    if len(a) != 11 or not re.fullmatch(r"E-\d+", a[0]):
        continue
    if not all(re.fullmatch(r"`\w+`", a[i]) for i in (1, 2)):
        continue
    t = {"وابستگی":"R", "همکاری":"O", "زیرساخت":"I", "نامشخص":"U"}[
        a[3].split("/")[0].split()[0]]
    e = {"تأییدشده":"C", "مستند":"D", "فرضیه/نیازمند":"H"}[
        a[4].replace("\u200c", " ").split()[0]]
    rows.append((a[0], a[1].strip("`"), a[2].strip("`"), t, e))

def adjacency(rs):
    g = collections.defaultdict(dict)
    for eid, u, v, _, _ in rs:
        g[u].setdefault(v, eid)
        g[v]
    return g

def components(g):
    # Mutual reachability gives the same SCC partition as Tarjan.
    def reach(start):
        seen, todo = {start}, [start]
        while todo:
            for v in g[todo.pop()]:
                if v not in seen:
                    seen.add(v)
                    todo.append(v)
        return seen
    reachability = {v: reach(v) for v in g}
    remaining, result = set(g), []
    while remaining:
        u = min(remaining)
        c = {v for v in remaining if v in reachability[u]
             and u in reachability[v]}
        remaining -= c
        if len(c) > 1:
            result.append(sorted(c))
    return sorted(result, key=lambda c: (-len(c), c))

def cycles(g):
    result = []
    for start in sorted(g):
        def walk(v, path, ids):
            for w, eid in g[v].items():
                if w == start:
                    result.append((path + [w], ids + [eid]))
                elif w > start and w not in path:
                    walk(w, path + [w], ids + [eid])
        walk(start, [start], [])
    return result

cuts = {
    "confirmed": [r for r in rows if r[4] == "C"],
    "RO documented": [r for r in rows if r[3] in "RO" and r[4] in "CD"],
    "ROU documented": [r for r in rows if r[3] in "ROU" and r[4] in "CD"],
    "R documented": [r for r in rows if r[3] == "R" and r[4] in "CD"],
    "RO all": [r for r in rows if r[3] in "RO"],
    "ROU all": [r for r in rows if r[3] in "ROU"],
    "all": rows,
}
for name, rs in cuts.items():
    g = adjacency(rs)
    print(name, len(rs), sum(map(len, g.values())), components(g),
          "cycles", len(cycles(g)))
g = adjacency(cuts["RO documented"])
large = set(components(g)[0])
cs = [set(ids) for path, ids in cycles(g) if set(path) <= large]
pool = sorted(set.union(*cs))
for n in range(1, 5):
    solutions = [c for c in itertools.combinations(pool, n)
                 if all(set(c) & cycle for cycle in cs)]
    print("feedback size", n, solutions)
```
