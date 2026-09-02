# JoinFolk V1 Launch Completion Program

## Authority and scope

- Status: Active canonical launch-completion handoff
- Rehydrated: 2026-09-02
- Authority rule: production/native final evidence, immutable evidence, accepted Git, Handbook, source, then inference.
- This document does not authorize production, database, deployment, package, test, build, or product-source mutation.

## Current accepted state

| Authority | State | Binding |
| --- | --- | --- |
| Database replay | CLOSED_ACCEPTED; post-R2 canonical baseline cutover 20260830190000; V3 | PASS |
| Analytics R1 | CLOSED_ACCEPTED | PASS |
| Analytics R2 | CLOSED_ACCEPTED | PASS |
| Analytics R3 | CLOSED_ACCEPTED | PASS |
| Analytics R4 | CLOSED_ACCEPTED; cross-surface authority accepted | PASS |

Analytics R4 canonical Web authority is d72857b333424e75a9e4033181ea421f7eb9ee63 (tree 12e8ddf212fa8f31ea1d5dfa2527c12360b8cf68). Canonical Mobile authority is 45e6a663fb1dfc45c12618387131f09b328108be (tree e8ba4c16ebe357f020bba2d763e00345f318749d). R4 governance closure is 4802e88bf67752211750a715232c7d796c140403 (tree 11a6ba58c0d4abb5e86a3abed64fd8d79cdf6ec8). These authorities must not be silently replaced by their pre-R4 parents.

## Existing Handbook mechanisms

This program reuses 00_Status/StatusIndex.md, 00_Status/EvidenceRegistry.md, 00_Governance/RepositoryTopologyAndSourceOfTruth.md, and the existing V2 truth-map mechanism. It does not create a competing governance hierarchy. 10_Status/CurrentStatus.md is a pre-existing modified draft and was deliberately preserved.

## Initial surface registry

The existing frozen matrix contains 116 surfaces. Current source reconciliation yields 84 EXISTS_COMPLETE, 29 EXISTS_INCOMPLETE, and 3 physically missing candidates. /e/:id now has a real event page; /organizers/:id and /u/:handle exist only as placeholders. The remaining physical gaps are public venue, printable ticket, and printable/shareable reservation pass. Exact per-surface state is in C:\dev\joinfolk-evidence\jf-v1-launch-program-rehydration-v1\surface_registry_initial.json.

## Current product truth

- Event schema/editor: accepted core V1 fields exist on canonical Web and Mobile (title, description, type, audience, temporal fields, location); templates and custom fields remain optional until explicitly promoted.
- Public business and user profiles: routes exist but are incomplete placeholders; prior final UI authority explicitly deferred public profile completion.
- Operations: five guarded dashboard routes exist, but coverage is partial and some actions rely on manual Supabase Studio SQL. A minimum safe operations contract is required before expansion.
- Photo likes/comments: event-gallery behavior is incomplete in current source; no historical runtime authority proves a regression, so the owner report is not promoted to PROVEN_REGRESSED.
- Design system: bounded launch UI was accepted, but Web/Dashboard/Mobile token and component authorities remain fragmented.
- Supabase Advisor: current Security and Performance Advisor state is unknown; stale historical counts are not launch PASS authority.

## Open work and decisions

Every open observation is classified in C:\dev\joinfolk-evidence\jf-v1-launch-program-rehydration-v1\launch_domain_inventory.json. The current aggregate blockers are product-surface decisions, minimum operations scope, Security/Performance Advisor adjudication, final legal authority, missing session/reminder behavioral closure, integrated release candidate, and production UAT.

## Dependency-ordered program

A Governance and Handbook rehydration; B surface/behavior inventory; C V1 product contract and missing-surface decisions; D event schema/editor architecture; E required public surfaces; F operations; G functional behavior; H design system/UI; I repository normalization; J security/privacy/performance/release audit; K release candidate; L production UAT; M launch closure.

## First execution wave

C_V1_PRODUCT_CONTRACT_AND_MISSING_SURFACE_DECISIONS

This is the first real wave because it resolves which missing/incomplete surfaces are V1-required before implementation or broad UI work. It must explicitly decide the three physical gaps, minimum operations scope, event-gallery like/comment behavior, and session/reminder coverage. It must not reopen DB replay or Analytics R1-R4.

## Do not repeat

