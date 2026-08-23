# Ticketing System

## 1. Metadata

- Status: Mixed — canonical terminal free-ticket lifecycle; broader ticketing areas remain Draft
- Version: 0.3
- Owner: Mustafa / JoinFolk
- Last reviewed: 2026-08-23
- Source confidence: Terminal production acceptance evidence + tracked migrations/source + prior audit summary
- canonical: true for Section 23; false for explicitly deferred broader areas

## 2. Purpose

This document is the platform-level specification for the JoinFolk Ticketing System. Section 23 is the canonical, production-proven free-ticket lifecycle accepted by `FUNC-TICKET-001`; the remaining draft sections continue to track broader ticketing areas that were not proven by that closure.

It records known ticketing concepts, accepted authority boundaries, known risk areas, and areas that still require verification. Any older “unknown” statement in this document is superseded only for the terminal free-ticket slice explicitly defined in Section 23; it continues to apply to paid commerce, transfer/gift, public sharing, and other unaccepted behavior.

## 3. Ticketing System Definition

The Ticketing System is the JoinFolk product domain for ticketing behavior.

Known facts:

- Ticketing is a JoinFolk product domain.
- Commerce model may include ticketing.
- Dashboard may support ticketing/product management.

Unknown / needs verification:

- The exact ticketing schema.
- The exact ticket product schema.
- The exact ticket lifecycle/status flow.
- The exact dashboard route, component, and service ownership for ticketing tools.
- The exact relationship between ticketing, commerce, reservations, wallet/ownership, check-in, staff scanner, venue/business tools, notifications, and public sharing.

## 4. Ticketing Authority Model

### What frontend may own

Frontend surfaces may own user experience concerns, subject to backend enforcement for security-sensitive behavior.

Frontend-owned behavior may include:

- Form presentation.
- Ticket/product management UX.
- Scanner UX.
- Local draft state.
- Client-side validation for usability.
- Loading, empty, and error states.
- Dashboard navigation and workflow composition.

Unknown / needs verification:

- Exact dashboard routes for ticketing/product management.
- Exact dashboard components for ticketing tools.
- Exact frontend service boundaries.
- Exact mobile, dashboard, web/public, and scanner UX behavior.

### What backend/RPC/RLS must enforce

Backend, RPC, and RLS must enforce security-sensitive ticketing behavior.

Security-sensitive behavior includes:

- Ticket ownership authority.
- Wallet ownership authority.
- Check-in authority.
- Staff scanner authority.
- Which viewer roles may access ticketing data.
- Which viewer roles may create, update, or manage ticket products.
- Which viewer roles may check in tickets.
- Which viewer roles may operate staff scanner behavior.
- Which viewer roles may access ticket queues.
- Any ticketing behavior that affects commerce, reservations, wallet/ownership, check-in, public sharing, notifications, or venue/business tools.

Unknown / needs verification:

- Exact ticketing RLS policies.
- Exact ticketing RPC authorization model.
- Exact accepted backend contracts.
- Exact accepted ownership authority model.

### What must never be frontend-only

The following must never rely only on frontend checks:

- Ticket ownership authority.
- Wallet ownership authority.
- Check-in authority.
- Staff scanner authority.
- Ticket lifecycle/status changes.
- Ticket product creation, update, or management.
- Purchase, request, claim, gift, or transfer behavior.
- Product-section mapping behavior.
- Public sharing visibility rules for ticketing.
- Any operation involving viewer roles, personas, tiers, commerce, reservations, venue/business tools, notifications, ownership, check-in, or staff scanner access.

## 5. Known Ticketing Concepts Draft

Known ticketing concepts:

- Tickets.
- Ticket products.
- Ticket ownership.
- Wallet ownership.
- Ticket lifecycle/status flow.
- Purchase/request/claim/gift/transfer concepts.
- Check-in.
- Staff scanner.
- Ticket/product-section mapping.
- Dashboard ticketing/product management.

Known related product areas:

- Event lifecycle.
- Viewer roles.
- Personas and tiers.
- Commerce.
- Reservations.
- Wallet/ownership.
- Check-in.
- Staff scanner.
- Venue/business tools.
- Product-section mapping.
- Notifications.
- Public sharing.

