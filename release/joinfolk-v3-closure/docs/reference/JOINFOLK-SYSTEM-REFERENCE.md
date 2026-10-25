# JOINFOLK SYSTEM REFERENCE — v1.1 (2026-10-25)

The single closed description of JoinFolk V3 as it will ship: for every surface, the **model** (what the product does, by Owner ruling), the **server contract** (what exists at Platform P9 head), the **client state** (what Mobile/Web do today and what D-13 / S-PW-R3 change), and the **scope** (launch / P10 / later). Every later brief, review and acceptance references this file; where it conflicts with an older brief, this file wins; where it conflicts with `D-13-DISPOSITIONS.md` v9, DISPOSITIONS wins and this file is corrected.

Sources: D13-INVENTORY 1–8, D-13-DISPOSITIONS v9 (§1–§19), DESIGN_SPEC_D13 v1.4, D-13-MODEL, OWNER-INTENT-1, DEVICE_RUN_2 results, P9_SERVER_CONTRACTS, JF027-LAUNCH-RESEARCH-1, D-REVENUE-MODEL-1, EVENT-TAXONOMY-RESEARCH. Heads: Platform P9 (`<P9 head>` after P9-ACCEPT; migrations #45–#205), Web `d32e64f7` (S-PW-R3 pending), Mobile `3eccd110` → D-13.

Legend — scope: **L** launch (D-13 / S-PW-R3 / Packet C), **P10** first post-launch product packet, **PL** later; state: ✓ exists · ◐ partial · ✗ missing · ✕ contradicts (fixed by the named packet).

---

## 0. Principles (rulings that cut across surfaces)
- **Two personas, one person.** Personal = the person's own life (friends, groups/share lists, follows). Organizer/host = the business (followers, members, team). Markers of the host never appear on personal surfaces; personal content never appears on host surfaces (D-SOCIAL-MODEL-1, D-PERSONA-LABEL-1).
- **One friendship system**; following is host-only; messaging: friends ↔ friends, host ↔ person, never host ↔ host (`_dm_send_gate_v1`).
- **Server is the authority** for visibility, commerce state, moderation, relics, memberships, checklists. Clients render server state; they never recompute entitlement.
- **One commerce channel**: Stripe Connect Express per organizer, `application_fee` = `platform_fee_bps` (launch 0). Dual commerce (tickets + reservations on one Event) is refused.
- **Forward-only migrations** (#45–#205), production applied once in Packet C; never-applied files may be amended until accepted.
- **Design = boards.** D-0…D-13 packages are the acceptance measure; one token set (`theme/d0`), light + dark, Phosphor line icons, butterfly for Fotoğraflar.
- **Reduce before adding.** Launch commission 0; Pro has no reservations; push carries no avatar; push disabled on staging (cloned tokens).

## 1. Identity, personas, profile
| | |
|---|---|
| Model | Sign-up e-mail+password, birthdate, age ≥ 16 (server trigger, local-date on clients). Minimum profile: avatar, name, @handle, bio, city, contact (phone/e-mail, private). Personal profile visibility: public / friends-only. Own profile and visited profile are **one component** (own / visit-friend / visit-stranger / private). Persona switch lives in the profile ⋯ menu ("Hesap değiştir"); a small indicator only in host mode. |
| Server | `user_profiles` (display_name, username, bio, avatar_url, personal/organizer avatars, profile_visibility, tier), `get_public_identities_v1`, `get_public_identity_surface_v2(user|organizer)`, `set_profile_visibility_v1`, avatars bucket (new path per upload). Deletion: `item10_*` with blocker `AWAITING_HOST_OWNERSHIP_TRANSFER`; anonymous intake `submit_account_deletion_request_v1` (P9, IP-keyed). |
| Client | Mobile: profile-edit on legacy palette ✕ (D-13 26), visited profile forced to host mode for strangers ✕ (D-13), "Kişisel Hesap ▾" under the name ✕ (D-13 → ⋯ menu), avatar staleness ✕ (D-13 avatar component + 60 s cache). Web: `/u/:handle` and `/organizers/:id` share one component ✕ (S-PW-R3 split, D-WEB-PROFILE-1); `/account/delete` ✓. |
| Scope | L: D-13 (1,12,14), S-PW-R3. PL: granular privacy controls (PRIVACY-2). |

## 2. Social graph: friends, groups/share lists, follows, members, team
| | |
|---|---|
| Model | Friends (request/accept/QR; D-12 3–5 single centre). Groups = share lists the person makes; personal Events are shared to groups or chosen friends; the Event **and its memories** are visible to invitees only. Follows: person → host. Members: a host's society roster, time-limited (≤ 4 years), member-only Events. Team: host_members with roles (owner/manager/staff) managed on the Dashboard; Mobile assigns **scanner** at event level only. |
| Server | `friendships`, `friend_requests`; `share_groups`(kind custom/circle/event_audience/system_auto) + `share_group_members` + `event_share_groups`; `can_view_event_for_user_v1`, `_event_caller_in_audience_v1`, `_media_read_access_v2` (invitee + friendship gates); `host_follows`; `host_members` (role, status, starts/expires, capabilities) + `check_member_share_v1`; P9: `member` rows without capabilities, 4-year cap; `event_staff_assignments` (scanner/manager/staff) + `set/remove_event_access_v2`. |
| Client | Friends centre ✓ (D-12). Groups screen ✓ (`groups.tsx`). Members/Team screens built for staff, not for society rosters ◐ (P10 CLUB-1: bulk add, separate table). Mobile staff section offers manager/staff ✕ (D-13 → scanner only + Dashboard link). |
| Scope | L: D-13 (11,12,13). P10: CLUB-1 (roster UI, `host_club_members`), orphan draft-audience cleanup. |

## 3. Events: creation, types, lifecycle, management
| | |
|---|---|
| Model | Create flow D-EC 1–4 (4 steps, cover photo/video optional, draft persists **on device and server**). **One primary type** = group + sub-key (13 groups / 80 keys), `age_policy` (all_ages/16+/18+), `audience_affinity` ≤ 3 (informative labels). Lifecycle: draft → published → live → ended → archived (cancelled/deleted side states); no `ready` status — "Yayına hazır" is computed on the client. Personal drafts readable by invitees (detail/checklist/poll; media closed until publish). Go-live reminder to the creator (T−2h, at start). Manager on a draft = **publish + checklist only** (D-MANAGER-DRAFT-1); publish keeps stored visibility. Capacity: NULL = unlimited (host), personal ≤ 30. Management = compact row per Event + full-page `/event/[id]/manage`. |
| Server | `events` (status + legacy event_state ◐ P10 LIFECYCLE-1), `transition_event_status_v3/v5`, `event_modules` + `set/get/clear_event_modules_v1` (dual-commerce refused), checklists v2/v3 (assignee-only completion; P9: personal self-claim of open items), polls v1, `save_event_definition_v1` (P9-R2: manager refused on drafts), P9: `event_types_v1` lookup + `event_group/age_policy/audience_affinity`, draft invitee read policy, go-live cron (paused until operator step), venue-linked location lock. |
| Client | Build 34: create flow ✓ but DR2-36 defects (time/date pickers, personal sessions, unclear publish refusal, crop UI) ✕; video upload never started ✕ (DR2-39/40); type picker 5 chips ✕; control card duplicates ✕; offline draft lost ✕ (R107-1). All → D-13 (2,9,13,15). Web create: all 8 legacy keys ◐ → S-PW-R3 uses the shared constant. |
| Scope | L: D-13, S-PW-R3, P9. P10: LIFECYCLE-1, Dashboard-ordered info blocks (ORDER-1). |

## 4. Event detail, modules, commerce surfaces
| | |
|---|---|
| Model | Hero-first detail (full-screen video/poster, title marquee, band always visible) → scrolled detail (host, title, type chips, location + "Yol tarifi al", modules as **state cards**, info blocks). **Bottom band is the only commerce surface** (Bilet al / Rezervasyon yap / Serbest giriş + Katıl); modules never render CTAs; reservation form is the band's sheet. Switch `paid_ticketing_enabled` off → no price anywhere, checkout and order creation refused `PAID_TICKETING_OFF`, free products stay purchasable. Sold-out keeps its price with `sold_out=true`. |
| Server | `get_event_share` (P9: + persona + author + organizer_identity), `get_event_public_state_v1` (sale_state, sold_out, price), `_event_feed_price_v1`, `get_event_ticket_products_v1` (P9: purchasable=false when off), `create_commerce_order_v2` (P9-R1/R2: uuid-safe guard incl. area-id baskets, basket normalizer fix), feed readers honour the switch (P8-R1). |
| Client | Detail ignores server `public_cta` ✕, price from product list ✕, deep link opens priced flow when off ✕, wrong copy ✕, "Etkinliğe dön"/"Kapat" land in the purchase stack ✕, seat zoom crash ✕, full-screen spinners ✕, legacy CTAs (module CTA, inline reservation form, lower directions, guest banner, manage CTA) ✕ — all D-13 (4,5). Web public page mirrors 204 ✓; author block needs P9 fields → S-PW-R3. |
| Scope | L: D-13, S-PW-R3. |

## 5. Tickets, purchase, wallet, check-in
| | |
|---|---|
| Model | Products with tiers/sections/seats; one ticket type; purchase → Stripe Checkout → return deep link → "Biletlerin hazır" (poll ≤ 10 s) → wallet with QR; check-in by scanner/manager (`staff_checkin_ticket_v4`), QR locked after check-in. Gifting: today = pending claim transfer (`transfer_gift_ticket_v2`, `claim_ticket_v2`); wallet-to-wallet gifting of an issued ticket = P10 GIFT-1 (then `is_giftable` flag removed). Refunds: organizer-initiated only (`request_order_refund_v1`), fee refunded pro-rata. Per-account limit 6 per product. |
| Server | orders/tickets/claims tables, reconcile + expiry cron every 15 min (204), fee RPC, refund fee rule, Connect webhooks (platform + Connect, dual secret). |
| Client | Purchase flow ✓ on device (DR2 29/30 PASS); defects as §4. Wallet ✓. Scanner ✓ (DR2-35). |
| Scope | L: D-13 (5). P10: GIFT-1, buyer-initiated refund request (REFUND-2), contribution/donation/deposit products (D-REVENUE-MODEL-1). |

## 6. Reservations and venues (semi-pro)
| | |
|---|---|
| Model | Semi-pro hosts own venues; reservations on the venue detail (slots, party size, request/instant) and on venue-linked Events; **the venue address is the Event centre** (locked, P9). **Pro hosts never take reservations** (P9 A3; grandfathered Events counted). Venue detail: gallery, status, hours, offerings, upcoming Events, band "Masa ayırt". |
| Server | venues, venue_reservations, offerings, service_windows, `get_public_venue_surface_v2`, `get_venue_availability_v3`, `create_venue_reservation_v3`, `set_event_linked_venue_v1` (+ P9 lock trigger), entitlement semi_pro only. |
| Client | Venue list rows faded (unencoded URLs) ✕, detail CTA not band family ✕, hours missing ✕ → D-13 (8). Dashboard map pin when linked ✕ → S-PW-R3. |
| Scope | L. P10: deposit/no-show reservations. |

## 7. Memories: photos, event walls, city walls, viewer, relics
| | |
|---|---|
| Model | Event gallery photos (participants/ticket holders/host, 1 photo each) never appear on city walls. City wall = system Event per city: one post per person per month, geo-gated; 45 catalog cities with Ops posters; first-opener creates a wall (P9 atomic RPC); city list = open walls + the user's city. Fotoğraflar tab = **vertical photo feed** (friends' and own photos, likes, comment previews); grids only on profiles and walls; tapping a photo opens the **viewer** (opaque, bounded renditions, overlay comments). Voting = host's `voting` module switch, 10-vote budget, winner frozen on read, shown in host "Öne çıkanlar". Relics: server-awarded (25 rules + city relics), shown on profile shelf and on photos/shares; client registry limited to awardable ones. Media unavailable → explicit frame. |
| Server | `create_event_media_v2` (rules), `get_event_gallery_v3`, `get_standalone_photos_v2`/`get_participant_photos_feed_v3` (friendship-gated), city_catalog/city_walls_v1 + `get_open_city_walls_v1` + `open_city_wall_v1` + P9 `activate_city_wall_v1` + radii fixed, votes v1 + `get_host_public_highlights_v1`, relics tables/triggers, comments v2, storage RLS canonical paths (pre-132 rows unreadable → PC-DATA-2 gate). |
| Client | Viewer freezes/leaks ✕ (P1, D-13 3), comments on old palette ✕, photo feed grid instead of feed ✕, profile strip horizontal ✕, Bursa listed ✕, "4,2 km" in Berlin ✕ (P9 radii), 95 dead relics ✕, wall layers ◐ — D-13 (3,6,7,10). Legacy photos empty on staging = expected (files not cloned). |
| Scope | L: D-13, P9. P10: new relic rules, orphan media GC (STORAGE-GC-1), DATA-MEDIA-1 after PC-DATA-2. |

## 8. Discover and search
| | |
|---|---|
| Model | Row 1: Filtreler · n + Tümü + 13 group chips; row 2: sub-keys of the active group; Filtreler sheet: search-within-list, multi-select types, date, price, distance, age, affinity, live count. City selector. Server-side filtering and keyset search. |
| Server | P9: `get_discover_events_geo_v2` filters (+ wrapper), `search_discover_events_v1` (trgm, keyset, ≤ 30 ms @ 10k). Venues: `get_discoverable_venues_geo_v2`. |
| Client | Client-side filtering over 20 rows ✕, in-memory search ✕, chips from a static list ✕ → D-13 (9). |
| Scope | L. |

## 9. Feed and cards
| Model | Card face: cover (⋯ on cover), title, date · place, price/sold-out or "Serbest giriş", friends-going, host or personal name as a muted line — no follow button on the face, never "Organizatör" fallback. ⋯: Hatırlatma ekle (local reminders), Kaydet (favorite), Paylaş (share interstitial), Gizle, Etkinliği bildir, Kullanıcıyı engelle. Video cards autoplay muted. |
| Server | feed readers v2 (price honours switch), favorites, `submit_report_v1`, blocks. Reminders are **local only** (PL REMINDER-SERVER-1). |
| Client | Follow button on personal Events ✕, missing menu items ✕, stale card prices after switch ✕ → D-13 (11, 4). |
| Scope | L. PL: server reminders. |

## 10. Notifications and messages
| Model | In-app notifications partitioned by persona (`persona_scope`), one bell with count in the Etkinlikler header, list "ne oldu · kim/nerede · nereye gider" with an "ORGANİZATÖR OLARAK" section; push payload masked (no avatar, no UGC) — persona avatar appears in-app only (D-PUSH-PRIVACY-1). Staging: push off; P9 `allowlist` mode for test accounts. Messages: friends direct; host ↔ person; no host ↔ host. |
| Server | `notifications_v1`, `create_notification_v1`, `get_my_notifications_v2`, push-dispatch (+ allowlist), dm tables + `_dm_send_gate_v1`, P9 go-live reminders. |
| Client | D-12 entry + list ✓ (DR2-60/61 PASS). |
| Scope | L. |

## 11. Organizer web (Dashboard) and public web
| Model | Dashboard = full authoring (Events, modules, tickets, products, venues, offerings, reservations, team, payments/Connect onboarding, settings, host transfer status). Public web: `/e/:id` share page (hero, badges, author block, § 312g notice above the CTA), `/organizers/:id` (organizer's web presence), `/u/:handle` (personal page, public Events only, no photos, no host link), legal pages (gated until final), `/account/delete`, venue page. Fonts self-hosted; no third-party scripts (no consent banner). |
| Server | as above; P9 share author/persona/DSA fields; Ops settings read. |
| Client | S-PW-R2 ✓ (legal citations/placeholders, deletion page, Ops fee/switch, one event-type constant). S-PW-R3: profile split, share author block, DSA block, Ops settings read + city wall + allowlist pages, Pro reservation hidden, pin disabled when venue linked, age message, sold-out price keep, contrast batch, deletion page "what is deleted/kept". |
| Scope | L: S-PW-R3 after P9. PL: SUPPORT-EXPORT-1, RETIRE-3 (dead v1 RPCs). |

## 12. Ops
| Model | Ops identities (flag + MFA, S-OPS-2 provisions), 8 h session; console: dashboard, reports/moderation (media, comments, Events), users/accounts (search by name/handle/uuid, suspend/unsuspend with reason, audit), Events (unpublish), audit log (old→new detail), settings (fee bps, paid-ticketing switch, read of current values), transfers (review → approve → execute), city walls (P9), push allow-list (P9), deletion requests (intake). Production never operated from Mobile. |
| Server | 30 `ops_*` RPCs (#45–#205), `ops_required` class, `ops_get_session_authority_v1`. |
| Client | Web Ops pages exist for 22 RPCs; missing surfaces for settings read / city wall / allowlist (S-PW-R3); support export unexposed (PL). |
| Scope | L: S-OPS-2 (accounts, MFA, scopes), S-PW-R3. |

## 13. Payments platform and operations
| Model | Payment environments test/local/live with key-kind lock (`PAYMENT_ENV_MISMATCH`); per-env URLs and webhook secrets; reconcile + expiry cron 15 min; fee bps setting; paid-ticketing switch; Connect Express onboarding; refunds refund the fee; Ops accounts; Packet C runbook (73+ steps, OWNER DECIDES boxes, PC-DATA-2/3 gates, PC-POST-1 24 h check). Staging = Packet C rehearsal (S-DE-D done at 204; S-DE-E brings 205). |
| Scope | L: Packet C ~3–4 Nov; store submission after; POST_LAUNCH list in the ledger. |

## 14. Legal, store, compliance (launch gates outside code)
Impressum § 5 DDG, § 25 TDDDG, placeholders (10) for the lawyer, § 312g notice, processor list, no consent banner, age rating 16+/18+ (verify in ASC), UGC report/block/delete reachable, review account (real, PC-OPS-6), privacy labels / Data safety, Stripe live activation (Einzelunternehmer; USt-IdNr.), Connect platform profile, launch pricing 0 → PRICING-1 at +30 days. STORE-READY sub-packet of S-OPS-2 carries the evidence rows.

## 15. Open product decisions (Owner-pending, with defaults)
| Id | Question | Default |
|---|---|---|
| MULTI-TICKET-1 | more than one ticket per account per Event | no at launch; P10 |
| OQ-P9-R1-3 | 96 trimmed labels | Owner skims at P9-ACCEPT |
| CLUB-1 timing | society roster UI | P10 |
| GIFT-1 timing | wallet gifting | P10 |
| PRICING-1 | fee per product kind | decided at +30 days |
| USER-MODEL-2 | organizer kinds Topluluk / Mekân / Promotor / Hizmet replacing tiers as the user-facing concept; capability lookup; product kinds | **P10 framework** — `D-USER-MODEL-2.md` (P10-a data model, P10-b product kinds, P10-c service kind); launch unchanged |

## 16. Packet map to launch
P9-R2 → review 112 → RECORDS-2 (P9-ACCEPT, D-R107/R109/R110/R111, S-DE-D/C-B rulings, D-13 inputs) → **D-13** → review 113 → S-DE-E (staging 205 + functions) → build 35 + device run 3 → D-13-R1 if needed → S-PW-R3 → review → S-OPS-2 + STORE-READY → Packet C → PC-POST-1 → store submission.