- Do not redo DB replay, invent V7, or redo Analytics R1-R4.
- Do not treat the manifest-mismatched live V2 ledger as immutable authority; use its still-bound matrices and later final evidence.
- Do not reset, clean, restore, stash, or overwrite dirty working trees.
- Do not deploy, apply migrations, connect to production, or normalize repositories from this document.

## Evidence

Canonical gate evidence: C:\dev\joinfolk-evidence\jf-v1-launch-program-rehydration-v1\final_evidence.json and manifest.json.
## Phase C product contract freeze

Phase C is complete. The canonical product contract is [JoinFolkV1ProductContract.md](JoinFolkV1ProductContract.md), and the full 116-surface successor registry is bound in `C:\dev\joinfolk-evidence\jf-v1-product-contract-decisions-v1\surface_registry_v1_frozen.json`.

The public venue page is V1-required. Printable ticket and reservation-pass documents, anonymous public organizer/user profiles, reminders, and the Ops media editorial CMS are explicitly post-launch. Operations has a 20-capability minimum read model plus only one audited explicit write (host identity transfer). Media likes/comments and configured event sessions are V1-required. Event Schema Phase D is minimal contract freeze only.

The next implementation wave is `G_MEDIA_SOCIAL_INTERACTION_AUTHORITY_REMEDIATION`; it precedes public-venue completion because visible broken user behavior outranks hidden future features.

## Phase G media-social interaction remediation

Phase G is locally accepted. The visible Mobile event-gallery like/comment path was broken by two coupled defects: the post-R2 V3 baseline denied `authenticated` EXECUTE on RPCs the authenticated client calls, and the event-gallery viewer suppressed or hard-coded social state. The canonical remediation is Mobile commit `9e487b7bea6bc71cc8f251bd486f45bb8b9229a0` (tree `26a8cdce33d7ea64669fa7da540490eebce4f96c`) plus Platform authority commits `bdbd668dd8c519432e460f37f6494203fc42b2c8` and `03190e2e8f911c9265cc863734c6480f453ce4a8` (final tree `a9d180c58e31f56d9708e1cd021b3ab89d9cd1f5`).

The prepared migration is `supabase/migrations/20260902090000_media_social_interaction_authority_v1.sql` (SHA256 `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1`). It grants only the seven exact client RPC signatures to `authenticated` and `service_role`, keeps anon/PUBLIC denied, preserves internal actor/visibility checks, safe `search_path`, and RLS assertions. It has not been applied to production.

Local acceptance: 46/46 Mobile media-social contract tests PASS; Mobile TypeScript PASS; changed-file ESLint has zero errors; Android Expo export PASS; Platform/Mobile authority validator 80/80 PASS. Media like/comment implementation is `FIXED_AUTOMATED_ACCEPTANCE_MANUAL_UAT_PENDING`; both launch blockers are `REMEDIATED_PENDING_PRODUCTION_UAT`, not production-closed.

The next wave is `D_MINIMAL_EVENT_CONTRACT_FREEZE`. It is a bounded no-expansion contract freeze that unlocks both public-venue and configured-session work; it must not become an Event Schema redesign.

## Phase D minimal Event / Session / Venue contract freeze

Phase D is accepted as a contract-only gate. Event remains the parent lifecycle, visibility, ticket-product and check-in authority. Sessions are optional first-class `event_sessions_v1` children constrained to the parent time envelope; configured sessions become a required purchase dimension but do not create session-scoped ticket products or check-in lifecycle. Venue is a first-class host-owned entity identified publicly by UUID at `/venue/:id`; free-text Event location and events without a canonical venue remain supported.

No application source, baseline, migration or production state changed. The existing anonymous venue RPCs return `host_id`, so Wave E must introduce the narrow privacy-safe active-venue/upcoming-public-event projection instead of directly exposing those payloads. Event editor client duplication remains post-launch maintainability debt.

The full 116-record successor Surface Registry is `C:\dev\joinfolk-evidence\jf-v1-d-minimal-event-contract-freeze-v1\surface_registry_v1_frozen_phase_d.json`. The next execution wave is `E_V1_SCOPE_BOUNDARY_AND_PUBLIC_VENUE`; configured-session behavioral closure follows independently.

## Phase E bounded public Venue implementation

Phase E is locally accepted. `/venue/:id` is now a complete anonymous Web destination on Web commit `2d7012a133764bca51c843312b3948132e01db37`; the privacy-safe projection is prepared on Platform commit `10b96722a7246b25898142e54355deba28257f62`. Both descend directly from the frozen Phase-D authorities, and Platform preserves the Phase-G media-social migration byte-for-byte.