Unknown / needs verification:

- Exact domain vocabulary.
- Which concepts exist as persisted backend entities.
- Which concepts exist only as frontend UX.
- Which concepts are authoritative in backend/RPC/RLS.

## 6. Known Schema / RPC Concept Names Draft

Prior project context mentioned tables or concepts such as:

- `tickets`
- `event_ticket_products_v1`

Prior audit/project context mentioned RPC or RPC-like names related to ticketing. Names outside the terminal contract remain concepts only until verified. The production-proven terminal contract in Section 23 binds `public.tickets`, commerce order/line/issuance provenance, scanner state, and `public.undo_checkin_ticket_v2`.

Known RPC/RPC-like concept names:

- `get_event_ticket_queue_v2`
- `checkin_ticket_by_id_v2`
- `get_event_ticket_products_v1`
- `upsert_event_ticket_product_v2`
- `get_event_product_section_usage_v1`

Unknown / needs verification:

- Whether these schema/RPC-like names exist in the accepted backend.
- Whether these names are current.
- Whether these names are exposed to frontend clients.
- Exact table schemas.
- Exact RPC parameters.
- Exact RPC return shapes.
- Exact error behavior.
- Exact authorization behavior.
- Exact RLS behavior.

## 7. Non-Accepted Ticketing Areas

The following areas are not accepted yet except for the bounded terminal free-ticket lifecycle in Section 23:

- Exact ticketing schema.
- Exact ticket product schema.
- Exact ticket ownership model.
- Exact wallet ownership model.
- Ticket lifecycle/status behavior outside the accepted `valid -> checked_in -> valid` scan/Undo slice.
- Paid purchase, request, claim, gift, and transfer behavior. Free acquisition is accepted only as specified in Section 23.
- Check-in behavior outside the accepted staff scan contract.
- Staff scanner behavior outside the accepted event-bound QR scan contract.
- Exact ticketing RPC contracts.
- Exact ticketing RLS policies.
- Exact product-section mapping behavior.
- Exact public sharing behavior for ticketing.
- Exact dashboard route/component/service ownership for ticketing tools.

These areas must remain Unknown / Needs verification until verified through accepted source material.

## 8. Ticket Lifecycle / Status Draft

Known facts:

- Ticketing is a JoinFolk product domain.
- Ticketing behavior may interact with event lifecycle.
- Ticketing behavior may interact with check-in and staff scanner.

Unknown / needs verification:

- Exact ticket lifecycle states.
- Exact ticket statuses.
- Whether ticket statuses are affected by purchase, request, claim, gift, transfer, reservation, wallet ownership, check-in, or staff scanner behavior.
- Whether ticket lifecycle state affects public sharing.
- Whether ticket lifecycle state affects commerce, reservations, notifications, or venue/business tools.
- Whether lifecycle/status is represented in frontend state, backend schema, RPC behavior, or RLS policies.

For the terminal free-ticket slice, `valid` and `checked_in` and the scan/Undo transitions between them are accepted in Section 23. Statuses and transitions outside that slice remain unaccepted here.

## 9. Ticket Products Draft

Known facts:

- Dashboard may support ticketing/product management.
- Prior project context mentioned `event_ticket_products_v1`.
- Prior audit/project context mentioned RPC or RPC-like concepts for getting and upserting event ticket products.

Unknown / needs verification:

- Exact ticket product schema.
- Exact ticket product lifecycle.
- Exact ticket product management behavior.
- Whether ticket products are event-specific, venue-related, commerce-related, or shared across contexts.
- Which viewer roles may create, update, or manage ticket products.
- Whether ticket products interact with reservations, product-section mapping, public sharing, notifications, wallet/ownership, or check-in.
- Exact RPC contracts for ticket product reads or updates.

No exact ticket product behavior is accepted in this draft.

## 10. Ticket Ownership / Wallet Draft

Known facts:

- Ticket ownership authority is security-sensitive.
- Wallet ownership authority is security-sensitive.
- Ticketing behavior may interact with wallet/ownership.

Unknown / needs verification:

