# JF027-D-MARKETING-1 — Owner dispositions on MARKETING-INVENTORY-1 (OQ-MI-1..15); scope of `SPW-MARKETING` in S-PW-R3; design boards W4–W6

Pending-record (RECORDS-2b). Source: `C:\dev\jf-briefs\MARKETING-INVENTORY-1.md` (report sha256 `d1577bd0c4148982c620bdaf369b2ffd39d8bf9c8ca9aef4f778b5776b8f58c7` before the bridge line). Context: D-ENTITY-1 (free launch), D-ENTRY-1 §21.4, D-WEB-PROFILE-1, D-STORE-READY-2 (SRP-3 `support@`, S-07).

## A. Answers
| OQ | Disposition |
|---|---|
| MI-1 | **D-WEB-SERVE-1**: at launch every join-folk.com route family is served by `spw-web` (W public site + D dashboard). Platform `apps/web` (Next) is **retired**; its only reusable material is `/{lang}/support` FAQ copy (port to W `/support`). The Cloudflare router cutover (MARKETING → W, PUBLIC_WEB → W S-PW build, app.join-folk.com → D S-PW build) becomes a **Packet C runbook step `PC-WEB-1`** with the router version string recorded before/after and a rollback line. Staging rehearsal in S-DE-E only where a staging router exists; otherwise a dry-run checklist. |
| MI-2 | Live PW pages **stay as they are** until PC-WEB-1 — no production deploy before Packet C (standing rule), no corrections to `apps/web`. If Packet C slips past **7 Nov**, the Owner puts a Cloudflare holding page (Impressum + one sentence + support@) in front of the MARKETING family; decision on that date. |
| MI-3 | **Yes**: white text on accent uses `--jf-accent-fill #A94D19` (5.58:1). Design spec v1.5 adopts it; boards repaint their accent buttons. `#D2692E` stays for accent text/icons on bg. |
| MI-4 | **Dark by default** on the public site regardless of system setting; a manual light/dark toggle in the footer; choice stored per viewer (localStorage, try/catch). Legal pages follow the same. Dashboard unchanged (system-following). |
| MI-5 | Official Apple/Google badge artwork, per language (TR/EN/DE/ES), with the vendors' usage rules. Pre-launch state: badges **hidden**, one "Yakında" line; `STORE_LINKS_ENABLED` flips at store approval (asset/config change only, no code). |
| MI-6 | Mapping (D-USER-MODEL-2 §2): **Topluluk** = host without commerce (any tier), **Mekân** = semi_pro, **Promotor** = pro. Semi_pro **keeps** dashboard access (`web_dashboard` capability as today, ED-4 accepted). The site's organizer block uses the three words with no tier names and no pricing. |
| MI-7 | Keep **"16 yaş ve üzeri · Reklam yok"** (D-REVENUE-MODEL-1: bps on payments only, never ads — an Owner commitment). Keep "Relik kazan" (feature exists). |
| MI-8 | Paid tickets and seat plans are **absent** from the site at launch — no "yakında". |
| MI-9 | Nav carries a general **"Giriş yap"** (central login). No "Hesap oluştur" on web; account creation is in the app (badges). The organizer block's CTA is the same "Giriş yap" (WC-5). |
| MI-10 | Keep **last context** (OQ-027S-3 stands); §21.4 is read as "personal on first login". |
| MI-11 | Web persona switch label = **"Hesap değiştir"** (as Mobile §12.2 G5). Raw "Semi Pro"/"Pro" labels on `/workspace` are **removed**; host cards show "Organizatör" (+ venue name where applicable), no tier word — consistent with D-PERSONA-LABEL-1. |
| MI-12 | **Real screenshots** from the D-13 head (captured in S-DE-C phase on the simulator, delivered as assets in S-OPS-2). S-PW-R3 ships the frame component with a placeholder asset path; the real images go in at PC-WEB-1 as an asset-only change. No illustration. |
| MI-13 | Confirmed; `D-ENTITY-1.md` is now on disk. |
| MI-14 | Owner supplies the Play App Signing SHA-256 after the first Play upload (Packet C item `PC-OPS-ANDROID-LINKS`); `assetlinks.json` placeholder until then, noted as a known gap (App Links fall back to the browser). |
| MI-15 | Store forms name **W URLs**: `https://join-folk.com/privacy`, `/terms`, `/imprint`, `/support`, `/account/delete`. Sequencing ruling **D-STORE-AFTER-WEB-1**: store submission happens **after** PC-WEB-1 (web cutover first, then App Store / Play submission), so the review-time router is W. |

## B. `SPW-MARKETING` scope (S-PW-R3 commit; implementation after boards W4–W6)
1. New dark-first Home per boards W4 (desktop) / W5 (mobile): 8 sections as the report §7 (nav, hero with large SVG butterfly mark + one sentence + badges, three people values, organizers Topluluk/Mekân/Promotor, memories visual, 3 steps, FAQ, footer); marketing type scale from the board; ≤860 px nav shows links (sheet or row), not hidden.
2. Central web login + interstitials on tokens per board W6 (`/login` interstitial localised, `/download` localised with store links, real 404 using `notFound`).
3. Housekeeping (no board): `support@` everywhere (W + D LoginPage); L-14 id `6763148887`; badges = real links behind the flag; `/support` route (FAQ ported from PW); `@font-face` Jakarta woff2 400–800 in W; SVG mark + favicon + apple-touch-icon + manifest; OG/meta/hreflang per language + OG image; lazy routes; copy rewrites WC-1..5 ×4 languages (WC-6 kept); 7 legacy components to tokens (OrganizerPage split per D-WEB-PROFILE-1 counts); "Hesap değiştir" + tier labels removed on `/workspace`; `assetlinks` stays placeholder.
4. Proof: parity tests for the 4 languages, computed contrast on every Home pair ≥ 4.5 both modes, no third-party request (network capture), Lighthouse a11y ≥ 95 on `/`, `/support`, `/login`, 404 returns 404, OG preview check for `/` and `/e/:id`.

## C. Design package v1.5 (Owner-side, before S-PW-R3)
Boards **W4** Home desktop (dark + light), **W5** Home mobile (dark + light, open nav), **W6** central login + interstitials + 404; spec adds the marketing type scale, badge treatment, hero mark rule, accent-fill rule (MI-3), dark-default + toggle (MI-4).

## D. Order
P9-R3 → review 113 → RECORDS-2b → D-13 → review 114 → STORE-READY (Mobile) → **S-PW-R3 (incl. SPW-MARKETING)** → review → S-DE-E → build 35 + device run 3 → S-OPS-2 → Packet C (PC-WEB-1 first, then store submission).

PRODUCTION NOT_APPLIED for migrations 121–205.