The new `get_public_venue_surface_v1(uuid)` migration exposes only the frozen public allowlist and eligible linked Events. PUBLIC execute stays revoked; anon/authenticated authority is explicit; source-table RLS remains enabled. Web implements loading, ready, empty-events, unavailable and error states, canonical Event links, client metadata and deployed-root Pages Function metadata/SSR fallback.

Local authority: Platform tests 26/26, Web tests 21/21, TypeScript and build PASS, public Event regression 4/4 and R4 analytics regression 12/12. No production migration, write or deploy occurred. The Phase-E migration and Phase-G migration remain prepared/unapplied.

The physically missing V1-required surface count is now zero. Six governed blockers remain. The next wave is `G_SESSION_BEHAVIORAL_CLOSURE`; broad UI, Operations and release work remain dependency-later.

## Local Release Completion Train â€” Session checkpoint

`G_SESSION_BEHAVIORAL_CLOSURE` is locally accepted. The exact historically accepted Session Platform authority is merged into the current G+E Platform train at `fb5debb2dd88db054668dcb4b3d6a70e56cf4030`. Mobile commit `9cbf1f13cf92420afaff733ec10094f82befcf82` closes the device-canary localization, locale-date, responsive layout and selection-protocol defects without changing frozen Session semantics.

Automated acceptance includes 9 Platform Session authority tests, 8 focused Mobile Session tests, 130 Mobile Node regressions, 29 Deno regressions, Mobile TypeScript, changed-file lint and an Android export. Manual device/production UAT remains pending. The train continues directly to `F_OPERATIONS_DASHBOARD_V1`.
## Local Release Completion Train - Operations checkpoint

`F_OPERATIONS_DASHBOARD_V1` is locally accepted. The Platform train is `fdb01229a8dfd6ead69f1e174b956c20b3a56fda` (tree `f52e6364f438a8a2b3136d680726c12d35287fbe`); the Web train is `7efc883a24ba222bd46cccd0f184be95e3372c86` (tree `22f220ecaaa2cc248f98ea3233b69ac11497c6f8`).

The V1 Operations product now exposes a purpose-built, privacy-minimized 19-capability read authority and UUID-scoped bounded lookups, plus only the frozen audited host-transfer write. Manual SQL, tier mutation, event override, and media editorial routes are not V1 product routes. PUBLIC/anon Operations execute remains denied; the browser has no service-role dependency.

Acceptance: Platform Operations 23/23, Venue regression 26/26, Session regression 9/9, Web Operations 25/25, all Web contracts 169/169, TypeScript PASS, production build and artifact verifier PASS. Migration `20260902170000_operations_dashboard_v1.sql` is prepared after the G and E migrations and remains unapplied. The train continues to `H_EXISTING_INCOMPLETE_SURFACE_AND_UI_FINALIZATION`.

## Local Release Completion Train - functional and security checkpoint

The train has completed Session, minimum Operations, notification-settings authority repair, and deterministic reconciliation of all 27 formerly incomplete required-surface records. The successor registry contains 116 surfaces: 110 V1-required complete, 0 required incomplete, and 0 required missing. Production/device UAT remains separate.

Current integrated authorities are Platform `7086883ba6cff63389b3d3e598b033fa54c1946a`, Web `1837220563754b9a21d328a95ce682255d75d0d9`, and Mobile `4ebafee95c2a2137a707b0fc1a810bd765039eb1`. Public Web and Dashboard production dependency audits are zero after bounded non-major security updates; their canonical builds pass. Mobile Expo/React Native transitive toolchain advisories remain bound for RC SDK review and are not represented as a proven application-runtime exploit.

That local-train checkpoint stopped under canonical Item11: the legal entity was not yet formed and external legal review was pending. No source inference can supply operator identity, approved legal text, or document versions. The successor technical-RC checkpoint below separates technical code-complete status from legal/public-launch readiness; production migration, deploy, TestFlight and launch actions remain unauthorized.
## Technical Release Candidate preparation checkpoint

Technical implementation is complete independently of the external legal hold: 110/110 required surfaces are locally complete with zero local implementation blockers. Consolidated Dashboard, public Web, Mobile, Platform, migration-chain, and critical-regression validation pass. Mobile authority d7fb7d9313375c93cbea5188bdaa993ea14d5ff1 additionally repairs corrupted native permission copy and binds release configuration.

