# JF027-D-STORE-READY-2 — Owner dispositions on STORE_READY_CHECKLIST.md (OQ-SRP-1..17) and routing of its 137 rows

Pending-record (RECORDS-2b). Source: `C:\dev\jf-briefs\STORE_READY_CHECKLIST.md` sha256 `ba0f2ca5755dc18878e17d832a6f1bc5dd694600e277be636227b4286c2a87b5` (2026-10-25). Supersedes the OTP assumption in `JF027-LAUNCH-RESEARCH-1.md` and the brief `STORE-READY-PREP.md` (auth is e-mail + password).

## A. Answers
| OQ | Disposition |
|---|---|
| SRP-1 | Confirmed: repos are the worktrees under `C:\dev\joinfolk-worktrees\` (`spw-web`, `d12-mobile`, `p9-platform`). All later briefs name these paths. |
| SRP-2 | Confirmed. D-REVIEW-ACCOUNT-1 as written in A-27: dedicated pre-verified production user created in PC-OPS-6, ≥ 16, owns a host persona with one published Event; password only in ASC/Play "sign-in information"; no bypass. Same text for Play App access (G-27). |
| SRP-3 | **One mailbox: `support@join-folk.com`** is the published contact, deletion-request inbox and review contact. `destek@join-folk.com` stays as an alias delivering to the same inbox. Web (imprint, AccountDeleteRedirect, accountDeletion.ts) switches to `support@` in S-PW-R3; Mobile unchanged. |
| SRP-4 | **16+.** Alcohol/nightlife references are "infrequent/mild"; 18+ is not chosen. If ASC's scheme cannot express 16+, take the next tier above 13+ that it offers and record the choice. |
| SRP-5 | **`supportsTablet: false` for v1.0** (iPhone-only; no iPad screenshots, no iPad review). STORE-READY sets it. Tablet support is POST_LAUNCH `TABLET-1`. |
| SRP-6 | **No pre-post filter at launch.** Report + local hide + Ops moderation (24 h) + the terms clause "no tolerance for objectionable content or abusive users" (A-23, lawyer adds). Keyword filter is POST_LAUNCH `UGC-FILTER-1`. Review notes state the moderation path. |
| SRP-7 | **Add comment reporting before submission.** Platform: `content_reports_v1.target_kind` gains `comment` (+ the Ops list/get/transition already generic) — **P9-R3 item 8** (205 amended in place, fails-before = `comment` kind refused). Mobile: ⋯ on a comment row in `MemoryCommentsSheet` / `PhotoCommentsSheet` → existing report sheet with kind `comment` — **D-13 commit `D13-PHOTOS`/`D13-EVENT-DETAIL`** (one device row). |
| SRP-8 | **Links, single source.** Mobile's `privacy.tsx` / `terms.tsx` are replaced by entries that open the Web legal pages (`/privacy`, `/terms`, `/imprint`, `/organizer-terms`) in the in-app browser (`expo-web-browser`), language from the app locale; Settings gains "Yasal" with the four links (L-17/L-18); sign-up consent links point to the same pages. Rendering markdown in-app is not done. STORE-READY. |
| SRP-9 | **Block** `READ_MEDIA_IMAGES`, `READ_MEDIA_VIDEO`, `READ_MEDIA_AUDIO`, `READ_EXTERNAL_STORAGE`, `WRITE_EXTERNAL_STORAGE` via `android.blockedPermissions`; the system picker and `READ_MEDIA_VISUAL_USER_SELECTED` + save path are verified on build 35 (device run 3 rows: pick photo, pick video, save photo). No Play declaration. |
| SRP-10 | **Yes.** `microphonePermission: false` on expo-camera / expo-image-picker / expo-av plugin config; `RECORD_AUDIO`, `MODIFY_AUDIO_SETTINGS` blocked; reminders string removed (`expo-calendar` `remindersPermission: false` or equivalent). Scan sound must still play (device row). |
| SRP-11 | Owner checks the Supabase Auth SMTP setting (dashboard, no secrets printed) and reports the provider name only; lawyer adds **Resend** and **Expo Updates** (and the Auth SMTP provider if not Supabase) to the processor list in all 4 languages. |
| SRP-12 | **Submission gate, split**: Dashboard fill UI (`update_host_profile_v1`: legal name, address, e-mail, phone, mandatory before the first paid Event is published — refusal code `ORGANIZER_IDENTITY_REQUIRED` already in P9? if not, Dashboard-side gate only) → **S-PW-R3**; Mobile display = one "Organizatör" row on event detail and in the band sheet before purchase (`organizer_identity` from `get_event_share` / event read) → **D-13** (`D13-EVENT-DETAIL`, text only, no board). Web display exists (E-06). Store trader declaration → Owner (S-17). |
| SRP-13 | **Review with paid ticketing ON** (case a) if Stripe live activation is complete at build 35; otherwise OFF (case b) and ON after approval via the switch. Both review-notes variants are prepared in S-OPS-2; the Data safety purchase answer is "collected" in both. |
| SRP-14 | **Yes, itemised deleted/kept list** on the deletion page (R109-6, already S-PW-R3). Privacy policy carries the same list (lawyer). |
| SRP-15 | Location string names all three uses; 4 languages via `locales`; **owner = STORE-READY** (app.json/plugin strings), not D-13. Same for camera, photos, save, calendar. |
| SRP-16 | **P9-R3 record answers** (read-only check): whether feed/discover/city-wall RPCs persist `p_user_lat/lng` anywhere (tables, logs). Expected ephemeral → Data safety "precise location: collected (ephemeral processing), not stored"; privacy label "Location – app functionality, not linked". If persisted, Owner decides retention before S-OPS-2. |
| SRP-17 | Buyer → organizer data for admission is a **user-initiated transfer necessary for the service** (specific action: purchase), not "sharing" under Play's definition; lawyer confirms and the privacy policy states it explicitly (organizer sees name + ticket, not e-mail unless the organizer terms say so — lawyer decides the field list). |

## B. Routing of the 137 rows
- **P9-R3** (+2 items): comment report kind (SRP-7); lat/lng persistence check (SRP-16, record only).
- **D-13** (+3 rows): comment ⋯ report; organizer identity row on event detail + band sheet; D-ENTRY-1 (already §21).
- **S-PW-R3** (+4): `support@` everywhere; itemised deletion list (R109-6); DSA fill UI in Dashboard; App Store id `6763148887` (L-14); plus review 109's R109-1..4 and the 66 contrast failures.
- **STORE-READY (new Mobile packet after D-13, before build 35)**: E-02 § 312g in Mobile checkout ×4; legal links model (SRP-8) + Settings "Yasal"; purpose strings ×4 languages + `locales`; `supportsTablet: false`; blocked permissions (SRP-9/10); `googleServicesFile` wiring (file from Owner, not committed — EAS secret file); L-20 checkout terms text (lawyer's); A-25 retention sentence (lawyer's). Proof: `aapt dump permissions` on build 35, Info.plist strings diff, device rows.
- **S-OPS-2 / Owner**: all 54 OWNER rows; Firebase project + FCM V1 key; review user (PC-OPS-6); trader status in ASC/Play; store listing texts (4 languages) + iPhone 6.9" screenshots from build 35 + Play graphics; support URL = `https://join-folk.com/support` (new static page with the mailbox — S-PW-R3 adds the route, S-07).
- **LAWYER**: 12 LAWYER rows + the 16 drafts' final text with the processor additions and the objectionable-content clause; then Owner sets `status: final` and the legal gate opens (L-13).
- **POST_LAUNCH**: TABLET-1, UGC-FILTER-1, AUTH-SIWA-1 (exists), CONSENT-1 (exists), REFUND-2 (exists).

## C. Order (unchanged target: Packet C ~3–4 Nov)
P9-R3 → review 113 → RECORDS-2b (P9-ACCEPT + this file) → D-13 → review 114 → STORE-READY (Mobile) → S-PW-R3 → review → S-DE-E → build 35 + device run 3 → S-OPS-2 → Packet C. Lawyer work runs in parallel from now; the legal gate (L-13) is the only item that can slip the date.

PRODUCTION NOT_APPLIED for migrations 121–205.
