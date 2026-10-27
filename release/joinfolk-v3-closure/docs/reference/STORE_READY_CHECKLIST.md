# STORE_READY_CHECKLIST — JF027-STORE-READY-PREP (read-only inventory; input to STORE-READY / S-OPS-2)

Packet: JF-CLOSE-027 · Track: Owner/Ops prep · Date: 2026-10-25 · Session: read-only, subagents 0, no repo writes, no Docker/CLI/EAS, no secrets read.

## 0. Inputs and how this was produced

| item | where | current value | note |
|---|---|---|---|
| Web | `C:\dev\joinfolk-worktrees\spw-web` | branch spw, HEAD `d32e64f7f663f7dcfd898a8b8d1185580c9126a5`, clean | brief names `C:\dev\spw-web`, which does not exist (OQ-SRP-1) |
| Mobile | `C:\dev\joinfolk-worktrees\d12-mobile` | branch d12, HEAD `3eccd110098e5a7a47cd864d55fb90a6cbbb5669`, clean | brief names `C:\dev\d12-mobile`, which does not exist; no `ios/` or `android/` dirs (managed Expo; native values come from `app.json` + config plugins, read in `node_modules/*/plugin/build`) |
| Platform | `C:\dev\joinfolk-worktrees\p9-platform` | branch p9, HEAD `b37e135515d70faadc04b2643d36312bac3f6411`, clean | brief names `C:\dev\p9-platform`, which does not exist; only `supabase/functions/` and deletion/export/report RPC names read |
| Briefs | `C:\dev\jf-briefs\` | JF027-LAUNCH-RESEARCH-1, JOINFOLK-SYSTEM-REFERENCE v1.1, S-PW-R2, REVIEW-109 | read in full |
| Policy pages (fetched 2026-10-25) | Apple: https://developer.apple.com/app-store/review/guidelines/ (1.2, 2.1, 3.1.3(e), 4.8, 5.1.1(v)); Apple age ratings: https://developer.apple.com/help/app-store-connect/reference/app-information/age-ratings-values-and-definitions/ ; Google: https://support.google.com/googleplay/android-developer/answer/13327111 (account deletion), https://support.google.com/googleplay/android-developer/answer/10787469 (Data safety) | 2/2 sources fetched (Apple + Google; 4 pages) | Apple guidelines page shows no last-updated date; both Apple pages were read to ~100k chars (tail not read, relevant sections were inside) |

Paths below are relative to the repo named in the section (W = spw-web, M = d12-mobile, P = p9-platform). Status words: READY / PLACEHOLDER / MISSING / OWNER / LAWYER. Every row carries exactly one. Line numbers are at the HEADs above.

---

## 1. Legal placeholders

The 10 placeholders from LAUNCH-RESEARCH-1 §B1-2 appear in the Web drafts exactly, and the drafts contain no other bracketed token. A grep of `TMG|TTDSG` across the 16 drafts returns 0 hits. A marker grep (`TODO|PLACEHOLDER|LOREM|\[\[|<<|XXX|Musterstadt|Max Mustermann`) over `web/legal`, `web/src` and the Mobile legal screens returns 1 real hit: `W web/src/config.ts:5`, row L-14. The drafts live in `W web/legal/{de,en,es,tr}/*.md` (16 files, all `status: draft`), and `W web/src/pages/LegalPage.tsx` renders them.

| item | where in repo (path:line) | current value | required by | status |
|---|---|---|---|---|
| L-01 `[FOUNDER_FULL_LEGAL_NAME]` (Impressum name, controller, contracting party) | W web/legal/{de,en,es,tr}/imprint.md:12, privacy.md:12, terms.md:12, terms.md:44, organizer-terms.md:12 (20 hits) | placeholder | § 5 Abs. 1 Nr. 1 DDG; Art. 13(1)(a) DSGVO; Apple seller/DSA trader | OWNER |
| L-02 `[REGISTERED_BUSINESS_ADDRESS]` (Impressum address) | W imprint.md:13, privacy.md:12, terms.md:12 × 4 langs (12 hits) | placeholder | § 5 Abs. 1 Nr. 1 DDG; Art. 13 DSGVO | OWNER |
| L-03 `[CONTACT_TELEPHONE_NUMBER]` | W imprint.md:19 × 4 | placeholder | § 5 Abs. 1 Nr. 2 DDG (phone not strictly mandatory, ECJ C-298/07; L-IMPRESSUM-PHONE-1) | LAWYER |
| L-04 `[CONTACT_EMAIL_ADDRESS]` (Impressum e-mail) | W imprint.md:20 × 4 | placeholder; imprint.md:21 already shows `destek@join-folk.com` as support | § 5 Abs. 1 Nr. 2 DDG | OWNER |
| L-05 `[GEWERBEAMT_MUNICIPALITY]` | W imprint.md:14 × 4 | placeholder (needs Gewerbeanmeldung, B4) | § 5 DDG (supervisory/registration info) | OWNER |
| L-06 `[UST_IDNR]` | W imprint.md:15 × 4 | placeholder (A7: verify with tax adviser) | § 5 Abs. 1 Nr. 6 DDG; § 27a UStG | OWNER |
| L-07 `[PRIVACY_CONTACT]` | W imprint.md:22, privacy.md:12, :47, :55 × 4 (16 hits) | placeholder | Art. 13(1)(a)/(b) DSGVO; Art. 10 KVKK | OWNER |
| L-08 `[PLATFORM_FEE_TEXT]` | W organizer-terms.md:28 × 4 | placeholder; value known: "0 %" (D-PLATFORM-FEE-1, `platform_fee_bps=0`) | § 312d BGB / Art. 246a EGBGB price info to organizers; Stripe platform profile | OWNER |
| L-09 `[DISPUTE_PROCESSING_FEE]` | W organizer-terms.md:28 × 4 | placeholder (amount + whether to charge at all) | contract clause | LAWYER |
| L-10 `[VSBG_STATEMENT]` | W imprint.md:32 × 4 | placeholder | § 36 / § 37 VSBG | LAWYER |
| L-11 Impressum register/court line | W imprint.md:10-15 (no Handelsregister line) | absent; Einzelunternehmer without HR entry, so likely not applicable | § 5 Abs. 1 Nr. 4 DDG (only if registered) | LAWYER |
| L-12 Impressum responsible person § 18 Abs. 2 MStV | W imprint.md:24-26 | "der oben genannte Diensteanbieter" (no named person/address of its own) | § 18 Abs. 2 MStV (if journalistic-editorial content) | LAWYER |
| L-13 Legal pages publishable at all | W web/legal/*/*.md:4 (`status: draft` in all 16); W web/scripts/legal-gate-core.mjs:2-6 | gate fails → `/privacy`, `/terms`, `/imprint`, `/organizer-terms` render "Yakında" today | Apple App Store Connect privacy policy URL (required); Play privacy policy (required for Data safety); § 5 DDG | MISSING |
| L-14 Web App Store link | W web/src/config.ts:5 | `https://apps.apple.com/app/joinfolk/idXXXXXXXXXX` (ASC app id is `6763148887`, M eas.json:50) | public download links | PLACEHOLDER |
| L-15 Mobile in-app privacy screen | M app/(auth)/privacy.tsx:36-106 | hard-coded English draft, "Last updated: April 2026" (:37); says analytics are used (:42-44, :82-87); "not intended for children under 13" (:89-94, contradicts 16+); deletion "by contacting support@join-folk.com" (:71-73, contradicts in-app deletion); names Supabase only (:64-65) | Art. 13 DSGVO; Apple 5.1.1(i); Play User Data policy | PLACEHOLDER |
| L-16 Mobile in-app terms screen | M app/(auth)/terms.tsx:36-106 | hard-coded English draft, April 2026; no provider identity, no governing law, no organizer terms; differs from W terms.md | Apple 1.2 (EULA); §§ 305 ff. BGB | PLACEHOLDER |
| L-17 Mobile Impressum | M app/ (no imprint screen; grep `impressum` = 0) | absent | § 5 DDG (app is a digital service; reachable in ≤ 2 taps) | MISSING |
| L-18 Mobile legal links after sign-in | M app/(tabs)/settings.tsx:621-634 (support mailto only); terms/privacy only from sign-up M app/(auth)/sign-up.tsx:420-422 | no Terms/Privacy/Impressum entry once signed in | B2-9; Apple 5.1.1(i) (privacy policy accessible in app) | MISSING |
| L-19 Support mailbox consistency | M settings.tsx:629, privacy.tsx:73, terms.tsx:105 → `support@join-folk.com`; W imprint.md:21, web/src/pages/AccountDeleteRedirect.tsx:19, dashboard/src/lib/accountDeletion.ts:14 → `destek@join-folk.com` | two different mailboxes | Apple 1.2 published contact; Play deletion page | OWNER |
| L-20 Mobile checkout terms line | M components/checkout/CheckoutSummary.tsx:4-5, :54; locales/{tr,en,de,es}/tickets.json:592 | "By continuing you accept the event terms and the terms of use. Refunds follow the event terms." (marked placeholder in the component header) | § 312j BGB button/info; lawyer text | PLACEHOLDER |
| L-21 Legal acceptance version at sign-up | M lib/legal-acceptance.ts:25-28 (`EXPO_PUBLIC_JOINFOLK_TERMS_VERSION`, `EXPO_PUBLIC_JOINFOLK_PRIVACY_VERSION`); Web `VITE_JOINFOLK_TERMS_VERSION` / `VITE_JOINFOLK_PRIVACY_VERSION` | unset → no acceptance version recorded at sign-up (inert by design until legal approval) | Art. 7(1) DSGVO accountability; Apple 1.2 EULA acceptance | OWNER |

## 2. Privacy policy data map (processors the code actually calls)

The privacy draft's processor list is at W web/legal/de/privacy.md:30-39 (same lines in en/es/tr): Supabase :34, Stripe :35, Cloudflare :36, Expo :37, APNs :38, FCM :39. § 25 TDDDG is at :43 and retention at :51.

| item | where in repo (path:line) | current value (purpose · data sent) | required by | status |
|---|---|---|---|---|
| D-01 Supabase (DB, Auth, Storage, Edge Functions) | M lib/supabase.ts (env `EXPO_PUBLIC_SUPABASE_URL`); W `VITE_SUPABASE_URL`; P supabase/functions/* | all account, profile, event, ticket, media, message data; region eu-north-1 per research A9 (not re-verified, no secrets/config read) · listed privacy.md:34 | Art. 13(1)(e), Art. 28 DSGVO | READY |
| D-02 Stripe | P functions/_shared/payments/environment.ts (api.stripe.com), payments-checkout-create, payments-host-account, payments-refund, payments-reconcile, payments-stripe-webhook; M components/checkout/PendingPaymentPanel.tsx (hosted Checkout via expo-web-browser) | payments, refunds, Connect onboarding; buyer e-mail/amount/order ids; card data only at Stripe · listed :35 | Art. 13/28 DSGVO | READY |
| D-03 Cloudflare Stream | P functions/_shared/cloudflare-stream.ts (api.cloudflare.com), event-video-stream, event-video-stream-webhook; M lib/cover-write-rules.ts:51 (tus upload to upload.videodelivery.net) | event cover videos (file + uid) · listed :36 | Art. 13/28 DSGVO | READY |
| D-04 Expo push (650 Industries) | P functions/_shared/push-delivery.ts (exp.host/--/api/v2/push/send); M lib/notifications/push-token.ts:76 (`getExpoPushTokenAsync`), :79 (`register_push_token_v1`) | push token + masked payload (no avatar/UGC, D-PUSH-PRIVACY-1) · listed :37 | Art. 13/28 DSGVO | READY |
| D-05 APNs / FCM | via Expo (D-04) | device push delivery · listed :38-39 | Art. 13 DSGVO | READY |
| D-06 Resend (transactional e-mail) | P functions/_shared/email-delivery.ts:26 (`https://api.resend.com/emails`), :96-98 (from `security@join-folk.com`, to user e-mail); P functions/transactional-email/index.ts | recipient e-mail + "password changed" mail content · **absent from the processor list**; privacy.md:28 only names "E-Mail" providers generically | Art. 13(1)(e) DSGVO (recipients) | MISSING |
| D-07 Auth e-mail (sign-up verification, password reset) | M app/(auth)/sign-up.tsx:162-166 (`emailRedirectTo`), M app/reset-password.tsx:222 | sent by Supabase Auth SMTP; which SMTP provider (Supabase default or custom, e.g. Resend) is not in the repo | Art. 13 DSGVO | OWNER |
| D-08 Expo Updates (OTA) | M app.json:93-98 (`updates.url` u.expo.dev, `runtimeVersion` appVersion); package.json:59 expo-updates | the device contacts Expo servers for update checks (IP, platform, runtime version) · **absent from processor list** | Art. 13 DSGVO | MISSING |
| D-09 Map deep links (Apple Maps / Google Maps) | M lib/venue-detail.v2.ts:209-222 | user-initiated outbound link with the address or lat/lng in the URL; no SDK, not a processor · not mentioned | Art. 13 DSGVO (mention optional) | LAWYER |
| D-10 Fonts | M package.json:15-23 (@expo-google-fonts bundled into the binary, no runtime fetch); W self-hosted Jakarta Sans (S-PW-R2 SPWR2-NO-THIRD-PARTY, REVIEW-109 §7) | no third-party font host at run time | § 25 TDDDG / LG München I 3 O 17493/20 | READY |
| D-11 Analytics / crash SDKs | M lib/analytics.ts:46-78 (console-only stub with TODO); M package.json (no Sentry/Firebase/Amplitude) ; W no third-party scripts | none in code, but M privacy.tsx:82-87 claims analytics (see L-15) | Apple privacy labels; Play Data safety | READY |
| D-12 Image CDN | Supabase Storage only; city posters/relics bundled (M assets/) | no separate CDN | — | READY |
| D-13 Geocoding / map tiles | none (no maps SDK in M package.json; no geocoding host in code) | none | — | READY |

## 3. Apple (App Store)

| item | where in repo (path:line) | current value | required by | status |
|---|---|---|---|---|
| A-01 Bundle id | M app.json:13 | `com.joinfolk.app` | ASC | READY |
| A-02 Marketing version | M app.json:5; runtimeVersion policy appVersion :93-95 | `1.0.0` | ASC | READY |
| A-03 Build number | M app.json:14 (`"24"`, ignored), M eas.json:3 (`appVersionSource: remote`), :32 / :38 (`autoIncrement`) | remote counter; last iOS build 34 (EAS 75fa5a39, from 3eccd110) → next 35 automatically | ASC | READY |
| A-04 ASC app id | M eas.json:50, :55 | `6763148887` | eas submit | READY |
| A-05 NSLocationWhenInUseUsageDescription | M app.json:20 | "Konum, bulunduğun şehirde hatıra paylaşman için kullanılır." Turkish only; covers city-wall memories only, but location also feeds the feed/discover distance (M lib/feed.v2.ts, lib/feed-venue-discovery.ts `p_user_lat/lng`) and the event page (M app/(tabs)/event/[id].tsx:2407) | 5.1.1(ii) purpose strings must explain every use | PLACEHOLDER |
| A-06 NSLocationAlways / AlwaysAndWhenInUse | auto-applied expo-location default (node_modules/expo-location/plugin/build/withLocation.js:5, :21-29) | "Allow $(PRODUCT_NAME) to access your location" (no background mode; never requested) | 5.1.1(ii) | PLACEHOLDER |
| A-07 NSCameraUsageDescription | defaults: node_modules/expo-camera/plugin/build/withCamera.js:5, expo-image-picker/plugin/build/withImagePicker.js:6 (no plugin config in app.json) | "Allow $(PRODUCT_NAME) to access your camera"; used for QR check-in (M app/(tabs)/event/[id]/scan.tsx:415), friend QR (app/social/friends-qr.tsx:72), photo capture (app/(tabs)/share-photo.tsx:105, components/event-detail/modules/CameraModule.tsx:217) | 5.1.1(ii) | PLACEHOLDER |
| A-08 NSPhotoLibraryUsageDescription | defaults: withImagePicker.js:8, expo-media-library/plugin/build/withMediaLibrary.js:28 | "Allow $(PRODUCT_NAME) to access your photos"; used by profile-complete.tsx:112, profile-edit.tsx:129, share-photo.tsx:126, CoverMediaStep.tsx:62/:73, venue host-panel.tsx:588 | 5.1.1(ii) | PLACEHOLDER |
| A-09 NSPhotoLibraryAddUsageDescription | default withMediaLibrary.js:29 | "Allow $(PRODUCT_NAME) to save photos"; used M components/viewer/UnifiedViewer.tsx:383-392 | 5.1.1(ii) | PLACEHOLDER |
| A-10 NSMicrophoneUsageDescription | defaults from expo-camera, expo-image-picker, expo-av (node_modules/expo-av/plugin/build/withAV.js:5) | "Allow $(PRODUCT_NAME) to access your microphone"; **no feature uses the microphone** (no recording; video comes from the library only, CoverMediaStep.tsx:73; expo-av only plays scan sounds, scan.tsx:166-167) → set `microphonePermission: false` | 5.1.1(ii); data minimisation | PLACEHOLDER |
| A-11 NSCalendarsUsageDescription (+FullAccess) | M app.json:72-75 (expo-calendar `calendarPermission`) | "Takvime ekle'ye dokunduğunda etkinliği takvimine eklemek için kullanılır." Turkish only; used M lib/calendar-add.ts:15 | 5.1.1(ii) | PLACEHOLDER |
| A-12 NSRemindersUsageDescription (+FullAccess) | default node_modules/expo-calendar/plugin/build/withCalendar.js:6 | "Allow $(PRODUCT_NAME) to access your reminders"; reminders API unused (M lib/reminders.ts uses local notifications) | 5.1.1(ii) | PLACEHOLDER |
| A-13 Notifications permission | M lib/notifications/push-token.ts:75 (`requestPermissionsAsync`) | no Info.plist string needed | — | READY |
| A-14 Info.plist localisation | M app.json (no `locales` key, no InfoPlist.strings) | permission strings are mixed TR/EN defaults and not localised to tr/en/de/es | 5.1.1(ii) (strings shown to all users) | MISSING |
| A-15 Sign in with Apple | M app/(auth)/sign-in.tsx:199 (`signInWithPassword`); grep `signInWithOAuth|signInWithIdToken|apple-authentication` = 0 | e-mail+password only → exception "exclusively uses your company's own account setup" applies; SIWA **not needed** (adding Google login later forces it, AUTH-SIWA-1) | 4.8 | READY |
| A-16 Age rating (13+/16+/18+ scheme) | features: social feed of UGC (feed/photos), DMs, comments, city walls; nightlife events (posters may show alcohol); photo voting module; no gambling, no dating, no unrestricted web (expo-web-browser opens only Stripe/dashboard/known URLs) | questionnaire answers: social media = yes (→ 13+); UGC = yes; messaging = yes; alcohol/tobacco/drug references = infrequent (→ 13+; "frequent" → 18+); mature/suggestive = infrequent; contests = infrequent; gambling = no; unrestricted web = no. **Recommended 16+**: the questionnaire alone gives ≥ 13+; the service's own minimum age is 16 (D-AGE-16-SERVER), so set a higher rating if ASC offers it (VERIFY at submission, A1). 18+ only if the Owner judges alcohol references "frequent" | 2.3.6; age-rating page | OWNER |
| A-17 UGC filter before posting (1.2 bullet 1) | grep `profanity|blocklist|objectionable|content_filter` in M lib/app/components and P migrations = 0 | no pre-post filter; post-hoc only: report → local hide (M components/moderation/ModerationProvider.tsx:1-8) + Ops `ops_list_reports_v1`, `ops_get_report_v1`, `ops_transition_report_v1`, `ops_moderate_media_v1`, `ops_unpublish_event_v1` | 1.2 "a method for filtering objectionable material" | MISSING |
| A-18 Report: users, messages, media, events | M lib/ugc-report-rules.ts:30 (kinds `user`,`message`,`media`,`event`); entry points app/social/user-profile.tsx:1307, components/moderation/useEventItemMenu.tsx:25 (event detail, Home, Discover), components/viewer/ViewerProvider.tsx:86 (media), screens/messages/ConversationScreen.tsx:373, :451 (messages); RPC `submit_report_v1` (lib/ugc-report.v1.ts:70) | present on 4 surface kinds | 1.2 bullet 2 | READY |
| A-19 Report: comments | M components/event-detail/MemoryCommentsSheet.tsx, components/viewer/PhotoCommentsSheet.tsx (no report action); P content_reports_v1 target_kind check (migrations/20270222120000_p9_store_build_server_items.sql:2362) has no `comment` kind | comments **not reportable** (client and server) | 1.2 bullet 2; B2-2 ("comments") | MISSING |
| A-20 Block | M components/social/BlockControl.tsx (app/social/user-profile.tsx:1304), ModerationProvider `confirmBlock` → `block_user_v1` (lib/block.v1.ts:15); list app/social/blocked-users.tsx; host side app/host/followers.tsx | present; reversible in Ayarlar › Engellenenler | 1.2 bullet 3 | READY |
| A-21 Timely response to reports (≤ 24 h) | Ops RPCs as A-17 (P migrations); staffing/process not in repo | tools exist; staffed Ops identities + rota are S-OPS-2 | 1.2 bullet 2 | OWNER |
| A-22 Published contact in app | M app/(tabs)/settings.tsx:621-634 | "Contact Support" → mailto `support@join-folk.com` (see L-19) | 1.2 bullet 4 | READY |
| A-23 EULA / community rules accepted at sign-up | M app/(auth)/sign-up.tsx:397-424 (consent checkbox → terms + privacy) | checkbox exists; the linked terms are the English draft (L-16) with prohibited conduct (terms.tsx §5) but no explicit "no tolerance for objectionable content / abusive users" clause | 1.2 (terms users must agree to) | PLACEHOLDER |
| A-24 Account deletion in-app | M app/(tabs)/settings.tsx:640 → app/account/delete.tsx → lib/account-deletion.ts:35-51 (`functions.invoke("account-deletion")`) → P functions/account-deletion/index.ts:143 (`item10_request_account_deletion_v1`), :40-74 (advance/complete); host blocker → transfer link (delete.tsx:86) | server-side deletion, not a mailto | 5.1.1(v) | READY |
| A-25 Deletion retention sentence (Mobile) | M locales/tr/profile.json:216, locales/en/profile.json:216 | "Some transaction records are kept without your active account identity." No statute or period named (Web names § 147 AO / § 257 HGB, dashboard de.json:4146) | B2-1; Art. 13(2)(a) DSGVO | LAWYER |
| A-26 Export compliance | M app.json:19 | `ITSAppUsesNonExemptEncryption: false` (HTTPS/TLS through OS + keychain via expo-secure-store only) | ASC export compliance | READY |
| A-27 Review account | M app/(auth)/sign-in.tsx:199 (e-mail+password; **no OTP login exists**, unlike the brief's premise); sign-up requires e-mail verification (sign-up.tsx:166) | plan (D-REVIEW-ACCOUNT-1): (1) Owner creates a dedicated production user during PC-OPS-6, e.g. `appreview@join-folk.com` on a mailbox the Owner reads, and completes e-mail verification + profile (birthdate ≥ 16); (2) password only in the Owner's secret store, entered in ASC "Sign-in information"; (3) no bypass codes; (4) fallback: if login fails, the reviewer uses "Contact" in Review notes → Owner mailbox; reset password via the Owner-read inbox; (5) the account owns a host persona with one published event so Report/Block/Delete/scan are reviewable | 2.1(a) demo account | OWNER |
| A-28 Review notes text | not in repo | needs: 3.1.3(e) explanation (physical admission tickets, QR at the door, Stripe hosted checkout); paid-ticketing state (A3 case a/b); where Report / Block / Delete account / Terms live; seeded city | 2.1, 2.3.1(a), 3.1.3(e) | OWNER |
| A-29 Privacy nutrition labels | not in repo | derive from §4 data types: Contact info (e-mail, name, phone, address), Identifiers (user id, push token = device id), User content (photos, videos, messages, other UGC), Purchases (purchase history), Location (precise, app functionality), Sensitive = none; Diagnostics = none collected; tracking = no | ASC App Privacy | OWNER |
| A-30 App Tracking Transparency | M package.json (no ad/attribution SDK) | no ATT prompt needed | 5.1.2 | READY |
| A-31 3.1.3(e) payment route | M components/checkout/PendingPaymentPanel.tsx (Stripe hosted Checkout via expo-web-browser) | physical admission tickets paid outside IAP | 3.1.3(e) | READY |

## 4. Google Play

| item | where in repo (path:line) | current value | required by | status |
|---|---|---|---|---|
| G-01 Package name | M app.json:24 | `com.joinfolk.app` | Play | READY |
| G-02 versionCode | M eas.json:3 (remote), :32 (production autoIncrement) | last Android build vc3 (EAS 5605345d, staging APK) → next vc4 | Play | READY |
| G-03 Target / compile SDK | M node_modules/react-native/gradle/libs.versions.toml:4-5 (no override in app.config.js:27-38) | targetSdk 36 / compileSdk 36 | Play target API (≥ 35 for new apps) | READY |
| G-04 Permissions (merged, inferred from app.json + library manifests + auto-applied plugins; verify with `aapt dump permissions` on build 35) | app.json:25-27; node_modules/{expo-camera,expo-image-picker,expo-media-library,expo-location,expo-notifications,expo-file-system,expo-video}/android/src/main/AndroidManifest.xml; plugin builds (A-06..A-12) | 18: INTERNET, ACCESS_NETWORK_STATE, ACCESS_WIFI_STATE (netinfo), ACCESS_FINE_LOCATION, ACCESS_COARSE_LOCATION, CAMERA, RECORD_AUDIO, MODIFY_AUDIO_SETTINGS, READ_EXTERNAL_STORAGE, WRITE_EXTERNAL_STORAGE, READ_MEDIA_IMAGES, READ_MEDIA_VIDEO, READ_MEDIA_AUDIO, READ_MEDIA_VISUAL_USER_SELECTED, READ_CALENDAR, WRITE_CALENDAR, POST_NOTIFICATIONS, RECEIVE_BOOT_COMPLETED | Play Permissions policy | OWNER |
| G-05 READ_MEDIA_IMAGES / READ_MEDIA_VIDEO / READ_MEDIA_AUDIO | expo-media-library plugin (node_modules/expo-media-library/plugin/build/withMediaLibrary.js:7-9) | broad media read declared; app only picks (system picker) and saves (UnifiedViewer.tsx:392) → block via `android.blockedPermissions` or file the Photo & Video permissions declaration | Play Photo and Video Permissions policy | MISSING |
| G-06 RECORD_AUDIO | expo-camera manifest :3, expo-image-picker / expo-av plugins | declared but unused (A-10) | Play Permissions policy (minimise) | MISSING |
| G-07 Location (foreground only) | app.json:26; no ACCESS_BACKGROUND_LOCATION | foreground only → no background-location declaration | Play location policy | READY |
| G-08 Data safety: e-mail address | sign-up / auth | collected yes · shared no (processors exempt) · purpose account mgmt, app functionality, developer comms · in transit encrypted yes · deletable yes | Data safety | OWNER |
| G-09 Data safety: name | profile (display name, @handle) | collected yes (optional field = no, required) · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-10 Data safety: user IDs | Supabase user id, @handle | collected yes · shared no · account mgmt · encrypted yes · deletable yes | Data safety | OWNER |
| G-11 Data safety: phone number | M app/account/contact.tsx; delivery_phone_e164 in app/account/addresses.tsx | collected yes (optional) · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-12 Data safety: address | M app/account/addresses.tsx (delivery addresses) | collected yes (optional) · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-13 Data safety: other personal info (date of birth, city) | sign-up birthdate (age ≥ 16) | collected yes · shared no · app functionality / compliance · encrypted yes · deletable yes | Data safety | OWNER |
| G-14 Data safety: precise location | M lib/feed.v2.ts, lib/feed-venue-discovery.ts, lib/cover-write-rules.ts (`p_user_lat/lng`), components/city-wall/CityWallView.tsx:71 | collected yes (sent to RPCs; whether stored or ephemeral must be confirmed, OQ-SRP-16) · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-15 Data safety: purchase history | orders/tickets (Stripe for card data) | collected yes · shared no (Stripe = processor; organizer sees buyer for admission, OQ-SRP-17) · app functionality · encrypted yes · deletable partially (retained § 147 AO) | Data safety | OWNER |
| G-16 Data safety: photos | profile/event/city-wall photos | collected yes · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-17 Data safety: videos | event cover video (Cloudflare Stream) | collected yes · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-18 Data safety: other in-app messages | DMs (lib/dm.v1.ts) | collected yes · shared no · app functionality · encrypted yes (in transit) · deletable yes | Data safety | OWNER |
| G-19 Data safety: other user-generated content | comments, event texts, polls, checklists | collected yes · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-20 Data safety: app interactions | favorites, follows, reports, votes, likes | collected yes · shared no · app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-21 Data safety: device or other IDs | Expo push token (push-token.ts:79) | collected yes · shared no (Expo processor) · developer comms / app functionality · encrypted yes · deletable yes | Data safety | OWNER |
| G-22 Data safety: not collected | crash logs/diagnostics (no SDK, D-11); calendar (written on device only, lib/calendar-add.ts); contacts; audio; health; web history | declare "not collected" | Data safety | READY |
| G-23 Account-deletion web URL | W web/src/App.tsx:35 → web/src/pages/AccountDeleteRedirect.tsx:5-15 (join-folk.com/account/delete → dashboard origin) → W dashboard/src/pages/AccountDeletePage.tsx (signed-in: deletion flow; signed-out :140-163: mailto request to `destek@join-folk.com`, "This form deletes nothing") | URL exists, names JoinFolk, signed-out request path without the app (mailto accepted for launch per REVIEW-109 Owner answer; P9 `submit_account_deletion_request_v1` intake exists, P migrations/20270222120000_p9_store_build_server_items.sql:20, not yet used by Web) | Play account deletion (web link resource) | READY |
| G-24 Deletion page lists deleted vs kept data | W dashboard/src/pages/AccountDeletePage.tsx:92-93; dashboard/src/i18n/locales/{de,en,es,tr}.json:4146 (retention), :4153 (warning) | **kept**: purchase records for the statutory period (§ 147 AO, § 257 HGB) is listed; **deleted**: no itemised list (S-PW-R3 "what is deleted/kept") | Play: retention must be disclosed (privacy policy acceptable); D-STORE-READY-1 / S-PW-R3 scope | MISSING |
| G-25 Data safety: deletion question + URL field | Play Console | "users can request deletion: yes"; URL = https://join-folk.com/account/delete | Data safety | OWNER |
| G-26 Content rating (IARC) | features as A-16 | category: social/communication; violence no; sexual content no; profanity no (UGC may contain); controlled substances: references possible via event posters (UGC); gambling no; users interact = yes; shares user location with other users = no (geo-gate only); UGC sharing = yes; digital purchases = no (physical admission tickets via Stripe); unrestricted internet = no | Play content rating questionnaire | OWNER |
| G-27 App access (login instructions) | as A-27 | "All functionality requires sign-in. E-mail: <review user>; password: <from Owner store>. No OTP, no 2FA. Account is pre-verified, ≥ 16, has a host persona with a published event. Report/Block: ⋯ on any event card, photo viewer, profile; Delete account: Ayarlar › Hesabı sil." | Play App access | OWNER |
| G-28 Ads declaration | M package.json (no ad SDK) | "No ads" | Play Ads declaration | READY |
| G-29 Target audience | sign-up age ≥ 16 (D-AGE-16-SERVER) | 16-17 and 18+ only; not designed for children (Families policy n/a) | Play target audience | OWNER |
| G-30 Financial features / payments declaration | Stripe Connect ticketing | declare "none of the listed financial features" (ticket payments via Stripe, not a financial app); confirm in Console | Play financial features declaration | OWNER |

## 5. Legal / EU

| item | where in repo (path:line) | current value | required by | status |
|---|---|---|---|---|
| E-01 § 312g notice, Web public Event page | W dashboard/src/pages/EventSharePage.tsx:316-317 (`spw.public.noWithdrawal`, shown when `cta === "buy"`, above the open-app action); dashboard/src/i18n/locales/de.json:4243 (+ en/es/tr) | "Kein Widerrufsrecht: … nach § 312g Abs. 2 Nr. 9 BGB …" in 4 languages (lawyer to confirm wording) | § 312g Abs. 2 Nr. 9 BGB; Art. 246a § 1 Abs. 3 EGBGB | READY |
| E-02 § 312g notice, Mobile checkout (where purchases actually happen) | M components/checkout/CheckoutSummary.tsx:54 (only `tickets:d2_checkout.terms`); grep `312g|Widerruf(srecht)|withdrawal|cayma` in M locales = 0 | **absent** above the Mobile pay button | § 312g Abs. 2 Nr. 9 BGB + Art. 246a EGBGB (inform before the order); D-LEGAL-CITATIONS-1 ("web and mobile copy, 4 languages") | MISSING |
| E-03 § 312g in terms | W web/legal/{de,en,es,tr}/terms.md (grep hit) | present in the drafts | § 312g BGB | READY |
| E-04 § 25 TDDDG, Web | W web/legal/de/privacy.md:43; no third-party scripts (S-PW-R2; REVIEW-109 §7 network capture) | only strictly necessary storage (Supabase session; Stripe fraud cookies during payment) → no consent banner; CONSENT-1 is POST_LAUNCH | § 25 Abs. 2 Nr. 2 TDDDG | READY |
| E-05 § 25 TDDDG, Mobile | M AsyncStorage (hidden list lib/hidden-content.ts, drafts, caches), expo-secure-store (lib/offline-ticket-cache.ts), Supabase session; push token after OS prompt; no analytics/ads SDK (D-11) | all storage strictly necessary for the requested service; push via OS consent; no consent dialog live, none required today (lawyer to confirm) | § 25 TDDDG | READY |
| E-06 DSA organizer identity, Web (what shows for paid Events today) | W dashboard/src/lib/organizerIdentity.ts:3-19 (host persona + name + address + ≥ 1 contact, else null); EventSharePage.tsx:62, :100; server: P migrations/20270222120000_p9_store_build_server_items.sql:18-19, :2171-2222 (`hosts.legal_name/address_text/contact_email/contact_phone`, `update_host_profile_v1`, `get_event_share.organizer_identity`) | **nothing shows today**: Platform at Packet C head lacks the fields; P9 adds them but P9 is not accepted (review 112 pending); the block renders only once P9 ships and a host fills the fields | DSA Art. 30/31 (trader organizers); L-DSA-TRADER-1 | OWNER |
| E-07 DSA fields: organizer fill UI | grep `update_host_profile_v1` in W dashboard/src and M = 0 | no screen lets an organizer enter legal name/address/contact | DSA Art. 30 | MISSING |
| E-08 DSA identity on Mobile event detail / before Mobile purchase | grep `organizer_identity` in M = 0 (one unrelated hit in lib/social/socialRowResolver.ts) | not shown in Mobile | DSA Art. 30/31 | MISSING |
| E-09 Stripe Connect organizer terms link | W web/legal/*/organizer-terms.md:26-28 (fees/payouts, no Stripe reference); EventSharePage.tsx:388 links `/organizer-terms` | organizer terms do not reference the Stripe Connected Account Agreement | Stripe Connect platform terms; L-TERMS-SPLIT-1 | LAWYER |
| E-10 Refund / cancellation text (D-FEE-REFUND-1: organizer-initiated refunds; platform fee refunded pro rata) | W web/legal/de/organizer-terms.md:18-20, terms.md:30-32; M locales/*/tickets.json:592 ("Refunds follow the event terms"); W dashboard/src/i18n/locales/tr.json:3847, :4157, :4245 (Ops/cancel copy) | cancellation → refund path stated; **fee-refund rule not stated anywhere**; no buyer-initiated refund (REFUND-2 P10) | §§ 312d, 312g BGB info; Stripe refund policy URL (B4) | LAWYER |
| E-11 Minors buying tickets (16-17) | M app/(auth)/terms.tsx:47-50 ("If you are under 18, you represent that you have parental or guardian consent") | draft clause | § 110 BGB (L-MINOR-CONTRACT-1) | LAWYER |
| E-12 KVKK transfer clause | W web/legal/*/privacy.md:47 | Art. 9 KVKK wording, territorial scope uncertain | L-KVKK-1 | LAWYER |
| E-13 Which organizers are traders | organizer personas (host vs personal) | personal persona never shows identity; all host personas treated as potential traders | L-DSA-TRADER-1 | LAWYER |

## 6. Store listing

No store metadata exists in the repos (no `store.config.json`, `fastlane/` or `metadata/` in Mobile). Candidate copy for descriptions lives in W web/src/lib/marketingCopy.ts (FAQ/marketing text, TR/EN/DE).

| item | where in repo (path:line) | current value | required by (limit) | status |
|---|---|---|---|---|
| S-01 App name | M app.json:3 | "JoinFolk" | Apple name ≤ 30; Play title ≤ 30 | READY |
| S-02 Subtitle (Apple) | — | none | Apple ≤ 30 | OWNER |
| S-03 Short description (Play) | — | none | Play ≤ 80 | OWNER |
| S-04 Description / full description | — (candidate source W web/src/lib/marketingCopy.ts) | none; 4 languages needed (tr/en/de/es) | Apple ≤ 4000; Play ≤ 4000 | OWNER |
| S-05 Keywords (Apple) | — | none | Apple ≤ 100 bytes, comma-separated | OWNER |
| S-06 Category | — | none (candidates: Apple Social Networking or Lifestyle; Play Events or Social) | Apple primary + secondary; Play category | OWNER |
| S-07 Support URL | — (only mailto in app, M settings.tsx:629) | no support web page | Apple: required URL with contact info | MISSING |
| S-08 Marketing URL | W web root `/` (web/src/App.tsx:20, Home) | https://join-folk.com (candidate) | Apple optional; Play website optional | OWNER |
| S-09 Privacy policy URL | W web/src/App.tsx:30 (`/privacy`) | route exists but renders "Yakında" until the drafts are final (L-13) | Apple required; Play required | MISSING |
| S-10 iPhone screenshots | — | none | Apple: 6.9" (1320×2868 or 1290×2796) required, 1–10 per locale; 6.5" (1284×2778 / 1242×2688) used if 6.9" absent | OWNER |
| S-11 iPad screenshots | M app.json:12 (`supportsTablet: true`) | none; because the iPad build is enabled, iPad 13" (2064×2752 or 2048×2732) screenshots are required and the iPad UI is reviewed | Apple | OWNER |
| S-12 Play graphics | — | none | Play: icon 512×512 PNG; feature graphic 1024×500; phone screenshots 2–8 (min side 320 px, max 3840 px, ratio ≤ 2:1); 7"/10" tablet screenshots if tablets targeted | OWNER |
| S-13 Promotional text (Apple) | — | none | Apple ≤ 170 | OWNER |
| S-14 Release notes / What's New | — | none (first release: not shown on v1.0 in Apple; Play "release notes" ≤ 500 per language) | Apple ≤ 4000; Play ≤ 500 | OWNER |
| S-15 App icon | M app.json:7, :11 (`./assets/app-icon/light-1024.png`), adaptive icon :28-31 | present | Apple 1024×1024 no alpha; Play adaptive | READY |
| S-16 Seller / copyright line | ASC / Play Console | seller name = Einzelunternehmer legal name (L-01) | ASC copyright; Play developer name | OWNER |
| S-17 EU DSA trader status in App Store Connect and Play Console | ASC "Trader status", Play developer verification | not declared; a trader must publish address, phone, e-mail on the EU listing | DSA Art. 30–31 (Apple and Google trader declaration) | OWNER |

## 7. Build / signing

| item | where in repo (path:line) | current value | required by | status |
|---|---|---|---|---|
| B-01 EAS profiles | M eas.json:5-46 | development (dev client, internal), preview (internal, APK), emulatorUat (APK, `JF_ANDROID_BUILD_ARCHS=x86_64`, local Supabase URL), production (channel production, autoIncrement), staging (internal, environment preview, iOS store distribution, Android APK) | EAS | READY |
| B-02 Production profile env | M eas.json:30-33 (no `env`, no `environment` key → EAS "production" environment) | the EAS production environment must carry the production `EXPO_PUBLIC_*` values (names in B-06) | build 35 production | OWNER |
| B-03 Play upload artifact | M eas.json:30-33 (production: default Android app bundle) vs staging :42-44 (APK) | the first Play upload must come from the production profile (AAB); vc3 was a staging APK | Play (AAB required) | READY |
| B-04 iOS build 34 → 35 | EAS build 75fa5a39 (from Mobile 3eccd110, TestFlight submission 0c4f97e8); M eas.json:3 remote counter | build 35 gets buildNumber 35 automatically; version stays 1.0.0 | ASC | READY |
| B-05 Android vc3 → vc4 | EAS build 5605345d (versionCode 3, staging APK) | build 35 → versionCode 4 via remote autoIncrement (production profile shares the remote counter) | Play | READY |
| B-06 Env vars (names only) | M: `EXPO_PUBLIC_SUPABASE_URL`, `EXPO_PUBLIC_SUPABASE_ANON_KEY`, `EXPO_PUBLIC_ENVIRONMENT`, `EXPO_PUBLIC_WEB_ORIGIN`, `EXPO_PUBLIC_AUTH_CALLBACK_ORIGIN`, `EXPO_PUBLIC_DASHBOARD_ORIGIN`, `EXPO_PUBLIC_JOINFOLK_TERMS_VERSION`, `EXPO_PUBLIC_JOINFOLK_PRIVACY_VERSION`, `JF_ANDROID_BUILD_ARCHS` (emulator only, app.config.js:9). P functions: `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `STRIPE_SECRET_KEY`, `STRIPE_PUBLISHABLE_KEY`, `STRIPE_WEBHOOK_SECRET`, `STRIPE_CONNECT_WEBHOOK_SECRET`, `STRIPE_ACCOUNT_COUNTRY`, `STRIPE_API_BASE`, `PAYMENTS_RECONCILE_SECRET`, `CLOUDFLARE_ACCOUNT_ID`, `CLOUDFLARE_STREAM_API_TOKEN`, `CLOUDFLARE_STREAM_WEBHOOK_SECRET`, `EXPO_ACCESS_TOKEN`, `PUSH_DISPATCH_SECRET`, `NOTIFICATION_DELIVERY_MODE`, `RESEND_API_KEY`, `TRANSACTIONAL_EMAIL_WEBHOOK_SECRET`, `SHARED_MEDIA_DELETION_WORKER_SECRET`, `SHARED_MEDIA_DELETION_DELETE_TIMEOUT_MS`, `ITEM10_EXPORT_LINK_TTL_SECONDS`, `JOINFOLK_MOBILE_RELEASE_ROOT`. W: `VITE_SUPABASE_URL`, `VITE_SUPABASE_ANON_KEY`, `VITE_PUBLIC_WEB_URL`, `VITE_DASHBOARD_URL`, `VITE_AUTH_WEB_URL`, `VITE_AUTH_EMAIL_CALLBACK_URL`, `VITE_EVENT_SHARE_ORIGIN`, `VITE_IOS_APP_STORE_URL`, `VITE_ANDROID_PLAY_STORE_URL`, `VITE_JOINFOLK_TERMS_VERSION`, `VITE_JOINFOLK_PRIVACY_VERSION` | values not read | Packet C / build 35 | OWNER |
| B-07 Push disabled on staging | P functions/_shared/delivery-mode.ts:3-12, :37-51 (`NOTIFICATION_DELIVERY_MODE` = live / local_sink / allowlist; unset fails closed) | staging = allowlist/off (cloned tokens); production must run `live` (PACKET_C_RUNBOOK 3.3) | Packet C | OWNER |
| B-08 Android push credentials (FCM) | M app.json:23-51 (no `android.googleServicesFile`); no google-services.json in repo | Expo push tokens on Android need the Firebase config file in the build + FCM V1 key in EAS credentials; absent from config | Expo push on Android | MISSING |
| B-09 Signing | EAS-managed (not in repo) | iOS distribution certificate + provisioning profile; Android upload keystore; enrol Play App Signing on first upload | ASC / Play | OWNER |
| B-10 OTA updates | M app.json:93-98 (runtimeVersion appVersion, updates url); eas.json:31 channel production | production channel bound to version 1.0.0 | — | READY |
| B-11 Universal / App Links | M app.json:15-17 (`applinks:app.join-folk.com`), :32-48 (Android intent filter `/e/`, autoVerify) | requires apple-app-site-association + assetlinks.json on app.join-folk.com with the production Team ID / Play signing SHA-256 | deep links on store builds | OWNER |
| B-12 Cleartext traffic | M app.config.js:29-36 | `usesCleartextTraffic` only when `JF_ANDROID_BUILD_ARCHS` is set (emulator UAT); production unaffected | Play security | READY |

## 8. Summary

### Counts per status (rows in sections 1–7)

| status | count |
|---|---|
| READY | 41 |
| PLACEHOLDER | 13 |
| MISSING | 17 |
| OWNER | 54 |
| LAWYER | 12 |
| **total** | **137** |

### Top 10 submission blockers (in order)

1. **Legal pages not publishable** (L-13, S-09): all 16 drafts are `status: draft`, so the privacy URL both stores require shows "Yakında". Needs the lawyer's final text, then the Owner publishes.
2. **10 placeholders unfilled** (L-01…L-10): company data from the Owner, clauses from the lawyer. Blocks item 1.
3. **No § 312g notice in Mobile checkout** (E-02). Purchases start in the app; D-LEGAL-CITATIONS-1 requires mobile copy in 4 languages.
4. **Mobile in-app legal is stale and contradicts the product** (L-15, L-16), and there is no Impressum or legal link after sign-in (L-17, L-18). The English April-2026 privacy text claims analytics, a minimum age of 13 and deletion by e-mail.
5. **iOS purpose strings** (A-05…A-12, A-14): Expo's generic English defaults for camera, photos, save, microphone, reminders and location-always, Turkish-only location/calendar strings, and no localisation. Microphone and reminders are declared but unused.
6. **UGC moderation gaps for 1.2** (A-17, A-19): no pre-post filter, comments not reportable (client and server). Ops 24 h response is not yet staffed (A-21, S-OPS-2).
7. **Android policy/config** (G-05, G-06, B-08): broad READ_MEDIA_* and unused RECORD_AUDIO are declared, and the FCM config needed for Android push is missing.
8. **Processor list incomplete** (D-06, D-08): Resend (e-mail) and Expo Updates are called by the code but not listed. Auth SMTP provider unknown (D-07).
9. **DSA trader identity** (E-06…E-08, S-17): no organizer fill UI, nothing shown on Mobile, server fields wait for P9 acceptance, and no store trader declaration yet.
10. **Owner submission inputs** (A-27, A-28, A-29, G-08…G-21, G-26, G-27, §6): review account (e-mail+password, not OTP), review notes, privacy labels / Data safety, rating questionnaires, listing copy and screenshots (iPad included, S-11), plus a support URL (S-07).

### Who does what (no decisions taken)

- **STORE-READY (code, Mobile/Web; with D-13 / S-PW-R3 where those own the surface):** E-02 § 312g in Mobile checkout ×4 languages; L-15/L-16/L-17/L-18 (replace in-app legal with the final texts or links, add Impressum + legal entries in Settings); A-05…A-12 + A-14 (explicit plugin strings for camera/photos/save/location/calendar in tr/en/de/es via `locales`, `microphonePermission: false`, reminders off); G-05/G-06 (`android.blockedPermissions` for READ_MEDIA_*/RECORD_AUDIO, or Owner declaration); B-08 `googleServicesFile` once the Owner supplies it; L-14 App Store id; A-19 comment report (needs a Platform kind, routed via P-track); E-07 DSA fill UI (Dashboard) + E-08 Mobile identity block; G-24 itemised deleted/kept list (S-PW-R3); A-25 retention sentence once the lawyer words it; L-20 checkout terms text.
- **S-OPS-2 / Owner:** L-01, L-02, L-04…L-08, L-19, L-21; D-07; A-16, A-21, A-27, A-28, A-29; G-04, G-08…G-21, G-25…G-27, G-29, G-30; E-06 (P9 acceptance → Packet C); all §6 OWNER rows incl. S-17 trader status; B-02, B-06, B-07, B-09, B-11; Firebase project + FCM V1 key; review user created in PC-OPS-6; seeded launch-city events (B2-8).
- **LAWYER:** L-03, L-09…L-12; D-09; A-25; E-09…E-13; final wording of all 16 drafts (incl. the processor additions D-06/D-08 and E-01's § 312g text); confirm § 25 TDDDG reading for Web and Mobile (E-04/E-05).

### Owner questions

- **OQ-SRP-1**: The brief's repo paths (`C:\dev\spw-web`, `C:\dev\d12-mobile`, `C:\dev\p9-platform`) don't exist. The worktrees with the named HEADs are under `C:\dev\joinfolk-worktrees\`. Confirm this is the intended source for STORE-READY briefs.
- **OQ-SRP-2**: The brief assumes OTP login. The app uses e-mail+password with an e-mail-verified sign-up. Confirm the review plan in A-27 / D-REVIEW-ACCOUNT-1 (pre-verified production user, password in ASC/Play only).
- **OQ-SRP-3**: Mobile uses `support@join-folk.com` and Web uses `destek@join-folk.com` (L-19). Which mailbox is the published contact, the deletion-request inbox and the review-contact inbox?
- **OQ-SRP-4**: Age rating: by content the questionnaire most likely gives 13+, and the service minimum is 16. Should the rating be 16+ (if ASC allows a higher rating) or 18+ (if nightlife/alcohol references count as frequent)?
- **OQ-SRP-5**: `supportsTablet: true` means iPad screenshots are required and the iPad UI is reviewed. Keep it, or ship iPhone-only for v1.0?
- **OQ-SRP-6**: Apple 1.2 asks for a way to filter objectionable material. Is report + local hide + Ops moderation enough for submission, or should the Platform add a pre-post text filter before launch?
- **OQ-SRP-7**: Comments can't be reported. Add a `comment` target kind (Platform + Mobile) before submission, or launch without it and accept the review risk?
- **OQ-SRP-8**: Should Mobile in-app legal be links to the Web legal pages (single source, 4 languages) or in-app rendering of the same markdown?
- **OQ-SRP-9**: Android broad media read: block READ_MEDIA_IMAGES/VIDEO/AUDIO (saving does not need read), or file the Play Photo & Video declaration?
- **OQ-SRP-10**: Disable the microphone / RECORD_AUDIO declarations (no recording feature) and the reminders string?
- **OQ-SRP-11**: Which provider sends Supabase Auth e-mails (D-07)? Should Resend and Expo Updates be added to the processor list (lawyer)?
- **OQ-SRP-12**: DSA trader identity: who builds the fill UI (S-PW-R3 Dashboard) and the Mobile display (D-13), and is it a submission gate or a Packet C + 1 item?
- **OQ-SRP-13**: Will paid ticketing be on or off at review (A3 case a or b)? This changes the review notes and the Data safety purchase answer.
- **OQ-SRP-14**: Play deletion page: add the itemised deleted/kept list before submission (S-PW-R3), or rely on the privacy policy (Play's minimum)?
- **OQ-SRP-15**: Location purpose string: name all uses (city-wall memories, nearby events/distance, event check) and localise to 4 languages? Confirm the wording owner (D-13 vs STORE-READY).
- **OQ-SRP-16**: The feed/discover RPCs receive `p_user_lat/lng`. Does the server store them (collected + retained) or use them ephemerally? This decides the Data safety and privacy-label answer.
- **OQ-SRP-17**: Organizers see buyer data for admission. Is that "shared" (to a third party) or a user-initiated transfer for Data safety (G-15)?

PRODUCTION NOT_APPLIED for migrations 121–205.
