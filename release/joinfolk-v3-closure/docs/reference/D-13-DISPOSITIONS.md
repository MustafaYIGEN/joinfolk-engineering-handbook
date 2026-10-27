# JF027-D-13-DISPOSITIONS (v12) — Owner dispositions on D13-INVENTORY.md and D13-INVENTORY-2.md; D-13 vs P9 scope split

Packet: JF-CLOSE-027 · Reference file (pending-record) · Date: 2026-10-23
Inputs: `C:\dev\jf-briefs\D-13-MODEL.md`, `C:\dev\jf-briefs\D13-INVENTORY.md`, `C:\dev\jf-briefs\D13-INVENTORY-2.md`, `C:\dev\jf-briefs\D13-INVENTORY-3.md`, `C:\dev\jf-briefs\D13-INVENTORY-5.md`, `C:\dev\jf-briefs\D13-INVENTORY-6.md` (read-only discovery at Mobile `3eccd110`, Web `5914f490`, Platform `163fddd9`). The inventory is a secondary source: every file:line it cites is re-derived by the D-13 implementer before use; a wrong citation is a note, not a finding.

## 1. Scope split
- **D-13 (Mobile, phase B, before the store build)**: everything marked **D-13** below. Client-only, on the server contract that exists at Platform `163fddd9` (+ P8 accept).
- **P9 (Platform, small, before the store build only if the Owner says so — default: POST_LAUNCH)**: marked **P9**.
- **POST_LAUNCH**: marked **PL**.

