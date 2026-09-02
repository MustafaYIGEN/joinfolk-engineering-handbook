# Current Handoff - JoinFolk V1 New Release Candidate V2

## CURRENT_CANONICAL_STATE

OWNER_PRODUCT_COMPLETE=PASS. FILESYSTEM_NORMALIZATION=PASS. NEW_RC_STATE=JOINFOLK_V1_NEW_RELEASE_CANDIDATE_READY_FOR_PRODUCTION_AUTHORIZATION. The corrected owner registry remains 119 total / 115 owner-required complete / 0 incomplete / 0 missing. Product implementation and filesystem cleanup are frozen.

## RELEASE_CANDIDATE

- RC ID: `JOINFOLK_V1_RC_V2_20260903`.
- Web/Dashboard: `C:\dev\joinfolk-worktrees\e-public-venue-web-v1`, commit `2629b51e36329cc92d1a423d2e853a1f7e6397c2`, tree `bedcce89e453b021089100399e277892b5721a8f`.
- Mobile: `C:\dev\joinfolk-worktrees\g-media-social-mobile-v1`, commit `e3cfc23cfb76abe94c8a96937b8af3625149e644`, tree `75d8b570bbabb3c0637637407697cbfec6a0794c`.
- Platform/public Web/migrations: `C:\dev\joinfolk-worktrees\e-public-venue-platform-v1`, commit `8befe24301558f5e7685d3b7a222c8a41cf1dd5e`, tree `25bcfeef733eb4f5900535fe925ec2a3f9d173c0`.
- Handbook: this release-freeze checkpoint commit.
- Immutable RC manifest: `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\release_candidate_manifest.json`.

Final validation exposed two integration defects and no product regression. Mobile was missing the accepted technical, environment-bound signup legal-version metadata wiring. Platform legal checks still assumed Mobile lived beneath the Platform filesystem. The RC includes only the two Mobile technical wiring files and two Platform test-authority repairs. No legal wording, approval, feature, surface, schema expansion, or production state changed.

## LOCAL_RELEASE_VALIDATION

- Dashboard: 179/179 tests, TypeScript, production build, route/configuration checks, and artifact verification PASS.
- Mobile: 143/143 tests, TypeScript, release-configuration checks, and Windows Android release export PASS. iOS/TestFlight device UAT was not claimed.
- Platform: 79/79 integrated Node checks, 80/80 media-social authority assertions, 75/75 Deno authority tests, public-Web lint with 0 errors, and a 40-page production build PASS.
- Critical journeys: all 30 required journey categories have automated PASS authority. Twelve consolidated manual-device checks and fourteen production-UAT groups remain planned.
- Active external and nonportable release dependencies remain zero.

## MOBILE_RELEASE_AUTHORITY

App version is `1.0.0`; canonical source build number is `24`. Read-only EAS history on 2026-09-03 confirms build 24 is the latest recorded iOS build. Recommended RC build number is `25`; no upload or submission occurred.

## PENDING_MIGRATIONS

1. `20260902090000_media_social_interaction_authority_v1.sql` — `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1`
2. `20260902130000_public_venue_surface_v1.sql` — `5A5A54F71B6247AEDD1F4491C8ED816ADB4924F82A5522011EEDFB8236958616`
3. `20260902170000_operations_dashboard_v1.sql` — `E32E749845D14144B129792BD99E34BE44FA13814208E7A69B1EDD56D9A26B18`
4. `20260902180000_notification_settings_authenticated_authority_v1.sql` — `33B3EE453A349A60D9E9A395BE20672FAD4E7E807A929EF5BE7B85C3797F04EB`
5. `20260902210000_event_definition_system_v1.sql` — `A9D26274A4EB2F67C10E6ED37D2EBD10A3C2DE518CE4CF1773272037AD80855C`
6. `20260902220000_public_identity_surface_v1.sql` — `6BFB4C94CFE8DD8BAADA5E3BBE231B44BA41F40423B73E77A94635D5CEE1B0C7`

The ordered chain is tracked, complete, collision-free, dependency/security validated, and unapplied to production.

## RELEASE_HOLDS

- LEGAL_RELEASE_HOLD=OPEN: legal entity authority, external legal review, content/version approval, legal-document acceptance policy, and cookie/SDK consent conclusion remain external owner matters.
- PRODUCTION_RELEASE_HOLD=OPEN: no production migration, deploy, TestFlight upload, App Store submission, or production UAT occurred.
- SUPABASE_ADVISOR_PRE_PRODUCTION_STATE=PRE_PRODUCTION_OWNER_CHECK_REQUIRED. Current production Advisor/RLS metadata was not available without a scoped owner credential/export; local release security validation passes.

## RELEASE_AND_ROLLBACK_AUTHORITY

The exact future sequence and UAT groups are bound in the RC evidence. Source rollback uses the immediate accepted parents; Web deployment rollback must select the last known-good Cloudflare deployment during production preflight; Mobile rollback uses finished TestFlight build 24; database recovery requires a pre-apply schema/ACL snapshot and reviewed compensating action, not assumed down migrations.

## NEXT_EXACT_ACTION

`AUTHORIZE_JOINFOLK_V1_PRODUCTION_RELEASE_CANDIDATE_SEQUENCE` only after the owner resolves or explicitly sequences the legal hold and supplies the pre-production read-only Advisor authority. The authorized future sequence must stop independently at every production write/deploy/TestFlight boundary.

## DO_NOT_REPEAT

Do not add product features, surfaces, schema/template/custom-field scope, UI redesign, or filesystem cleanup. Do not fall back to pre-RC source commits. Do not edit or renumber the six migrations. Do not infer legal approval. Do not claim production or iOS device acceptance from local Windows validation.

## EVIDENCE_BINDINGS

- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\release_candidate_manifest.json`
- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\migration_manifest.json`
- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\critical_journey_matrix.json`
- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\production_uat_plan.json`
- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\rollback_plan.json`
- `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2\final_evidence.json`