- Exact ticket ownership model.
- Exact wallet ownership model.
- Whether ticket ownership and wallet ownership are separate or overlapping authorities.
- Which backend/RPC/RLS behavior enforces ownership authority.
- Whether ownership changes through purchase, request, claim, gift, transfer, reservation, or check-in flows.
- Whether ownership is visible in mobile, dashboard, web/public, or staff scanner surfaces.

No exact ticket ownership or wallet ownership behavior is accepted in this draft.

## 11. Purchase / Request / Claim / Gift / Transfer Draft

Known facts:

- Paid purchase, request, claim, gift, and transfer behavior is not accepted yet. The amount-due-zero free acquisition path is accepted in Section 23.
- Ticketing behavior may interact with commerce, reservations, wallet/ownership, notifications, and public sharing.

Unknown / needs verification:

- Whether purchase, request, claim, gift, or transfer flows exist as accepted product behavior.
- Exact behavior for purchase flows.
- Exact behavior for request flows.
- Exact behavior for claim flows.
- Exact behavior for gift flows.
- Exact behavior for transfer flows.
- Which viewer roles may initiate or complete each flow.
- Which backend/RPC/RLS rules enforce each flow.
- Whether these flows affect ticket lifecycle/status, ownership, wallet, reservations, notifications, commerce, check-in, staff scanner, or public sharing.

The free acquisition behavior in Section 23 is accepted. Paid purchase/provider integration, request, claim, gift, and transfer behavior remains outside this acceptance.

## 12. Check-in / Staff Scanner Draft

Known facts:

- Check-in authority is security-sensitive.
- Staff scanner authority is security-sensitive.
- Ticketing behavior may interact with check-in and staff scanner.
- Prior audit/project context mentioned RPC or RPC-like concepts for ticket queue and check-in by ticket id.

Unknown / needs verification:

- Check-in behavior outside the event-bound QR scan and canonical ticket-state transition accepted in Section 23.
- Exact staff scanner behavior.
- Exact ticket queue behavior.
- Which viewer roles may check in tickets.
- Which viewer roles may use staff scanner behavior.
- Whether check-in affects ticket lifecycle/status, wallet/ownership, reservations, notifications, public sharing, commerce, or venue/business tools.
- Exact RPC contracts for ticket queue and check-in behavior.
- Exact RLS policies for ticket queue and check-in behavior.

The bounded production behavior in Section 23 is accepted. Other scanner modes and check-in behavior remain subject to targeted verification.

## 13. Ticket / Product-Section Mapping Relationship

Known facts:

- Dashboard audit found ticket/product-section mapping as a high-risk area.
- Ticketing behavior may interact with product-section mapping.
- Prior audit/project context mentioned an RPC or RPC-like concept named `get_event_product_section_usage_v1`.

Unknown / needs verification:

- Exact product-section mapping behavior.
- Whether product-section mapping is ticket-specific, event-specific, venue-specific, commerce-specific, or shared.
- Whether product-section mapping affects ticket availability, reservation availability, commerce, venue/business tools, check-in, staff scanner, or public sharing.
- Which system is authoritative for mapping validation.
- Which backend/RPC/RLS behavior enforces mapping rules.
- Which dashboard components expose mapping UX.

No exact product-section mapping behavior is accepted in this draft.

## 14. Relationship to Product Domains

### Personas and tiers

Known relationship:

- Ticketing behavior may interact with personas and tiers.

Unknown / needs verification:

- Whether personas or tiers affect ticket access, ticket product management, ownership, wallet behavior, purchase/request/claim/gift/transfer behavior, check-in, staff scanner, notifications, or public sharing.

### Event lifecycle

Known relationship:

- Ticketing behavior may interact with event lifecycle.

Unknown / needs verification:

- Whether event lifecycle state affects ticket products, ticket availability, ownership, reservations, purchase/request/claim/gift/transfer behavior, check-in, staff scanner, notifications, or public sharing.

### Viewer roles

Known relationship:

- Ticketing behavior may interact with viewer roles.

Unknown / needs verification:

- Exact viewer-role rules for ticket access, product management, ownership, wallet behavior, purchase/request/claim/gift/transfer behavior, check-in, staff scanner, reservations, notifications, and public sharing.

### Commerce

Known relationship:

- Commerce model may include ticketing.
- Ticketing behavior may interact with commerce.

