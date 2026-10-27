# JF027-D-TICKET-UX-1 — Owner ruling on TICKETING-UX-RESEARCH.md: organizer ticket setup = Luma-simple, plan optional and reversible (PAYMENTS-ON design input; launch unaffected)

Pending-record (RECORDS-2b). Sources: `C:\dev\jf-briefs\TICKETING-UX-RESEARCH.md` (Gemini, secondary; ⚠️ items unverified), `OWNER_WALK_DASHBOARD_1.md` W-03/W-12..16/W-19, `D-TICKET-CREATE-1.md`, `D-ENTITY-1.md`.

## 1. Launch (free only) — nothing new to build
A free Event today = "Serbest giriş": join without products, capacity on the Event (NULL = unlimited). That is already the Luma pattern. S-PW-R3 only **hides** every product/commerce surface while `paid_ticketing` is off (D-DASHBOARD-1 will list them) and makes readiness reach 4/4 without products for free Events.

## 2. PAYMENTS-ON — adopted flow (research §3, adapted)
1. **Default ticket**: when the host turns the **Bilet Satışı** module on, the server creates one product "Giriş" (free, unlimited, on sale now → event start, per-person 1) if the Event has none. Dashboard shows it as a ready card; name pre-filled and editable; only one ticket → guests never see its name (band shows "Katıl"/"Bilet al").
2. **Free/Paid as a mode**, not a number: chip "Ücretsiz" → switch "Ücretsiz / Ücretli"; price field only in Ücretli, entered as `12,50` in **EUR** (platform is German; TRY not offered at launch), never in cents. Currency picker hidden.
3. **More ticket types**: inline row "+ Bilet türü ekle"; required = name only (suggestion chips: Erken kayıt, Öğrenci, Davetli, Gönüllü, Masa); capacity optional (unlimited default); everything else under **Gelişmiş** (sale window, per-person, description, visibility, approval, "Öncekisi bitince açılır").
4. **Venue plan optional, either order, always reversible** (OQ-DW-1): areas = name + capacity (chips: Salon, Bahçe, Balkon, Bar önü, Teras), "Numaralı koltuk" switch per area (rows numbered, not lettered). Linking: one ticket → linked to all areas automatically; several → per-area checkbox question; plan before tickets → offer "Her alan için bir bilet oluştur". Unlinked area = inline warning, never a block. Removing the plan deletes no tickets.
5. **Validation**: block only the impossible (sale end before start, sale end after event end, missing name restored to "Giriş"); everything else is an inline warning (capacity sums, unlinked areas).
6. **Vocabulary** (research §4/§5 glossary adopted as the TR/EN key set): Giriş, Bilet türü, Ücretsiz/Ücretli, Kapasite, Sınırsız, Kişi başı bilet, Satış başlar/biter, Mekân planı, Alan, Serbest giriş, Numaralı koltuk, Davetli listesi, Gelişmiş. Banned in UI: GA, quota, allocation, tier, inventory, SKU, product (user-facing), minor units, A–E section letters, lettered rows by default.
7. **Server impact** (PAYMENTS-ON Platform item, forward-only): `create default product on ticketSales on` RPC/trigger; readiness rule = "ticketSales on ⇒ ≥ 1 active product" (auto-satisfied by 1); area plan save allowed with zero products (client + server gate lifted); per-area link table already exists (`event_ticket_product_areas`).

## 3. Not adopted
Approval gates before tickets (RA/DICE); required category pickers; upfront "seated or not" fork (Eventbrite/Billetto); exposing quotas (Pretix).

## 4. Open
- OQ-TU-1: default per-person limit for free Events — 1 (research) vs 2–4 for cafés; decide with the first 30 organizers (PRICING-1 window).
- OQ-TU-2: "Onay gerekli" (organizer approves each sign-up) — exists server-side? If not, P10.

PRODUCTION NOT_APPLIED for migrations 121–205.
