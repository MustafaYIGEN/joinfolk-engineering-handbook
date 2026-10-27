# JF027-D-DASHBOARD-1 — Owner dispositions on DASHBOARD-INVENTORY-1 (OQ-DI-1..10) and OWNER_WALK_DASHBOARD_1; S-PW-R3 dashboard scope

Pending-record (RECORDS-2b). Sources: `DASHBOARD-INVENTORY-1.md` (sha256 `1b9cd9538129ee103cd5fc990c92628f051f681c304b6309946d464330c25853`), `OWNER_WALK_DASHBOARD_1.md`, D-ENTITY-1, D-TICKET-CREATE-1, D-TICKET-UX-1, D-MARKETING-1.

## A. Answers
| OQ | Disposition |
|---|---|
| DI-1 | Platform adds `get_public_platform_flags_v1() → {paid_ticketing}` (P9-R3 addendum A1, D-SWITCH-READ-1). Dashboard reads it once per session (react-query, 60 s); missing RPC = `false`. No build-time flag. |
| DI-2 | Five tabs: **Genel** (Özet + İçerik + Analitik as sections/links), **Modüller** (rows per module as spec 7l: Galeri · Anket · Kontrol listesi · Katılımcı listesi · Rezervasyon (semi_pro) · Bilet Satışı (only when the flag is on and tier allows) — each row toggles and opens its existing route), **Katılımcılar**, **Ekip** (Personel), **Paylaş** (invites). Routes unchanged. |
| DI-3 | **Web publish removed at launch** (D-CREATE-1: publish in the app). Web keeps draft create/edit; "Yayımla" actions on web become "Uygulamada yayınla" (deep link / copy). Consistent with the create footer. |
| DI-4 | Yes: readiness for an Event without commerce = basicInfo + description (+ checklist when on); the `commerceMode` and `ticketSetup` items exist only when the flag is on and `ticketSales` is on; the header passes the real product count. A free Event reaches "Yayına hazır". |
| DI-5 | Server raise removal (`create_event_area_plan_v1` `TICKET_PRODUCTS_REQUIRED`) → **PAYMENTS-ON** Platform item (with D-TICKET-UX-1 §2.7). No client relaxation now (surface hidden at launch). |
| DI-6 | **P9-R3 addendum A2 (D-HOST-PROFILE-1)**: additive columns `hosts.cover_url text`, `hosts.city text`; RPC `update_host_public_profile_v1(p_host_id, p_display_name, p_bio, p_avatar_url, p_cover_url, p_city)` (owner or Host manager; validation lengths; audit row); contract row; 028E pin; plants (non-owner write caught; legal fields untouched). S-PW-R3 builds the Settings › Organizatör edit form; W1 renders what exists (cover optional). |
| DI-7 | Hide behind the flag: `/host/payments` and `/checkout/return` redirect to `/host` when the flag is false; "Ödemeler" button hidden. Routes stay (PAYMENTS-ON flips them on without code). |
| DI-8 | English accepted for the Ops applications page at launch (operator-only); noted for P10 hygiene. |
| DI-9 | PAYMENTS-ON: new products default **Aktif on** when free; own copy for `PAYMENT_ACCOUNT_NOT_READY`, `EVENT_BUYER_TICKET_LIMIT_REQUIRED`, `INVALID_CATEGORY`, `PRODUCT_SECTION_MAPPING_ORPHANED`; the always-on "Unsaved changes" banner removed. Nothing now. |
| DI-10 | Yes, delete `TicketSetupWorkstation.tsx` in S-PW-R3. |

## B. S-PW-R3 dashboard scope (commit `SPW-DASH`, besides `SPW-MARKETING` and the R109 items)
Cheapest-first, all in: (1) alias the 10 undefined CSS vars onto `--jf-*` (W-18 + dead-var fallbacks); (2) locale copy W-01 "Hesap değiştir", W-11 "Önizle", W-24 "Etkinliği aç", tier words removed on `/workspace` (MI-11); (3) `EventDefinitionPanel` not mounted (W-22); (4) commerce labels keyed, none for mode `none` (W-02); (5) readiness per DI-4 (W-03); (6) reservation toggle semi_pro-only in `ModulesPage` + `event-modules` entitlement (W-10); (7) counters + chips Canlı · Yayında · Taslak · Bitti (W-06); (8) poster placeholder on `--jf-img-*`, ghost terminal buttons, accent-fill on the 21 listed buttons (W-04/W-05, MI-3); (9) module icons → PIcon, Açık/Kapalı, emoji removed from host surfaces (W-09, §7 list); (10) single-level navigation per DI-2 (W-08); (11) flag read + hiding of C-1..C-22 when false (DI-1/DI-7) incl. tabs Biletler/Koltuk düzeni, `ticketSales` card, CTA/chip, Ödemeler; (12) 13-group / 80-key type picker + list filter from `event_types_v1` (W-07/W-20; "Hedef kitle" relabelled as visibility, W-21); (13) web publish removed (DI-3, W-23); (14) Settings › Organizatör edit form on `update_host_public_profile_v1` (DI-6) and W1 reads cover/city; (15) `TicketSetupWorkstation.tsx` deleted; (16) checklist row a11y labels (W-17). **Not in S-PW-R3** (hidden at launch): ProductsPage keying/money input/giftable (W-12..15), plan-before-products (W-19), Ops English page.
Proof additions: flag off ⇒ 0 commerce surfaces rendered on `/host`, `/host/events/:id/*`, `/host/settings` (DOM scan per route); free Event readiness reaches "hazır"; type picker 13/80; profile edit round-trip on staging.

## C. Order (unchanged)
P9-R3 (+A1 flags, +A2 host profile) → review 113 → RECORDS-2b → D-13 → review 114 → STORE-READY → **S-PW-R3** (SPW-MARKETING + SPW-DASH + R109) → review → S-DE-E → build 35 + device run 3 → S-OPS-2 → Packet C.

PRODUCTION NOT_APPLIED for migrations 121–206.