Unknown / needs verification:

- Exact commerce relationship.
- Whether ticket products, ownership, purchase/request/claim/gift/transfer behavior, reservations, product-section mapping, or public sharing affect commerce.

### Reservations

Known relationship:

- Ticketing behavior may interact with reservations.

Unknown / needs verification:

- Exact relationship between ticketing and reservations.
- Whether reservations affect ticket lifecycle/status, ownership, purchase/request/claim/gift/transfer behavior, check-in, staff scanner, or public sharing.

### Wallet/ownership

Known relationship:

- Ticketing behavior may interact with wallet/ownership.
- Ticket ownership authority is security-sensitive.
- Wallet ownership authority is security-sensitive.

Unknown / needs verification:

- Exact ownership model.
- Exact wallet model.
- Exact authority boundary between tickets and wallet ownership.

### Venue/business tools

Known relationship:

- Ticketing behavior may interact with venue/business tools.
- Ticketing behavior may interact with product-section mapping.

Unknown / needs verification:

- Exact relationship between ticketing and venue/business tools.
- Whether venue/business tools affect ticket products, product-section mapping, reservations, check-in, staff scanner, commerce, or public sharing.

### Notifications

Known relationship:

- Ticketing behavior may interact with notifications.

Unknown / needs verification:

- Which ticketing flows trigger notifications.
- Whether notifications are triggered by ownership changes, purchase/request/claim/gift/transfer behavior, reservations, check-in, ticket product changes, or public sharing.

### Staff scanner

Known relationship:

- Ticketing behavior may interact with staff scanner.
- Staff scanner authority is security-sensitive.

Unknown / needs verification:

- Exact staff scanner authority model.
- Exact relationship between staff scanner, check-in, ticket queue, viewer roles, and event lifecycle.

### Public sharing

Known relationship:

- Ticketing behavior may interact with public sharing.

Unknown / needs verification:

- Exact public sharing behavior for ticketing.
- Whether public sharing exposes ticket products, availability, ownership information, reservation information, check-in information, commerce information, or venue/business information.

## 15. Cross-Surface Consistency Requirements

### Mobile

Accepted terminal ticket behavior:

- Host Undo is reachable through `Control -> Host Event -> Ticket Queue -> checked-in ticket -> Undo`.
- The existing backend RPC remains authoritative; client visibility, confirmation, pending state, refresh, and normalized errors are UX responsibilities.

Unknown / needs verification outside that accepted slice:

- Whether mobile supports ticketing tools.
- Whether mobile consumes ticket data, ticket products, ownership/wallet data, reservation data, check-in data, scanner data, notifications, public sharing data, or product-section mapping data.
- Which mobile behavior must match dashboard, web/public, scanner, or backend behavior.

### Dashboard

Known facts:

- Dashboard may support ticketing/product management.
- Dashboard audit found ticket/product-section mapping as a high-risk area.
- The owner-oriented ticket route `/events/:id/tickets` exposes Undo only when `row.ticket_status === "checked_in"` and calls the canonical backend authority.

Unknown / needs verification:

- Dashboard route/component/service ownership outside the accepted `/events/:id/tickets` Undo slice.
- Exact dashboard ticket product management behavior.
- Exact dashboard product-section mapping behavior.
- Exact dashboard reservation, ownership, check-in, staff scanner, notification, or public sharing behavior related to ticketing.

### Web/Public

Known relationship:

- Ticketing behavior may interact with public sharing.

Unknown / needs verification:

- Whether ticketing has public pages or public share views.
- Exact public visibility rules.
- Exact public ticket product, availability, ownership, reservation, commerce, venue/business, check-in, or scanner exposure.

### Supabase Backend

Known requirement:

- Backend/RPC/RLS must enforce security-sensitive ticketing behavior.

Unknown / needs verification:

- Exact schema.
- Exact RPC contracts.
- Exact RLS policies.
- Exact backend ownership boundaries.
- Exact enforcement model for ownership, wallet, check-in, staff scanner, and product-section mapping.

## 16. Security Risks

Known risks:

