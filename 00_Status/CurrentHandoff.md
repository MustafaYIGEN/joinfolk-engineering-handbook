# Current Handoff — JoinFolk V1 Technical Release Candidate

## CURRENT_CANONICAL_STATE

TECHNICAL_LOCAL_V1_CODE_COMPLETE=PASS. All 110 V1-required surfaces are locally complete: 110 complete, 0 incomplete, 0 missing, with 0 local implementation blockers. Consolidated Dashboard, public Web, Mobile, Platform, migration-security, and critical-regression validation pass. This does not assert public-launch, production, or legal acceptance.

TECHNICAL_RC_STATE=JOINFOLK_V1_TECHNICAL_RC_READY_LEGAL_AND_PRODUCTION_RELEASE_HOLD. The release-candidate manifest is C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\release-candidate-manifest.json.

## CURRENT_CANONICAL_AUTHORITIES

- Web: 1837220563754b9a21d328a95ce682255d75d0d9, tree 5735113440d4e6c013f18544da3a705e2af0863b.
- Mobile: d7fb7d9313375c93cbea5188bdaa993ea14d5ff1, tree 863cc7249fe4f624592bf4219a049ced7d0b8f8a.
- Platform: 7086883ba6cff63389b3d3e598b033fa54c1946a, tree 95e53250c8e94bcb4802a24ec6f8fdf85bc2e6ec.
- Mobile build 24 remains the latest finished production EAS build. Remote auto-increment makes 25 the next deterministic RC build number. No build or upload was performed.

## TECHNICAL_RC_VALIDATION

- Dashboard: 169/169 tests, TypeScript, production build, and artifact verifier PASS.
- Public Web: lint 0 errors / 5 nonblocking warnings; 40-page Next production build PASS.
- Mobile: 135/135 tests, TypeScript, and local Android release export PASS. Commit d7fb7d9 repairs corrupted iOS location permission copy and binds identity/version/deep-link configuration with 3 tests.
- Platform: Venue 26/26, Operations 23/23, notification authority 8/8, media-social authority 80/80, Sessions 9/9, account-deletion 10/10, and legal-acceptance foundation 21/21 PASS.
- The Item11 client test is deliberately not applicable while its exclusion manifest and legal hold remain active. The independent-Mobile memory path is covered by the current Mobile full suite and accepted media authority.

## CURRENT_PENDING_MIGRATIONS

1. 20260902090000_media_social_interaction_authority_v1.sql — A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1.
2. 20260902130000_public_venue_surface_v1.sql — 5A5A54F71B6247AEDD1F4491C8ED816ADB4924F82A5522011EEDFB8236958616.
3. 20260902170000_operations_dashboard_v1.sql — E32E749845D14144B129792BD99E34BE44FA13814208E7A69B1EDD56D9A26B18.
4. 20260902180000_notification_settings_authenticated_authority_v1.sql — 33B3EE453A349A60D9E9A395BE20672FAD4E7E807A929EF5BE7B85C3797F04EB.

The ordered chain passes exact hash, ordering, collision, dependency, static SQL, RLS, and ACL validation. It remains unapplied. Before production apply, capture the live schema/ACL state and approve reviewed compensating migrations; no automatic rollback is inferred.

## LEGAL_RELEASE_HOLD

OPEN: legal entity formation, qualified external legal review, legal content approval, legal document-version acceptance policy, and cookie/SDK consent conclusions remain external owner authorities. Terms, Privacy, account-deletion routes, navigation, and versioned-acceptance storage foundations exist technically; their legal text and activation are not approved. No legal fact or wording was invented.

## PRODUCTION_RELEASE_HOLD

OPEN: no production migration, Web deploy, TestFlight upload, App Store submission, or production write occurred. Thirteen production UAT items and ten manual-device UAT items remain in the RC manifest.

The fresh Supabase Advisor review could not run because this machine has no Supabase CLI or management token. The existing GET-only exporter is ready at C:\dev\joinfolk-evidence\changes\JF-RELEASE-COMPLETION-V1\governance\launch-item-06\item06_lb006_security_advisor_management_api_export_v1.ps1. Historical 2026-08-11 PASS is not represented as current authority. A read-only Cloudflare deployment lookup likewise requires an API token; historical rollback authority remains joinfolk-v1-rc2.2-web-dashboard at e11c5cee44959ce20d900eaa5acf28dc4e8f75bb until current deployment identity is rebound.

## NEXT_OWNER_ACTION

Supply authoritative legal entity/review/content/version decisions and scoped read-only Supabase/Cloudflare access (or fresh exports), then authorize one coordinated production RC sequence: read-only preflight, four ordered migrations, post-apply assertions, Web deploy, Web smoke, one TestFlight build 25, consolidated device/production UAT, final Advisor/legal verification, and launch decision.

## DO_NOT_REPEAT

Do not redo DB replay, Analytics R1-R4, media-social, Public Venue, Session, Operations, notification settings, or the 110-surface closure. Do not edit or reorder the four pending migrations. Do not invent legal facts or approve current placeholder text. Do not apply production migrations, deploy, upload TestFlight, or submit to stores without explicit authorization.

## EVIDENCE_BINDINGS

- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\authority-binding.json
- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\ordered-migration-manifest.json
- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\consolidated-validation.json
- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\regression-uat-matrix.json
- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\legal-release-hold-manifest.json
- C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\release-candidate-manifest.json
