# JF027-D-13-MODEL — Owner product model: event detail, modules, walls, feed card (basis for the phase-B Mobile pass D-13 and any D-12-R3)

Packet: JF-CLOSE-027 · Reference file (pending-record rulings) · Date: 2026-10-23
Status: Owner-stated model. Recorded at the S-DE-C rulings session as D-EVENT-DETAIL-1, D-WALL-MODEL-1, D-CITY-WALL-1, D-FEED-CARD-1. The D-13 brief (phase-B Mobile pass) and the D-13 design package derive from this file; reviewers test against it. Where the text says **verify**, decisions already exist in the ledger and the code is to be checked against them, not redesigned.

## 1. Event detail — one flow, host-controlled modules (D-EVENT-DETAIL-1)
1. The Event detail is **one screen flow** for every Event kind. What varies is which **modules** the host has switched on: Biletli (ticket sale), Rezervasyonlu (reservation), Anket (poll), Oylama (photo vote), Fan/içerik bilgileri (event info blocks). Module switches live in Event management (Web Dashboard and Mobile) — they exist today; **verify** they are the single source of truth.
2. The **bottom band** (D-EC) is the only purchase/reservation surface. Ticket-sale module on → band shows the ticket CTA and price; reservation module on → band shows the reservation CTA; both off → band shows the free/join state. **All legacy CTAs** elsewhere on the detail (old buy/reserve buttons, the lower "directions" CTA) are removed.
3. **Directions**: the location row at the top ends with a "Yol tarifi al" action (4 languages); the lower directions CTA is removed.
4. **Cover**: the chosen cover/poster renders large (poster aspect respected, not a narrow strip); crop only to the poster config the host chose at creation (D-DRAFT-COVER-1 fields). Side-by-side capture against the D-EC board is the acceptance evidence.
5. Event info blocks (fan/content fields the host fills) render in the detail in the order the Dashboard defines; empty blocks are not rendered.

## 2. Event wall and sharing (D-WALL-MODEL-1)
1. Photos shared **on the Event detail** (event gallery) do **not** appear on any memory/city wall.
2. Sharing from the Event: the user may attach **relics** from their own collection and share by **QR**; before the share completes an **interstitial confirmation screen** is shown. That interstitial, and the share screens around it, follow the new design language (D-13 design package boards). **Verify** the relic picker and QR share paths still work end to end on device.
3. Who may post on the Event wall is **already ruled** (participation/check-in based restrictions in the ledger). **Verify** the client enforces exactly those rules; a difference is a finding, not a design question.
4. **Oylama (photo vote)**: an in-event interactivity the host starts during the Event once photos exist in the gallery ("event within the event"); the winning photo is published in the host profile's **Öne çıkanlar**. Host-only start/stop; participants vote once; result visible on the detail and on the host profile.
5. Event details live on the **host's profile** (the Event belongs to the host persona); the profile lists past Events with their featured photo.

## 3. City wall (D-CITY-WALL-1)
1. A city wall is a **system Event**: each user may post **once per month** in the city they are in. The wall belongs to the city, not to a host.
2. Today **45 city walls** exist (major cities and countries), created by Ops. The **city poster** (wall cover) is uploaded **only by Ops** — never by users.
3. **First-opener rule**: if a user's city has no wall, the user can **create** it by posting the first photo ("activate with one photo"); later users post under the normal rules. The created wall has the placeholder poster until Ops uploads a city poster. Server side: wall creation RPC guarded by "no wall for this city" + the monthly rule; Ops can rename/merge/disable.
4. **Bug to fix**: the city list shows cities the Owner never added (example: Bursa). Find the source of the list (geocoding fallback, test seed, or a stale table) and make the list = existing walls + the user's current city (with the "create" affordance when no wall exists).
5. Distance/"7,2 km" rows: the city boundary and the user's position mapping are **verified** against the existing city-matching rule; a wall must never show as "nearby" for a city the user is not in.

## 4. Feed event card (D-FEED-CARD-1)
1. Every event-related action on a feed card lives in the card's **"…" menu**: Hatırlatma ekle, Paylaş, Kaydet, Gizle, Etkinliği bildir (report is required for store review, so it stays — in the menu, not on the card face).
2. The card face shows only: cover, title, date/time, place, price/sold-out line, friends-going indicator. Nothing else; minimal and strong.
3. Reminder adds a local notification + server reminder row (existing reminder system — **verify**).

## 5. How this enters the closure
- **D-13 design package** (Owner-side, generated like D-11/D-12): boards for Event detail with modules (ticket on / reservation on / both off), the share interstitial with relics + QR, city wall list/create/first-photo, the feed card with the "…" menu. Issued before the D-13 brief.
- **D-13 brief** (phase-B Mobile pass, after S-DE-D and the build-34 device run): implement §1–§4, re-verify the "verify" rows, plus the device-run-2 findings and OWNER_QUEUE_D12 items the Owner routes to it. Reviewed by an independent review; store build is cut from the accepted D-13 head.
- Any item here that also needs a **server** change (wall creation RPC, city list source, vote result on profile) is listed by the D-13 implementer as OQ for a small Platform packet (P9) rather than done on the client; the client ships with the server contract it has.

PRODUCTION NOT_APPLIED for migrations 121–204.
