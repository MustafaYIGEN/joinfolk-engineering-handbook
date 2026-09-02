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