- Ticket/product-section mapping is high risk.
- Ticket ownership authority is security-sensitive.
- Wallet ownership authority is security-sensitive.
- Check-in authority is security-sensitive.
- Staff scanner authority is security-sensitive.
- Security-sensitive ticketing behavior must be enforced by backend/RPC/RLS, not frontend-only checks.

Security risks to verify:

- Unauthorized ticket access.
- Unauthorized ticket product creation or update.
- Unauthorized ticket ownership or wallet ownership changes.
- Unauthorized purchase/request/claim/gift/transfer behavior.
- Unauthorized check-in.
- Unauthorized staff scanner access.
- Unauthorized ticket queue access.
- Unauthorized public exposure of ticketing data.
- Commerce or reservation manipulation through ticketing behavior.
- Commerce or ticketing manipulation through product-section mapping.
- Dashboard-only checks being treated as enforcement.

## 17. Determinism Risks

Known determinism risks:

- Exact ticket lifecycle/status flow is not accepted yet.
- Exact purchase/request/claim/gift/transfer behavior is not accepted yet.
- Exact check-in behavior is not accepted yet.
- Exact staff scanner behavior is not accepted yet.
- Exact product-section mapping behavior is not accepted yet.

Risks to verify:

- Inconsistent ticket status interpretation across surfaces.
- Different surfaces deriving ownership authority differently.
- Wallet ownership diverging from ticket ownership.
- Check-in or staff scanner behavior producing inconsistent results across surfaces.
- Product-section mapping producing different results across dashboard, backend, commerce, reservations, venue/business tools, or public sharing surfaces.
- Notifications triggered inconsistently by ticketing behavior.

## 18. Maintainability Risks

Known maintainability risks:

- Dashboard route/component/service ownership for ticketing tools is not accepted yet.
- Exact ticketing RPC contracts are not accepted yet.
- Exact ticketing schema is not accepted yet.
- Exact product-section mapping behavior is not accepted yet.

Risks to verify:

- Ticketing behavior scattered across surfaces without clear ownership.
- RPC-like names or schema-like names used as implicit contracts before verification.
- Frontend components encoding security-sensitive rules.
- Ownership, wallet, check-in, scanner, ticket product, and product-section mapping logic duplicated across surfaces.
- Commerce, reservation, notification, or public sharing coupling without accepted ownership documentation.

## 19. Current Known Implementation

Current accepted implementation includes the terminal free-ticket slice in Section 23 and the following broader facts:

- Ticketing is a JoinFolk product domain.
- Commerce model may include ticketing.
- Dashboard may support ticketing/product management.
- Dashboard audit found ticket/product-section mapping as a high-risk area.
- Ticket ownership authority is security-sensitive.
- Wallet ownership authority is security-sensitive.
- Check-in authority is security-sensitive.
- Staff scanner authority is security-sensitive.
- Prior project context mentioned tables or concepts such as `tickets` and `event_ticket_products_v1`.
- RPC-like names outside Section 23 remain unaccepted until separately verified.

Unknown / needs verification:

- Exact accepted implementation across frontend, backend, RLS, dashboard, mobile, web/public, check-in, staff scanner, wallet/ownership, commerce, reservations, notifications, and venue/business surfaces.

## 20. Unknowns / Needs Verification

The following must be verified before v1.0:

- Exact ticketing schema.
- Exact ticket product schema.
- Exact ticket ownership model.
- Exact wallet ownership model.
- Ticket lifecycle/status behavior outside the accepted free acquisition, scan, and Undo transitions.
- Paid purchase/provider, request, claim, gift, and transfer behavior.
- Check-in and scanner modes outside the accepted event-bound QR path.
- Exact ticketing RPC contracts.
- Exact ticketing RLS policies.
- Exact product-section mapping behavior.
- Exact public sharing behavior for ticketing.
- Exact dashboard route/component/service ownership for ticketing tools.
- Exact relationship between ticketing and personas/tiers.
- Exact relationship between ticketing and event lifecycle.
- Exact relationship between ticketing and viewer roles.
- Exact relationship between ticketing and commerce.
- Exact relationship between ticketing and reservations.
- Exact relationship between ticketing and wallet/ownership.
- Exact relationship between ticketing and venue/business tools.
- Exact relationship between ticketing and notifications.