## 2. Gap table dispositions (C)
| Model | Inventory status | Disposition |
|---|---|---|
| §1.1 modules single source | exists | **Verify only** in D-13 (one row: Dashboard toggle → Mobile detail reflects within one reload, and the reverse). |
| §1.2 bottom band only commerce surface | contradicts | **D-13**: the band is the only entry; `ReservationModule` inline form stays as the sheet the band's `reserve` CTA opens (not rendered inline); inline cancel moves into the same sheet; `VenueBookingRedirectCTA` stays only when the `venue_booking_cta` module is on **and** the band is `none` (no double CTA); guest sign-in banner removed (band's `guest_buy`/`guest_reserve` states cover it); `TicketSalesModule` host "manage" CTA removed from the detail (lives in Control). |
| §1.3 directions | contradicts | **D-13**: lower `EventLocationCard` directions button removed; top row action renamed "Yol tarifi al" (4 languages), D-13 board styling. |
| §1.4 cover | contradicts | **D-13**: `ds.cover` 16:9 → poster aspect from the D-DRAFT-COVER-1 poster config (D-12-R2 `poster_snapshot_*` + cover record); legacy Events without config → **4:5**; `resizeMode` per config; D-EC board side-by-side capture. |
| §1.5 info blocks ordered | contradicts | **D-13**: render `custom_fields` as blocks (not chips) in a **fixed client schema order**; Dashboard-defined ordering → **PL** (ORDER-1: needs an ordering array on the server). |
| §2.1 gallery ≠ wall | exists | verify only. |
| §2.2 relics + QR + interstitial | missing | **D-13**: relic picker (relics exist — MemoryWall 17 relic pill and the user's relic collection; the implementer locates the tables, the inventory did not), QR share (in-app QR of the existing share URL), confirmation interstitial per D-13 board. No server change: the share URL and relics are read with existing contracts. If a relic→share link needs a server row → OQ for P9, ship without it. |
| §2.3 wall posting rules | exists | verify only (one row per rule: host, valid/checked_in ticket, accepted participant; one-photo limit). |
| §2.4 voting | contradicts | **Resolved without server change**: host start/stop = the existing `voting` **module switch** (on during the Event, off to end); the 10-vote budget **stays** (ruled earlier; the model's "vote once" was my wording, withdrawn); lazy winner freeze on read stays. **D-13**: VotingModule copy says "Oylama açık/kapalı" from the module state; result visible on the detail after end. |
| §2.5 past events featured photo | partial | **D-13**: past Event rows on the host profile show the winning photo when `winning_media_id` exists (from `get_host_public_highlights_v1`), else the poster snapshot. |
| §3.1 monthly rule | exists | verify only (cooldown copy shows the remaining days). |
| §3.2 45 walls, Ops poster | exists | verify only. |
| §3.3 first-opener | contradicts | **D-13 (catalog cities)**: two-step on the client — `open_city_wall_v1(p_city_id)` then `create_event_media_v2` for the first photo, in one flow with a single confirmation; the wall shows the placeholder poster. **P9 (non-catalog cities)**: `activate_city_wall_v1` creating the catalog row (inactive poster) + wall + first photo atomically, Ops rename/merge/disable. **Default PL** — see §5. |
| §3.4 Bursa list bug | contradicts | **D-13**: `CityPickerSheet` list = `get_open_city_walls_v1()` + the user's current catalog city (with "ilk fotoğrafı sen at" affordance when it has no wall); `CITY_CATALOG` kept only for geo matching, never rendered as the list. |
| §3.5 nearby | partial | **D-13**: `getNearbyCities` filters by boundary (`d − r ≤ tolerance`); a city the user is not in is never "nearby". |
| §4.1 "…" menu | partial | **D-13**: menu = Hatırlatma ekle, Paylaş, Kaydet, Gizle, Etkinliği bildir, Kullanıcıyı engelle. "Kaydet" = the existing favorite (heart) — same store, no new table. "Hatırlatma ekle" = the existing local reminder store (`lib/reminders.ts`), same record the detail screen writes (no duplicates). |
| §4.2 card face | contradicts | **D-13**: face = cover, title, date/time, place, price/sold-out, friends-going indicator (from the existing friends data; if no contract exists for "friends going" → show nothing, OQ for P9), **host name as a small text line without follow button**; heart + like count + share icons leave the face (they are in the menu). |
| §4.3 reminder server row | contradicts | **PL** (REMINDER-SERVER-1). Launch: local reminders only, as today. |

## 3. Legacy list dispositions (D)
- Remove: lower directions CTA (D-3), inline reservation form rendering (becomes the band's sheet, D-4), venue booking CTA when the band is active (D-5), host manage-tickets CTA on detail (D-6), guest sign-in banner (D-7), creation success BottomSheet + `params.created` handling (D2-1), `create-event.tsx` stub and `_layout` create-route handling if nothing references them (D2-2/3; grep first).
- **Keep** (not in the model, the inventory over-reached): calendar "Takvime ekle" → moves into the detail's top "…" menu, not removed; prev/next navigation pills stay.

## 4. Answers to the inventory's open questions (E)
1. First-opener RPC → §2 row 3.3 (two-step on client for catalog cities; P9 atomic RPC default PL).
2. Reminder server storage → PL REMINDER-SERVER-1.
3. Voting start/stop → module switch; vote budget 10 stays; no RPC.
4. "Kaydet" → existing favorites; no new table.
5. Poster aspect → D-DRAFT-COVER-1 fields (D-12-R2); legacy default 4:5.
6. Relics → exist on the platform (MemoryWall relics); the implementer locates them; relic→share row not required for launch.
7. Bursa → client list source fix; `CITY_CATALOG` only for geo matching.
8. Info block ordering → fixed client order now; server ordering PL ORDER-1.

## 5. Owner choice pending (one)
**P9 before the store build or post-launch?** P9 content: `activate_city_wall_v1` (non-catalog first-opener), optional friends-going feed field, optional relic→share row. Cost ≈ 0.5 unit + review. Owner default recorded here: **post-launch** (the 45 catalog cities cover the launch city; the first-opener works for catalog cities without P9). Say "P9 önce" to override.

## 6. Pending-record rulings
D-D13-SCOPE-1 (this split), D-VOTING-BUDGET-1 (10-vote budget and module-switch lifecycle stand), D-CITY-LIST-1 (§3.4), D-FEED-CARD-1a (face + menu as in §2), D-LEGACY-KEEP-1 (calendar to menu, nav pills stay), D-P9-TIMING-1 (default post-launch).

## 7. Inventory-2 dispositions (venues, event types, Discover search)

### 7.1 Venue (işletme) surfaces
| Item | Disposition |
|---|---|
| Venue list rows faded / photos missing (`VenueListCard.tsx` builds the poster URL without segment encoding; skeleton opacity `1 − i·0.2`; muted tokens) | **D-13 P2**: encode path segments (as the Web does) in **every** Mobile image URL builder (grep all `storage/v1/object/public/` builders, one helper); skeleton opacity only while loading, never on loaded rows; loaded rows at full opacity with the normal list tokens. Row: a venue whose poster path contains a space/Turkish character renders on device. |
| Venue detail bottom CTA uses a generic `ActionButton`, not the band family | **D-13**: `VenueBottomBar` as a **parallel** component sharing the D-EC band skin (states: reserve / request / show booking / sign-in); not a polymorphic refactor of `DetailBottomBar`. |
| Venue detail content | **D-13**: cover gallery, name, status, description, rating, address + "Yol tarifi al", **opening hours** (collapsible weekly table from `service_windows` — if the public read contract does not expose them, read them the way availability does; if impossible → OQ for P9, ship without), upcoming Events of the venue, offerings, slot picker, booking form in the band's sheet. Followers: **not rendered** (no contract; PL VENUE-FOLLOW-1). D-13 design board "VenueDetail". |
| Semi-pro cannot sell tickets (server, web, mobile all block) | verify only. Event of a venue → reservation via redirect to `/venue/[id]` stays. |
| Mobile venue editing disabled (Dashboard-only) | stays (ruled 2026-04-03). |

### 7.2 Event types (D-EVENT-TYPES-1)
- Server stores `events.event_type` as plain text with no enum → **adding keys needs no migration**. The canonical list lives in one shared constant on Web and Mobile (today Web 8 / Mobile create 5 / Discover 9 — three lists; **D-13 + S-PW-R2** unify to one list, Mobile create shows all keys).
- **The Owner supplies the full type list** (genre keys). When the list exceeds ~8, the create step and Discover render a **grouped picker sheet** (groups × keys) instead of a chip row; chips remain for the top keys only. D-13 design board "EventTypePicker".
- **Age / audience dimensions** (18+, students, families, couples, …) do not exist on `events` → **P9**: `events.age_min smallint null`, `events.audience text[] null`, exposed in create (Web + Mobile) and in the discover RPC (`p_audience`, `p_age`). Until P9 lands the client shows nothing for these.

### 7.3 Discover search and filters (D-DISCOVER-SEARCH-1)
- Today: chips filter **client-side** over the 20 rows the geo RPC returns (a selected type can show empty while matches exist beyond the page); search is in-memory substring over loaded rows; no server search RPC.
- **D-13 (launch)**: the search icon opens an **expanded filter page** (type picker, date range, price free/paid, distance, "canlı") over data fetched with a larger page (`p_limit` 100) + client filtering; results list; empty state with "Filtreleri temizle". Honest limit: still client-side; documented in the record.
- **P9**: `search_discover_events_v1(p_q, p_types text[], p_from, p_to, p_price, p_user_lat, p_user_lng, p_radius_m, p_audience, p_age, p_limit, p_cursor)` with keyset cursor, pg_trgm on title/description; `get_discover_events_geo_v2` gains `p_types`. The D-13 filter page is built against the client contract so switching to the RPC is a data-source change only.

### 7.4 Timing choice (replaces §5's single question)
P9 now holds: `activate_city_wall_v1`, age/audience columns, discover `p_types`, search RPC (≈ 1 unit + review). Two options:
- **A — launch 30–31 Oct**: D-13 ships with client-side filtering and the expanded filter page; P9 right after launch (first post-launch packet).
- **B — P9 before the store build**: launch slips ~3–4 days.
Owner default recorded: **A**. Say "B" to override.

## 8. UI defects reported by the Owner (phase-B rows, D-13 fixes)
1. **Profile photos**: the new design made the photo list a horizontal swipe where it used to be a vertical list/grid → **D-13**: profile Fotoğraflar tab = vertical grid (D-13 board), horizontal strips only where the board says so.
2. **MemoryWall photo viewer**: opening a photo from the grid leaves residual UI rendered above and below the viewer and **locks the app** → **P1-class bug**, phase-B device row; D-13 fix: a single full-screen viewer (gesture close, no leftover layers), tested on device for open/close ×10 without freeze.
3. **Comment-on-photo surface** (tap under a photo): the Owner's description was cut off ("… ve") — **Owner to complete** the sentence; placeholder row in the phase-B list.

## 9. Pending-record rulings (added in v2)
D-VENUE-DETAIL-1 (§7.1), D-EVENT-TYPES-1 (§7.2), D-DISCOVER-SEARCH-1 (§7.3), D-P9-TIMING-1 updated (A/B), D-IMAGE-URL-1 (all Mobile storage URLs built through one encoding helper), D-VIEWER-1 (§8.2).

## 10. Inventory-3 dispositions (viewer freeze, legacy photos, comments, photo feed)

### 10.1 Viewer freeze (S1) — D-VIEWER-1, D-13 P1-class
All three grids use one `UnifiedViewer` mounted as an absolute overlay in the root layout (not a Modal, not a route); the screen underneath stays mounted. Fixes, all client:
1. The pull-to-dismiss Pan gesture must not wrap the core `FlatList`: attach it to the image layer with `simultaneousWithExternalGesture` on the list's native gesture (or use RNGH's `FlatList`); `onScrollToIndexFailed` handled.
2. Backdrop opaque from the first frame (`backdropOpacity` starts at 1 for the open state; animate only the image), top/bottom bars opaque enough that nothing underneath shows; while the viewer is visible the underlay gets `pointerEvents="none"` and the tab bar is hidden — no touch may reach the screen below.
3. Images decoded at bounded size: the viewer requests a transformed/resized rendition (Supabase image transform `width=` ≤ 2048 or expo-image `source` with `width/height`), never the 12–48 MP original; thumbnails in grids ≤ 512.
4. Acceptance rows on device: open/close ×10 from each of the three grids, swipe between 20 items, rotate, background/foreground — no freeze, no stray touch below; capture of the first frame shows no underlay.

### 10.2 Legacy photos not rendering (S2) — two different things
- **On staging/TestFlight**: the rows are pseudonymized production rows whose **files were never copied** to the staging bucket (declared in code); signing returns "Object not found" and the client shows an infinite skeleton. This is **not a production defect**. S-DE-C phase-B device run judges photos only on media uploaded through the app on staging; legacy rows are expected empty there (row note, not a FAIL).
- **Client fix (D-13)**: a signing failure or load error renders an explicit "Fotoğraf kullanılamıyor" frame (icon + muted tile), never an endless shimmer; shimmer only while a request is in flight (timeout 8 s).
- **Production data question (PC-DATA-2, Packet C runbook gate)**: migration 132 never rewrote pre-132 non-canonical `storage_path` values; such rows are unreadable under the canonical RLS/constraint. Add to the Packet C runbook a read-only count on production **before** apply: `event_media` rows whose `storage_path` does not match the canonical regex, grouped by shape, and the count of those whose object exists in `storage.objects`. OWNER DECIDES HERE box: (a) leave (rows stay hidden), (b) one-time Ops rewrite script for shapes that map 1:1 to an existing object (post-launch packet DATA-MEDIA-1), (c) soft-delete. No rewrite inside the migration train (D-REPIN-1 untouched).

### 10.3 Photo comments and photo feed (S3) — D-13 design pass
- `PhotoCommentsSheet`: hard-coded dark palette, legacy `ui/AvatarCircle`, native `<Modal>` inside the overlay viewer → rebuilt on `theme/d0` tokens and the D-12 avatar; rendered as an animated overlay sheet (no native Modal stacked on the viewer). D-13 board "PhotoComments".
- `PhotosFeedScreen`: residual hex colours → tokens; `PhotoFeedCard` (old design, still used by `ProfileContentStream`) → replaced by the D-12 `PhotoCell`/card family or retired if `ProfileContentStream` moves to the grid (implementer decides, records which). Access by friendship stays server-side (verified: `get_standalone_photos_v2`, `_media_read_access_v2`).

### 10.4 Answers to inventory-3 open questions
1–3 → §10.1. 4 → §10.2 client fix. 5 → no mirroring of production files to staging; placeholder state + app-uploaded fixtures. 6–7 → §10.3 (tokens + overlay sheet). 8 → implementer's choice, recorded.

## 11. Pending-record rulings (added in v3)
D-VIEWER-1 (§10.1), D-MEDIA-UNAVAILABLE-1 (explicit unavailable frame; staging legacy rows are notes), PC-DATA-2 (production non-canonical media count gate), D-PHOTO-SURFACES-1 (§10.3).

## 12. Inventory-5 dispositions (avatars, persona labelling, host transfer)

### 12.1 Avatars — D-AVATAR-1 (D-13)
Uploads already write a new timestamped path per upload; staleness comes from (a) raw URLs without a version on almost every surface, (b) a 5-minute in-memory identity cache on other devices, (c) legacy static-path profiles.
1. One avatar component (the D-12 identity avatar) used everywhere `AvatarCircle` is used today; it appends `?v=<updated_at epoch>` itself (`buildAvatarUri` moves inside it), so no screen builds avatar URLs by hand. Grep: 0 raw avatar `uri` outside the component.
2. Identity cache TTL 5 min → **60 s**, and the cache entry is refreshed whenever a profile screen opens or a push about that user arrives. Own-device invalidation stays.
3. Comment RPCs read `user_profiles.avatar_url`; the personal upload already writes both `personal_avatar_url` and `avatar_url`, so this is consistent today — **no server change**; P9 may add `COALESCE(personal_avatar_url, avatar_url)` as hygiene (note).
4. Row: upload a new avatar on device A → within 60 s device B shows it on feed card, comments, participants, friends, chat, visited profile (6 captures).

### 12.2 Persona labelling — D-PERSONA-LABEL-1 (D-13)
The personal persona carries no organizer/business marker anywhere; markers belong to host-persona surfaces only. Gates on `event.created_under_persona === 'host'` (or `owning_host_id IS NOT NULL`), never on the user's tier.
| Leak (inventory) | Disposition |
|---|---|
| G4 visited profile forces **host mode** for non-friends of a host-tier user | Fix: a visited profile opens the **personal** profile, subject to the personal visibility setting (public → full personal; friends-only → limited personal view with the friend CTA); never a host override, no host link on it. Host profiles are reached only from host surfaces (event cards under host persona, Takip listesi, search "organizatör" context) with `routingMode: 'host'`. |
| G5 own profile "Kişisel Hesap ▾" switcher under the name | The switch stays (own screen, needed) but leaves the identity header: it moves into the profile's top-right menu as "Hesap değiştir"; no tier/persona label under the name in personal mode. Host mode keeps its own header. |
| G6 Discover feed card "Takip Et" on personal events | `followState` undefined unless the event is under host persona. |
| Feed author fallback "Organizatör" | Fallback = username, never "Organizatör". |
| G7 "Organizatör" badge on comments of a personal event's creator | Badge only when the event is host-persona; on personal events the creator row shows "Ev sahibi"? **No** — no badge at all. |
| G8 roster "Organizatör" badge on personal event creator | Same gate: no badge on personal events. |
Friends list, friends search and following search are already persona-partitioned (verify only).

### 12.3 Host transfer — verify only + two notes
The transfer exists end to end (request → Ops review → recipient accept → Ops execute; `hosts.owner_user_id` moves; events, venues, followers, team, ratings stay with the host; personal identities untouched). D-13: the two Mobile screens (`HostTransferScreen`, `TransferAcceptScreen`) get the D-13 token pass and one device row each (request + revoke; accept via deep link against staging). Notes: **TRANSFER-STRIPE-1** (POST_LAUNCH + runbook §Ops): Stripe Connect is deliberately not transferred — the recipient re-onboards Connect before any paid event pays out; Ops checklist line in PACKET_C_RUNBOOK Ops section. **Account deletion blocked by host ownership → redirects to transfer**: STORE-READY row (Apple reviewers test deletion; the blocked path must explain itself in copy).

## 13. Pending-record rulings (added in v4)
D-AVATAR-1 (§12.1), D-PERSONA-LABEL-1 (§12.2), TRANSFER-STRIPE-1 note, STORE-READY row 10 (deletion blocked by host ownership copy).

## 14. Closing the D-13 scope
With inventories 1, 2, 3 and 5 disposed, the only input still open is the **event type taxonomy** (Gemini research task 4 → Owner approval of the list). D-13-MODEL v2, the D-13 design package and the D-13 brief are produced from this file (v10) plus that list. No further discovery tasks are needed before D-13.

## 15. Web public profiles and the event share page (inventory 6) — D-WEB-PROFILE-1

Facts: `web/` renders two public profiles with **one** component (`OrganizerPage`): `/organizers/:id` (host, via `get_public_identity_surface_v2(…,'organizer')`) and `/u/:handle` (personal, `'user'`). `dashboard/` redirects both to `web/`. The event share page `/e/:id` gets **no author and no persona** from `get_event_share`; the DSA block can never render; the header carries the marketing link "Organizatörler için" on every share page. Mobile share links are identical for personal and host Events.

Rulings:
1. **Host public page `/organizers/:id`** = the organizer's web presence (what the Owner calls the "web-site-like representation"): cover (host cover/poster, large), name, bio, venues, upcoming Events (cards → `/e/:id`), past Events with their featured photo, "Takip et" → app deep link, DSA identity block (when P9 adds the fields), legal footer. Its own component.
2. **Personal public page `/u/:handle`** = the person's web representation, an extension of the Mobile personal profile: avatar, name, @handle, bio, **public** personal Events only; no photos (friend-gated content never on the public web); "Uygulamada aç / Arkadaş ekle" deep links; **no organizer marker and no link to a host**, even when the person owns one (D-PERSONA-LABEL-1). Its own component. (Owner may override: if the personal page should point to the person's host page, say so — default is no link.)
3. **Event share page `/e/:id`**: an author block — host persona → organizer name + avatar → `/organizers/:id`; personal persona → creator's personal name → `/u/:handle` (only if the creator's personal profile is public; else name without link). Requires **P9**: `get_event_share` returns `created_under_persona` and an `author {kind, id|handle, display_name, avatar_url}` object, plus the DSA fields for hosts. The header's "Organizatörler için" marketing link stays (site navigation, not an author label).
4. **Links back**: Dashboard `/host/settings` shows "Herkese açık sayfanı gör" (→ `/organizers/:id`, new tab, as before); `/settings/profile` shows the same for `/u/:handle`. Mobile profile menus get the same two links (D-13, "…" menu) — copy link / open.
5. **Design**: two web boards in the D-13 design package (OrganizerPublic, PersonalPublic) + the share page author block; implemented in **S-PW-R3** after P9 (small: split the component, bind the author block, two links).
6. **Store/legal note**: the public personal page is reachable without login → the privacy draft names it ("herkese açık profil") and the visibility setting controls it (private → page shows "Bu profil gizli" only).

