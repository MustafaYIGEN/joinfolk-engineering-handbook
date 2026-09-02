# Current Handoff - JoinFolk V1 Owner Product Completion

## CURRENT_CANONICAL_STATE

OWNER_INTENDED_LOCAL_PRODUCT_COMPLETE=PASS. The former narrow technical RC is superseded because its 116-surface registry omitted owner-required public identity and Event-definition workflows. The corrected registry contains 119 surfaces: 115 owner-required and locally complete, 0 owner-required incomplete, 0 owner-required missing, and 4 explicit post-launch items.

This is local product acceptance only. LEGAL_RELEASE_HOLD=OPEN and PRODUCTION_RELEASE_HOLD=OPEN. No production migration, Web deployment, TestFlight upload, App Store submission, or production write occurred.

## CLOSED_SINCE_PREVIOUS_CHECKPOINT

- Central Event Schema joinfolk.event-schema.v1 is the single semantic authority for System, Template, Custom, Internal and Derived fields.
- Versioned Templates initialize the canonical Event definition and preserve authored values.
- Bounded Custom Fields persist through owner-scoped definitions/values and exact RPC/RLS authority.
- Dashboard create and /events/:id/edit use one progressive schema-driven editor with draft, publish, recovery, Session, Venue/free-text location and Pro managed-video behavior.
- Mobile binds the same schema identity, bounded event types, definition persistence and validation semantics.
- /organizers/:id and /u/:handle are complete privacy-minimized public identity destinations rather than placeholders.
- One exact Universal Design System token artifact is bound across public Web, Dashboard and Mobile; Dashboard navigation, hierarchy, responsive behavior and state/accessibility patterns are normalized.

## CURRENT_REPO_AUTHORITIES

- Web/Dashboard: e882a6d9763748ba08ab49a1a4308875b41cc125, tree c449352f5db04f32a2736dd7eddb3643fe54fdc4.
- Mobile: 4ad99f40a6fe087617ad64f77f78b6df31c40f37, tree fd15972a1ede81e4565f629d50109766a9bcdfba.
- Platform/public Web: 5c219f846b090655f51e54e8ad23aef58abd252e, tree 3567756ce1eb2e10c7fc7a74d0cc1a0f5382c12e.
- Corrected owner Surface Registry: C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\owner_product_surface_registry.json, SHA256 0CD32AF032EDC938E12D8BC907D65246C21A6E0695E4A4500FFC36116D955755.

## LOCAL_ACCEPTANCE

- Dashboard: 182/182 tests, TypeScript, production build and artifact verifier PASS.
- Mobile: 143/143 tests, TypeScript and local Android release export PASS.
- Platform/public Web: 18/18 owner authority tests, lint with 0 errors (5 pre-existing warnings), and 40-page Next production build PASS.
- Event Schema, Templates, Custom Fields, Dashboard editor, Web/Mobile semantic parity, public identity privacy boundary and unified token authority PASS.
- LOCAL_IMPLEMENTATION_BLOCKER_COUNT=0.

## CURRENT_PENDING_MIGRATIONS

The deterministic six-file chain is prepared and unapplied:

1. 20260902090000_media_social_interaction_authority_v1.sql
2. 20260902130000_public_venue_surface_v1.sql
3. 20260902170000_operations_dashboard_v1.sql
4. 20260902180000_notification_settings_authenticated_authority_v1.sql
5. 20260902210000_event_definition_system_v1.sql
6. 20260902220000_public_identity_surface_v1.sql

Exact hashes are in C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\pending_migration_manifest.json.

## OPEN_ITEMS_AND_HOLDS

- LEGAL_RELEASE_HOLD remains open: entity formation, qualified legal review, approved legal content/version policy and consent conclusions require external authority.
- PRODUCTION_RELEASE_HOLD remains open: six migrations, Web deployment, one consolidated Mobile RC/TestFlight build, production/device UAT and fresh Advisor review remain unauthorized/unperformed.
- Public Business Profile beyond bounded organizer/Venue identity, printable ticket, printable reservation pass and reminders remain explicit post-launch scope.

## NEXT_EXACT_ACTION

Prepare a new consolidated JoinFolk V1 technical Release Candidate from the three owner-complete authorities. Rebind the six-migration chain, consolidated builds, rollback authorities and production/manual UAT checklist. Stop before production apply, deployment or TestFlight upload unless separately authorized.

## DO_NOT_REPEAT

Do not revert to the superseded 110/110 narrow registry. Do not reopen accepted DB replay, Analytics R1-R4, media-social, Venue, Session, Operations or notification remediation without regression evidence. Do not fork client-specific Event semantics, build a second template/custom-field model, edit accepted migrations, invent legal facts, apply production migrations, deploy, or upload TestFlight from this handoff.

## EVIDENCE_BINDINGS

- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\authority_binding.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\owner_product_surface_registry.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\event_system_acceptance.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\ui_system_acceptance.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\validation_summary.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\pending_migration_manifest.json
- C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\final_evidence.json