## 21. Acceptance Criteria for v1.0

Ticketing System v1.0 can be accepted only after verification establishes:

- Accepted ticketing domain vocabulary.
- Accepted ticketing schema.
- Accepted ticket product schema.
- Accepted ticket lifecycle and status model.
- Accepted ticket ownership model.
- Accepted wallet ownership model.
- Accepted purchase/request/claim/gift/transfer behavior.
- Accepted check-in behavior.
- Accepted staff scanner behavior.
- Accepted product-section mapping behavior.
- Accepted public sharing behavior for ticketing.
- Accepted RPC contracts, including parameters, return shapes, errors, and authorization behavior.
- Accepted RLS policies.
- Accepted cross-surface ownership for mobile, dashboard, web/public, staff scanner, and Supabase backend.
- Accepted security-sensitive enforcement boundaries.
- Accepted maintainability ownership for routes, components, services, backend contracts, RLS, ownership, check-in, scanner, commerce, reservations, notifications, and public sharing.

Until these broader criteria are met, the document remains mixed-status. Section 23 is canonical and must not be downgraded by unresolved adjacent areas.

## 22. Open Questions

- What is the accepted ticketing schema?
- What is the accepted ticket product schema?
- What additional ticket lifecycle statuses and transitions are needed beyond the accepted `valid -> checked_in -> valid` slice?
- What is the accepted ticket ownership model?
- What is the accepted wallet ownership model?
- How do ticket ownership and wallet ownership relate?
- Which paid purchase, request, claim, gift, or transfer flows should become accepted product behavior? The free path is already bounded by Section 23.
- Which viewer roles can access tickets, manage ticket products, change ownership, check in tickets, or use staff scanner behavior?
- What additional check-in behavior is required beyond the accepted event-bound QR scan?
- What additional staff scanner modes require acceptance?
- What is the accepted ticket queue behavior?
- What is the accepted ticket/product-section mapping behavior?
- Which backend/RPC/RLS rules enforce ticket/product-section mapping?
- How does ticketing interact with event lifecycle?
- How does ticketing interact with commerce?
- How does ticketing interact with reservations?
- How does ticketing interact with venue/business tools?
- Which ticketing flows trigger notifications?
- What ticketing data, products, availability, ownership, reservation, commerce, venue/business, check-in, or scanner information can be publicly shared?
- What dashboard routes, components, and services own ticketing/product management?
- Which surfaces support ticketing today: mobile, dashboard, web/public, staff scanner, and Supabase backend?

## 23. Canonical Terminal Free-Ticket Lifecycle — FUNC-TICKET-001

### Scope and authority

This section is canonical for the shared production free-ticket path. It is not event-, seat-, or user-specific. Seat `C5` was only the production acceptance canary and must never appear in product logic.

Authority follows the JoinFolk governance hierarchy: terminal production logs/final evidence, hashed evidence artifacts, tracked commits and migrations, this Handbook contract, local source inspection, then memory or inference. The Handbook records stable architecture; the evidence artifact proves the specific production execution.

### Canonical flow

```text
event
  -> event ticket product
  -> commerce order
  -> commerce order line
  -> commerce issuance
  -> ticket
  -> reserved seat binding when applicable
  -> public.tickets.code QR authority
  -> event-scoped staff scan
  -> checked_in
  -> optional safe Undo
  -> valid
```

For an amount due of zero, the order and ticket issuance path completes without an external payment provider. Paid `amount_due > 0` behavior and payment-provider integration were not proven by `FUNC-TICKET-001`; they remain separately scoped and must stay payment-gated.

### Provenance and identity

Ticket issuance provenance is carried by:

- `public.tickets.source_order_id`: the originating commerce order.
- `public.tickets.source_order_line_id`: the canonical `public.commerce_order_lines.id` that binds product and line identity.
- `public.tickets.source_issuance_id`: the canonical `public.commerce_order_issuances.id` that binds the issuance attempt/ledger identity.

Reserved tickets retain event, product, section, seat ID, and seat-label binding. QR authority remains `public.tickets.code`; clients may render its product URI but documentation and operational evidence must not disclose actual ticket codes.

### Check-in and Undo authority

