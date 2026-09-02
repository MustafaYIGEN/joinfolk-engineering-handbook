# Current Handoff - JoinFolk V1 Local Release Completion Train

## CURRENT_CANONICAL_STATE

The continuous local train completed Session, minimum Operations, notification-settings authority, required-surface reconciliation, and Web production dependency hardening. All 110 V1-required registry surfaces now have a bound local implementation authority: 110 `EXISTS_COMPLETE`, 0 `EXISTS_INCOMPLETE`, 0 `MISSING_REQUIRED`. This is local/source acceptance only; production and device UAT are not inferred.

The train is stopped at an explicit external-authority boundary. Canonical Item11 states `LEGAL_ENTITY_STATUS=NOT_YET_FORMED` and `ACTUAL_LEGAL_ENTITY_FORMATION_AND_EXTERNAL_LEGAL_REVIEW_PENDING`. Final Terms, Privacy, imprint/company disclosures, cookie/SDK notice, legal document versions, and operator facts must not be invented.

## CLOSED_SINCE_PREVIOUS_CHECKPOINT

- Notification Settings now use exact actor-bound authenticated RPC authority. Platform migration `20260902180000_notification_settings_authenticated_authority_v1.sql` has SHA256 `33B3EE453A349A60D9E9A395BE20672FAD4E7E807A929EF5BE7B85C3797F04EB`; it remains unapplied to production.
- Platform notification authority tests 8/8, Mobile notification contract tests 2/2, Mobile full Node suite 132/132, Mobile TypeScript, and changed-file lint pass.
- The 27 conservatively labeled incomplete surfaces were source-traced against accepted behavior evidence and current integrated validation. The successor registry is `C:\dev\joinfolk-evidence\jf-v1-local-release-completion-train-v1\surface_registry_v1_local_release_train.json` (SHA256 `F96BF022D045CDDAFAA53655B4936AC2B7423ACBAF99387C77387A6E21940335`).
- Platform public Web is on Next 16.3.4 and Dashboard is on React Router 7.18.2 / Supabase JS 2.109.0. Both production dependency audits report zero vulnerabilities. Public Web lint and 40-page production build pass; Dashboard 169/169 tests, TypeScript, production build, and artifact verifier pass.

## OPEN_ITEMS

- External legal entity formation and qualified legal review under canonical Item11. This is the active stop condition and is not a source-code task.
- Fresh current Supabase Advisor export/adjudication in the approved production-readonly release sequence. The last bound Advisor acceptance is historical (2026-08-11); current authority remains unknown.
- Mobile Expo/React Native toolchain review at RC: Yarn reports 31 unique transitive advisories, primarily Expo CLI/Metro/dev-client/build paths. No shipped JoinFolk runtime exploit was proven; do not silently classify them as fixed or production-safe without the RC toolchain decision.
- Apply the ordered four-migration chain, deploy Web, create one TestFlight RC, and execute consolidated production/device UAT only after explicit release authorization and the legal boundary is cleared.

## CURRENT_BLOCKERS

`STOP_5_PRODUCT_DECISION_NOT_COVERED_BY_FROZEN_CONTRACT_AND_STOP_7_EXTERNAL_LEGAL_OWNER_AUTHORITY_REQUIRED`

Exact blocker: `ACTUAL_LEGAL_ENTITY_FORMATION_AND_EXTERNAL_LEGAL_REVIEW_PENDING`.

Local product implementation has no known open launch-blocking gap. `LOCAL_V1_CODE_COMPLETE` is not declared because final legal/privacy release authority, current Advisor evidence, and RC-level manual/production acceptance are not complete.

## CURRENT_REPO_AUTHORITIES

- Platform: `7086883ba6cff63389b3d3e598b033fa54c1946a`, tree `95e53250c8e94bcb4802a24ec6f8fdf85bc2e6ec`.
- Web: `1837220563754b9a21d328a95ce682255d75d0d9`, tree `5735113440d4e6c013f18544da3a705e2af0863b`.
- Mobile: `4ebafee95c2a2137a707b0fc1a810bd765039eb1`, tree `baab3ba4d09565e31d4c3648ab5c6a7bdb093492`.

## CURRENT_PENDING_MIGRATIONS

1. `20260902090000_media_social_interaction_authority_v1.sql` - `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1`.
2. `20260902130000_public_venue_surface_v1.sql` - `5A5A54F71B6247AEDD1F4491C8ED816ADB4924F82A5522011EEDFB8236958616`.
3. `20260902170000_operations_dashboard_v1.sql` - `E32E749845D14144B129792BD99E34BE44FA13814208E7A69B1EDD56D9A26B18`.
4. `20260902180000_notification_settings_authenticated_authority_v1.sql` - `33B3EE453A349A60D9E9A395BE20672FAD4E7E807A929EF5BE7B85C3797F04EB`.

All are locally prepared, ordered, and unapplied to production.

## NEXT_EXACT_ACTION

Provide authoritative formation evidence and complete qualified external legal review under `10_Status/Item11LegalPagesTermsPrivacyRefundPolicy.md`. Then authorize the bounded legal-surface completion and one integrated Release Candidate production sequence, including fresh Advisor evidence, migration apply, Web deploy, one TestFlight build, and consolidated UAT.

## CURRENT_DIRTY_STATE_WARNINGS

Preserve original dirty repositories and unrelated Handbook `10_Status` changes. Do not reset, clean, restore, stash, delete, or absorb them. Active train worktrees are clean except ignored generated dependencies/build outputs.

## DO_NOT_REPEAT

Do not redo DB replay, Analytics R1-R4, media-social remediation, Public Venue, Session, minimum Operations, or the 27-record surface trace. Do not invent entity facts or legal copy. Do not mass-revoke/grant RPCs to chase Advisor counts. Do not run broad automatic dependency fixes. Do not apply migrations, deploy, or publish TestFlight without the next explicit authorization.

## EVIDENCE_BINDINGS

- `C:\dev\joinfolk-evidence\jf-v1-local-release-completion-train-v1\checkpoint-01-session.json` - `DF9D710BA5465C5F0E8E488C431ABBC1E7498B6D09F49B153838F9BC02D153D5`.
- `C:\dev\joinfolk-evidence\jf-v1-local-release-completion-train-v1\checkpoint-02-operations.json` - `16D776A22560FF2CADA246D5370435DF3516D4CA390B0811013ACBBBD32B4700`.
- `C:\dev\joinfolk-evidence\jf-v1-local-release-completion-train-v1\checkpoint-03-surface-functional-closure.json` - `BC1D76A6EC821947B9C4537A1E98DB328E61119C6ADD680980BB11A2DD31CCAA`.
- `C:\dev\joinfolk-evidence\jf-v1-local-release-completion-train-v1\checkpoint-04-security-privacy-release-stop.json` - `9499378753EA5392DF233883BB563C1A0DF1CDC5647C78742D1B9A80677D7E0E`.