Pending-record: D-WEB-PROFILE-1 (1–6); P9 scope += share author/persona fields (3).

## 16. Event type taxonomy — D-EVENT-TYPES-2 (from `C:\dev\jf-briefs\EVENT-TAXONOMY-RESEARCH.md`, Owner-approved list pending the Owner's "onay")

1. **Two-level taxonomy**: **13 groups** — the research's 12 (`nightlife_party`, `live_music`, `performing_arts`, `visual_arts_culture`, `food_drink`, `social_community`, `sports_fitness`, `outdoor_adventure`, `workshops_learning`, `wellness_mindfulness`, `markets_popups`, `causes_activism`) **+ `family_kids`** (Owner addition: ticketed events are not only nightlife; parents take children) with sub-keys `kids_workshop` (Çocuk atölyesi), `kids_theater_show` (Çocuk tiyatrosu & gösteri), `family_festival` (Aile festivali), `kids_sports_play` (Çocuk sporu & oyun), `parent_meetup` (Ebeveyn buluşması), `family_other` (Diğer aile) — labels en/de/es by the implementer from the same constant; each group with the research's sub-keys (5–7, incl. one `<group>_other`); **78 keys total, v1 frozen** — implementers never add or rename keys; the list lives in one shared constant (Web `SPWR2-EVENT-TYPES` module, copied verbatim to Mobile) with `group`, `key`, labels tr/en/de/es.
2. **Labels**: the research's labels are trimmed at implementation to ≤ 24 characters per language, no slashes, one concept per label (e.g. "Meyhane & Fasıl", "Akustik & Folk"); the key ids stay exactly as in the research.
3. **Storage (P9)**: `events.event_group text` + `events.event_type text` (sub-key); CHECK against the frozen list via a lookup table `event_types_v1(group, key, sort)`; migration maps the legacy 8 keys deterministically (research §4 table: party→club_night, social→meet_new_people, sport→team_sports, culture→art_exhibition, food→brunch_dinner_social, outdoor→hiking_trekking, workshop→crafts_diy_pottery, other→community_other) and backfills `event_group`. No reverse-compat rollup (all clients ship together). Discover RPC gains `p_groups text[]` / `p_types text[]`.
4. **Audience dimension (P9)**: `events.age_policy text` single-select `all_ages | 16_plus | 18_plus` (21_plus dropped — no DE/TR use); `events.audience_affinity text[]` max 3 from `students, families, couples, women_only, lgbtq_friendly, expats_diaspora, beginners_welcome, sober_friendly, accessible_wheelchair`. Shown as **informative labels set by the organizer**; door admission is the organizer's responsibility (organizer terms clause; lawyer question **L-AFFINITY-1**: wording for `women_only`/FLINTA* under § 20 AGG and TR TİHEK practice). Discover filters by `age_policy` and affinity.
5. **UI (D-13 boards)**: creation = 2-step sheet (12-group grid with icons → the group's sub-keys, first selected by default; 2 taps); Discover = tier 1 group chips + tier 2 sub-chip ribbon when a group is active + "Filtreler (n)" sheet (search-within-list, multi-select across groups, age radio, affinity chips, sticky "n etkinlik göster"). Personal-persona create uses the same picker.
6. **Until P9 lands** the client ships the picker against the current scalar `event_type` by writing the sub-key only (group derived client-side from the constant); the server accepts any text today, so nothing breaks; P9 adds the group column and backfills from the constant.

Pending-record: D-EVENT-TYPES-2 (1–6, 13 groups / 78 keys); P9 scope += §16.3–16.4; lawyer list += L-AFFINITY-1.

## 17. Design package D-13 (v1.1) and Owner answers of 2026-10-24
- Package `jf027-d13-design-v1_1-20261024.zip` → `C:\dev\joinfolk-audits\design\jf027-d13-20261024\` (hashes in the chat record / D-13 brief). Boards 1–22 mobile, W1–W3 web; spec `DESIGN_SPEC_D13.md` v1.1.
- **D-PHOTO-FEED-1**: the Fotoğraflar tab is a **vertical photo feed** (photo · author · likers · 1–2 comment previews), not a grid; grids only on profiles and walls; vertical scroll everywhere, no horizontal photo strips.
- **D-TAB-ICONS-1**: Fotoğraflar tab icon = the Owner's butterfly mark (restored); Keşfet icon = lens-plus; others unchanged.
- Friends centre unchanged (D-12 3–5 single centre).

## 18. Inventory-7 dispositions — Düzenlediklerim / event management (D-EVENT-MANAGE-1)
1. **CompactEventRow** replaces the three inline control cards; **`/event/[id]/manage`** is the full-page management screen (spec §7l, boards 23–25). Draft rows open the edit flow.
2. **Three counts** per row: host ticket Verilen · Giriş · Bekleyen; host reservation Rezervasyon · Geldi · Bekleyen; personal Geliyor · Davetli · Görevler n/m.
3. **One row per module**: toggle + editor behind the row; the duplicate link rows (Anket, Kontrol listesi) and the duplicate commerce rows (Bilet Satışı Yönet / Rezervasyon Yönet vs switches) are removed.
4. **Staff on Mobile = scanner only** (D-SOCIAL-MODEL-1 minimum); manager/staff via Dashboard link; semi-pro: no staff section. Copy: a checklist task grants no access.
5. **Personal checklist**: participants may self-claim open tasks → **P9**: `claim_checklist_item_v3` allows a participant claim when the Event is personal-persona (host Events unchanged: assignment only; assignee-only completion stays).
6. Commerce section when both off: "Serbest giriş" + enable links per entitlement; dual commerce stays refused.
7. Poll in the card and on the detail are the same object (verified) — the management row edits it; the detail module shows it.
Pending-record: D-EVENT-MANAGE-1 (1–7); P9 scope += personal self-claim.

## 19. Inventory-8 dispositions (intent vs code, ten surfaces) — D-INTENT-1
Rulings on OQ-D13-01..12 of `D13-INVENTORY-8.md`; scope: **P9 addendum** (server, small, now), **D-13** (client), **S-PW-R3** (web), **P10** (first post-launch product packet), **PL** (later).
| OQ | Ruling | Scope |
|---|---|---|
| 01 relics 120 vs 25 | Client shows only relics the server can award (25) + the city relics; the 95 un-awardable definitions are removed from the client registry; new award rules later. | D-13 (purge) · P10 (new rules) |
| 02 draft visible to invitees | **Yes for personal-persona Events**: invitees in the draft's audience may read the draft (detail, checklist, poll) — `_event_caller_in_audience_v1` allows `draft` when the Event is personal and the caller is in `event_share_groups`; media stays closed until publish. Host drafts: team only (unchanged). | P9 addendum A1 |
| 03 `ready` state | No new status. "Yayına hazır" = client-computed (checklist complete + required fields) shown as a badge on the draft row/manage screen; the creator still publishes. | D-13 |
| 04 society members vs staff | Launch keeps `host_members` with `role='member'` rows (no capabilities) as the roster; **4-year cap** enforced on `expires_at` for `member` rows; bulk add (CSV/e-mail list) and a separate `host_club_members` table → P10 (CLUB-1). | P9 addendum A2 (cap) · P10 |
| 05 wallet gifting | Launch keeps the existing path (buy → pending claim → gift/transfer). Wallet-to-wallet gifting of an issued ticket (`gift_ticket_from_wallet_v1`, reassigns the ticket with an audit row, blocked after check-in) → P10 (GIFT-1). Mobile wording in D-13: "Hediye et" on the claim, not on an issued ticket. | P10 |
| 06 `is_giftable` flag | Keep for launch (Dashboard); removed with GIFT-1. | P10 |
| 07 Pro reservations | **Removed from Pro**: server entitlement `reservation` only for `semi_pro`; dual-commerce lock stays; existing Pro Events with reservation on keep working (grandfathered, counted in the record). Mobile/Web toggles hidden for Pro. | P9 addendum A3 · D-13 · S-PW-R3 |
| 08 venue address = Event centre | **Locked**: `set_event_linked_venue_v1` copies venue lat/lng/address into the Event and later edits of location are refused while linked (`EVENT_LOCATION_LOCKED_TO_VENUE`); Dashboard/Mobile map pin disabled when a venue is linked. | P9 addendum A4 · S-PW-R3 · D-13 |
| 09 go-live reminder | Schedule it: `pg_cron` job (every 15 min) over `list_planning_reminder_candidates_v1` → in-app notification + push "Etkinliğin bugün — canlıya al" to the creator (host persona for host Events) at T−2h and at start if not live. | P9 addendum A5 |
| 10 push avatar | **No** — lock-screen privacy masking stays; the persona avatar appears in the in-app notification row (exists). Push shows only the persona label ("JoinFolk · Plak Evi"). Recorded as D-PUSH-PRIVACY-1. | ruled |
| 11 contact details → profile edit | Yes: profile edit becomes the single minimum-profile screen (name, @handle, avatar, bio, city, phone/contact, birthdate read-only) on `theme/d0`; Settings keeps privacy, notifications, addresses, blocked users, account. New board **26 ProfileEdit** in design package v1.4. | D-13 |
| 12 Ops surfaces | Web Ops gets: settings read (OpsSettingsPage shows current values), city wall ops page (list/rename/merge/disable/poster upload), push allow-list page; support export RPCs stay unexposed (PL SUPPORT-EXPORT-1). Dead v1 RPCs (approve/reject transfer v1, lookup v1) → RETIRE-3 (PL). | S-PW-R3 · PL |
Also: `events.status` vs `events.event_state` dual columns → P10 (LIFECYCLE-1, single source); web `ProfileCompletePage` dual upsert → S-PW-R3 hygiene; orphan draft audiences cleanup → P10.

### P9 addendum text (paste into the running P9 session; if its work phase is closed, these become P9-R1)
A1 draft invitee read for personal Events (OQ-02) · A2 `member` role rows + 4-year cap (OQ-04) · A3 reservation entitlement semi_pro only, grandfather counted (OQ-07) · A4 venue-linked location lock (OQ-08) · A5 go-live reminder cron + notification (OQ-09). Rows, plants and 028E pins for each; contract table updated.

## 20. Inventory-9 dispositions (create flow + cover/video pipeline) — D-CREATE-1
| OQ | Ruling | Scope |
|---|---|---|
| C01 sessions for personal | Sessions rendered only for `persona === "host"`; personal drafts never create sessions. | D-13 |
| C02 date/time pickers | `DateRow` presents the native picker in the standard bottom sheet (the sign-up pattern), full width, with a confirm action; value shown as `HH:mm` / `d MMM yyyy` via the app's own formatter (no `toLocale*` on Hermes). Session editor: each session row opens the same sheet (start, optional end/title); remove allowed for unsaved and saved-but-unpublished sessions. | D-13 |
| C03 video transport | Replace `fetch`+`FormData` with `FileSystem.uploadAsync` (multipart, `file://` only; `ph://` assets copied to cache first), progress callback, timeout, retry ×2; the direct-upload URL's expiry honoured. | D-13 |
| C04 re-hydrated video draft | Reopening a draft keeps the video state: `coverMedia.kind="video"` with `poster_video_path`/asset status from the server; local URI absent → "Video hazırlanıyor / yüklenmedi" strip with a re-pick action; never silently downgraded to an image cover. | D-13 |
| C05 abandoned "processing" | **Server**: cron `event_video_abandon_sweep_15m`: assets `upload_pending` older than 2 h → `failed`; `events.poster_video_status` → `failed` (card badge "Video oynatılamadı", host can re-pick); Edge `create_upload` refuses a new upload while one is `upload_pending` < 2 h for the same Event unless `replace=true`. | **P9-R2 addendum A1** (else P9-R3) |
| C06 Pro reservation in create | "Rezervasyonlu" radio hidden for Pro (semi_pro only); server entitlement already refuses (P9 A3). | D-13 |
| C07 publish refusal detail | Step 4 strip shows the classified server reason (map: INVITE_LIMIT_EXCEEDED, CHECKLIST_NOT_READY, group-ownership, TICKET_PRODUCTS_REQUIRED, EXACT_SEAT_*, ILLEGAL_DUAL_COMMERCE_MODE, EVENT_DELETED, PAID_TICKETING_OFF) with a "Düzenle" link to the step that owns it; generic text only for unknown codes. The DR2-36e case (list + friends): the client builds `p_group_ids` from owned groups only and the audience group it created — fix the ownership mismatch. | D-13 |
| C08 local draft store | One key per draft `jf.draft.v1:<draftId|new>` written on every field change (debounced 500 ms) with the model + cover URIs + focal; restored on open; cleared on publish/trash; synced on the next online save. | D-13 (R107-1) |
Also: publish never proceeds without the chosen video — `coverPlan` evaluates the **server** video state, not the local `coverMedia.kind`; a failed upload blocks publish with "Video yüklenemedi" + re-pick (Root Cause 4 closed). Crop: aspect from the poster config (4:5 default) with a lighter base scale and a visible "kaydırarak ayarla" hint; landscape sources may be used as 4:5 with a blurred fill **only if** the host chooses "Doldur" (no silent letterbox). Two save buttons → one: header "Kaydet" stays on step 4 only as "Taslak olarak kaydet"; elsewhere auto-save (strip states).
Pending-record: D-CREATE-1 (C01–C08 + the three rules); P9 += video abandon sweep.

PRODUCTION NOT_APPLIED for migrations 121–204.

## §21 — Entry: splash and login (D-ENTRY-1, pending-record · Owner 2026-10-25)
Owner intent: the old build's splash (butterfly with a short wing-flap) stays; the loading bar under it is removed. Mobile has no login screen in the D-13 language yet.
1. **Splash**: butterfly mark + wing-flap only, on the background token; **no progress bar, no spinner, no text**. If the session check takes longer, the mark keeps animating. Nothing is added to the splash.
2. **Login**: auth is **e-mail + password** (STORE_READY_CHECKLIST, 2026-10-25; the OTP wording in LAUNCH-RESEARCH-1 was wrong). Rebuilt on D-13 tokens — brand mark, e-mail + password inputs, one primary button, forgot-password link (existing flow), legal line (Gizlilik / Kullanım / Impressum) linking the legal screens; error state inline (no alert). Sheet/picker pattern as D-CREATE-1. Copy Turkish; existing English strings get Turkish copies, no new wording.
3. **Flow**: unchanged — splash → session check → login or home; persona choice after login as today. No auth logic change, no Sign in with Apple here (STORE-READY decides from the checklist's SIWA row).
4. **Web** (for the record, already ruled, not D-13): marketing page → one central login → personal persona by default → Pro accounts reach the dashboard; the business "web-page-like" profile is the public organizer page (D-WEB-PROFILE-1). Status checked in S-PW-R3.
D-13 commit `D13-ENTRY`; device rows in run 3: cold start shows no bar; login renders on tokens; wrong-password error inline. No design board (text spec is sufficient; the login is one screen on existing tokens).

## §22 — Ticketing in Mobile create (D-TICKET-CREATE-1, pending-record · Owner 2026-10-25)
See `D-TICKET-CREATE-1.md`. Launch (D-13): reservation only for semi_pro (three client spots), Biletli hidden while the switch is off, capacity null written explicitly. PAYMENTS-ON: Biletli = products in Dashboard, no price/capacity inputs, `TICKET_PRODUCTS_REQUIRED` mapped to its own copy, `price_cents` write removed.