Primary check-in persistence is `public.tickets.status` plus `public.tickets.checked_in_at`; `checked_in_by` records the actor where applicable. A successful staff scan transitions an event-bound valid ticket to `checked_in`. A separate `public.checkin_proofs` row is not mandatory for the production staff scanner path. `checkin_proofs` is optional/shareable proof infrastructure, not the primary check-in state authority.

The canonical Undo mutation is `public.undo_checkin_ticket_v2`. It must:

- transition `checked_in -> valid`;
- clear `checked_in_at`, `checked_in_by`, and `receipt_token`;
- refresh `updated_at` using the canonical timestamp convention;
- delete an optional proof only with the exact `ticket_id + event_id` predicate;
- treat a missing ticket-specific proof as a valid no-op; and
- never broaden deletion to `event_id + user_id + method` or delete another ticket's proof.

`public.remove_ticket_checkin_proof_v1` is shared proof infrastructure. Its global behavior is not the canonical ticket-specific Undo cleanup contract and must not be casually rewritten as part of an Undo UI or lifecycle change.

### Operator surfaces

- Mobile host surface: `Control -> Host Event -> Ticket Queue -> checked-in ticket -> Undo`.
- Web owner surface: `/events/:id/tickets -> checked-in ticket -> Undo Check-in`.
- Web visibility predicate: `row.ticket_status === "checked_in"`.

Both surfaces require explicit confirmation, one mutation per confirmation, per-ticket pending/double-submit protection, state/count refresh after success, and normalized safe errors. Neither frontend may duplicate backend proof cleanup or authorization logic. The current Web ticket route remains owner-oriented; scanner/manager Web route parity is not claimed by this acceptance.

### Terminal production acceptance

`FUNC-TICKET-001` proved exactly one free acquisition, reserved-seat binding, canonical order/line/issuance provenance, QR rendering, staff QR recognition, exactly-once check-in, safe Undo, Mobile Undo reachability, Web Undo parity, exactly one Web Undo mutation, final restoration to `valid`, no unrelated proof deletion, and no duplicate order or ticket creation.

The terminal evidence is:

- [func_ticket_001_terminal_evidence_closure_v1.json](../../joinfolk-evidence/changes/JF-V2/V2-01/FUNC-TICKET-001-TERMINAL-CLOSURE-V1/func_ticket_001_terminal_evidence_closure_v1.json)
- SHA-256: `EAFD705D386658E49B75A17C687997F51348FD1EB17D5F1F43F791C247AAAF30`

The linked evidence is in the sibling `joinfolk-evidence` repository under the common `C:/dev` workspace. No raw production log, QR value, credential, or token belongs in the Handbook.

### Regression and reopen contract

The issue is `CLOSED_PROVEN` and `DO_NOT_REOPEN_UNLESS_CONTRADICTORY_HARD_EVIDENCE_APPEARS`. Normal ticket acquisition, scanning, check-in, Undo, multi-event, or multi-user production use is runtime behavior and does not reopen the gate. Periodic/manual retesting alone is not a reopen reason.

Use targeted regression when a change touches ticket acquisition or issuance, commerce order/line binding, provenance, reserved-seat binding, QR authority, scanner RPC/functions, ticket state lifecycle, `undo_checkin_ticket_v2`, proof cleanup, Mobile Ticket Queue, Web Tickets/Undo, or their authorization contract. Reopen only for contradictory hard production evidence such as a real bug, telemetry/log contradiction, schema drift, failed migration, regression-test failure, or user-visible behavior that contradicts this terminal contract. Do not prescribe a broad audit.

### Developer impact map

| Change | Targeted contract checks |
|---|---|
| New ticket transfer feature | Provenance continuity, QR ownership/authority, ticket status lifecycle, and check-in binding |
| New scanner mode | Scanner RPC, event binding, `checked_in` transition, concurrency, and idempotency |
| New Undo UI | Same canonical RPC, confirmation, per-ticket pending protection, refresh, normalized errors, and route/role boundary |
| Issuance or order-line change | Exactly-once order/ticket creation, all three provenance fields, product/seat binding, and free-vs-paid gating |
| Proof infrastructure change | Ticket state remains primary; missing proof is a no-op; no cross-ticket deletion |