The technical state is JOINFOLK_V1_TECHNICAL_RC_READY_LEGAL_AND_PRODUCTION_RELEASE_HOLD, not public-launch ready. The four prepared migrations remain ordered, hash-bound, security-validated, and unapplied. The next iOS RC is build 25 from remote EAS auto-increment authority; no build/upload occurred. Fresh Advisor and Cloudflare deployment identity checks require scoped read-only owner credentials.

The legal hold remains open for entity formation, external review, content/version approval, and consent conclusions. Existing legal routes, links, account-deletion surface, and acceptance-storage foundation do not constitute legal approval. The coordinated future sequence is C:\dev\joinfolk-evidence\jf-v1-technical-rc-preparation-v1\release-sequence-plan.json.
## Owner-intended V1 product completion checkpoint

The previous narrow Technical RC is superseded for product-completeness scope only; all accepted technical work remains preserved. Owner-required central Event Schema, Templates, Custom Fields, Dashboard Event Editor finalization, public organizer/user identity and unified UI authority are now locally accepted.

Corrected registry: 119 total surfaces; 115 owner-required complete; 0 required incomplete; 0 required missing; 4 post-launch. The previous 110/110 count must not be used as final owner-product authority.

Integrated authorities are Web e882a6d9763748ba08ab49a1a4308875b41cc125, Mobile 4ad99f40a6fe087617ad64f77f78b6df31c40f37, Platform 5c219f846b090655f51e54e8ad23aef58abd252e. The pending production chain now contains six ordered migrations, adding the Event-definition and public-identity authorities after the four preserved accepted migrations.

Local acceptance passes: Dashboard 182 tests/typecheck/build/artifact; Mobile 143 tests/typecheck/Android export; Platform 18 owner-authority tests and public Web lint/build. LOCAL_IMPLEMENTATION_BLOCKER_COUNT=0. Legal and production holds remain open. Next: prepare a new consolidated Technical RC; do not deploy, apply migrations or upload TestFlight without explicit authorization.

## Release filesystem authority normalization checkpoint

Owner product completion remains accepted. The deterministic release authorities are Web 2629b51e36329cc92d1a423d2e853a1f7e6397c2, Mobile 4ad99f40a6fe087617ad64f77f78b6df31c40f37, and Platform fe5b59c1d2f58d2fb3706a1e9ca1b2dfd520d09a. Two historical-worktree test pins were replaced by explicit release-root environment bindings; product source semantics did not change.

All 48 registered worktrees were classified: four required, 35 historical retained, and nine dirty unresolved retained. No worktree met every safe-removal condition. Five loose Event Schema intermediate files were proven integrated or superseded and removed; no canonical build/test depends on loose user-profile source.

The six pending migrations remain ordered, hash-bound, and unapplied. Post-normalization Dashboard, Mobile, Platform, and public-Web validation passes. Next: PREPARE_NEW_JOINFOLK_V1_RELEASE_CANDIDATE.
<!-- JF_V1_NEW_RC_V2_FREEZE -->
## New owner-complete Release Candidate V2 freeze

`JOINFOLK_V1_RC_V2_20260903` is locally frozen and ready for production authorization. Owner-product completeness remains 115/115, filesystem authority remains deterministic, and final integrated validation passes on Web `2629b51e36329cc92d1a423d2e853a1f7e6397c2`, Mobile `e3cfc23cfb76abe94c8a96937b8af3625149e644`, and Platform `8befe24301558f5e7685d3b7a222c8a41cf1dd5e`.

The six-migration chain is exact, collision-free, security validated, and unapplied. App version is 1.0.0; read-only EAS authority confirms finished build 24 remains latest and build 25 is the recommended single RC build. All 30 critical journey categories have automated PASS authority; manual device and production UAT remain pending.

The final freeze repaired only two reproduced integration blockers: environment-bound technical signup legal-version metadata in canonical Mobile, and Platform cross-repository tests that now bind the independent Mobile release root. Legal content was neither invented nor approved.

Legal and production holds remain open. A fresh production Advisor/RLS export is a pre-production owner check. No production database apply, Web deployment, TestFlight upload, App Store submission, or production UAT occurred. The next action is `AUTHORIZE_JOINFOLK_V1_PRODUCTION_RELEASE_CANDIDATE_SEQUENCE`; execution details and rollback authority are in `C:\dev\joinfolk-evidence\jf-v1-new-release-candidate-preparation-v2`.
