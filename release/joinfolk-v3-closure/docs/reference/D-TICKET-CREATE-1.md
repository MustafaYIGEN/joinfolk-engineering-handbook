# JF027-D-TICKET-CREATE-1 — Owner ruling on D13-INVENTORY-10 (Mobile create: entry modes, capacity, price vs products)

Pending-record (RECORDS-2b). Sources: `D13-INVENTORY-10.md` (primary, with the verifier's corrections saved as `D13-INVENTORY-10-CORRECTIONS.md` — the six table names in §2.3/§3.2/§5.1 are wrong; the real names are `event_ticket_products_v1`, `event_ticket_product_areas`, `event_layout_areas`, `event_layout_seats`, `event_layout_snapshots`, `event_area_plan_requests_v1`; order RPCs `create_commerce_order_v1/v2`, `create_ticket_order_v1`; publish path = `publish_event_with_groups_and_snapshot_v3` → `_event_publish_readiness_guard_v1` → `TICKET_PRODUCTS_REQUIRED` at `20260606_publish_readiness_guard.sql:89`). Context: D-ENTITY-1 (free launch, `paid_ticketing` off).

## 1. Model confirmed (Owner intent stands)
Ticketing = multiple products per Event (`event_ticket_products_v1`, section overrides, area products); sales capacity comes from products/areas; `events.capacity` is informational only. The **Dashboard is the product workstation**; Mobile create does not get a product editor (P10 `MOBILE-PRODUCTS-1` at the earliest).

## 2. Launch scope (switch off) — D-13 + S-PW-R3
- **D-13 `D13-CREATE-FIXES`**: (a) "Rezervasyonlu" shown only when the active host is `semi_pro` — fix all three client spots: `CreateFlowSteps.tsx:228`, `lib/event-modules.v1.ts:82` (`isEventModuleEntitled`), `HostEventControlCard.tsx:233`; existing Events with reservation already on keep it (server rule); (b) "Biletli" hidden when `paid_ticketing` is off (read via the P9 switch read; if no client read exists, the band's existing "switch off" signal), shown disabled with the Pro hint only when on; (c) `capacityColumnPatch` writes `capacity: null` explicitly when the host clears to "Sınırsız" (bug: field dropped, old value stays); (d) host capacity stepper keeps 1..500 or empty = unlimited for free/reservation events (server CHECK 1..500 stays; > 500 means "Sınırsız" at launch; copy says so).
- **S-PW-R3 Dashboard**: `ModulesPage.tsx:40-43` hides the reservation toggle for non-semi_pro hosts (same rule as Mobile).

## 3. PAYMENTS-ON scope (switch on, after UG + Stripe)
- Mobile "Biletli": **no price input, no capacity stepper**. Selecting it sets `ticketSales`, offers the layout picker (existing), and shows one row "Bilet ürünleri Dashboard'da tanımlanır" with a deep link to `/events/:id/products`. Step 4 summary shows "Biletli · ürünler Dashboard'da" (not `price · capacity`).
- Publish from Mobile with `ticketSales` and no products → the readiness refusal `TICKET_PRODUCTS_REQUIRED` is mapped to its own copy ("Önce Dashboard'da en az bir bilet ürünü ekle") per D-CREATE-1's refusal-reason rule — never the generic strip.
- `invitation_config.participation.price_cents` is removed from the write path (dead field); feed/detail price comes from products (D-FEED-PRICE-3 unchanged).
- Capacity for ticketed Events = sum of active product capacities / area plan; `events.capacity` not written for ticketed Events. The 1..500 CHECK is reviewed then (free Events > 500 with a real number → raise or drop the CHECK; OQ-TC-1).

## 4. Not changed
Server product model, Dashboard products page, area plan editor, `link_event_venue_layout_v1`, order RPCs, P9's `RESERVATION_REQUIRES_SEMI_PRO`.

## 5. Open
- OQ-TC-1: 500 CHECK for free host Events (raise to e.g. 100 000 or drop) — decided in PAYMENTS-ON with real data.
- OQ-TC-2: Mobile product editor (P10) — not before 30 organizers.

PRODUCTION NOT_APPLIED for migrations 121–205.
