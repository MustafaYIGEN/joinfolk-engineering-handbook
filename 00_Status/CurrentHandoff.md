# Current Handoff - JoinFolk V1 Launch Completion

## WHERE_ARE_WE

Phase E public Venue implementation is locally accepted. The only physically missing V1 entity destination, `/venue/:id`, now exists in canonical Web source with anonymous loading, ready, empty-events, unavailable and error behavior, plus crawler-visible metadata. A new Platform migration prepares the bounded anonymous read projection; no production migration or deploy occurred.

## WHAT_IS_CLOSED

- Database replay and Analytics R1-R4 remain `CLOSED_ACCEPTED`; do not reopen them.
- Phase C product and Phase D Event / Session / Venue contracts remain frozen.
- `SURF-MISSING-001` is `EXISTS_COMPLETE` under local automated acceptance; the V1-required physically missing surface count is now zero.
- Public Venue data is allowlisted and active-only. It includes Venue identity/location/media/active offerings and upcoming published/live linked Events. It excludes owner IDs, contacts, reservation data, internal configuration, audit/security data and private/ineligible Events.
- The canonical Venue URL remains `https://join-folk.com/venue/{uuid}`. Active pages are indexable; invalid, unknown, inactive and archived Venues share a non-leaking noindex unavailable state.

## CANONICAL SOURCE AUTHORITIES

- Web: `2d7012a133764bca51c843312b3948132e01db37`, tree `3d5608ee590190c9168b6311bbf05c6e49c0166e`, parent `d72857b333424e75a9e4033181ea421f7eb9ee63`.
- Platform: `10b96722a7246b25898142e54355deba28257f62`, tree `0f43152a2ddc0f10e17809fd7b1e90dd94cbf77d`, parent `03190e2e8f911c9265cc863734c6480f453ce4a8`.
- Mobile remains `9e487b7bea6bc71cc8f251bd486f45bb8b9229a0`, tree `26a8cdce33d7ea64669fa7da540490eebce4f96c`.
- Phase-E migration: `supabase/migrations/20260902130000_public_venue_surface_v1.sql`, SHA256 `5A5A54F71B6247AEDD1F4491C8ED816ADB4924F82A5522011EEDFB8236958616`; prepared locally and not applied to production.
- Phase-G migration remains byte-identical at SHA256 `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1` and unapplied to production.

## LOCAL ACCEPTANCE

- Platform public-Venue authority tests: 26/26 PASS.
- Web public-Venue route/data/privacy/state/SEO tests: 21/21 PASS.
- Web TypeScript: PASS. Web production build: PASS.
- Neighboring public Event contract: 4/4 PASS. Accepted R4 analytics contract: 12/12 PASS.
- SEO is implemented through the deployed `web/functions/venue/[id].js` Pages Function plus client-navigation metadata; production deployment and production UAT remain pending.

## LAUNCH BLOCKER STATE

Six governed blockers remain. The public Venue implementation blocker is closed locally. Configured Session closure and minimum Operations remain implementation blockers; integrated release candidate and production UAT remain release blockers. Photo Like and Comment remain `REMEDIATED_PENDING_PRODUCTION_UAT`. Broad Supabase Advisor and final legal authority remain carried to their governed later phases.

## NEXT_EXACT_ACTION

Execute `G_SESSION_BEHAVIORAL_CLOSURE`.

Prove the already-frozen first-class Session model end-to-end: Dashboard authoring, Event Detail embedding, buyer selection, session-aware purchase authority, ACL/capacity behavior and Event-scoped check-in compatibility. Do not add Session-scoped ticket inventories, Session check-in lifecycle, reminders or a standalone public Session page.

## CURRENT DIRTY STATE WARNINGS

Preserve all original dirty repositories and worktrees. Do not reset, clean, restore, stash, delete or overwrite them. The unrelated Handbook `10_Status` changes remain preserved and excluded from the Phase-E commit. Phase-E source work lives only in its dedicated Web and Platform worktrees.

## DO_NOT_REPEAT

Do not rebuild the Venue as a full Public Business Profile, expose `host_id`, add slug authority, redo Event Schema, implement Sessions in the Venue wave, modify or apply the G migration, reopen Like/Comment, redo DB replay or Analytics R1-R4, deploy production, or claim production acceptance from local tests.

## EVIDENCE_BINDINGS

- `C:\dev\joinfolk-evidence\jf-v1-product-contract-decisions-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-d-minimal-event-contract-freeze-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-g-media-social-interaction-remediation-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-e-public-venue-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-e-public-venue-v1\manifest.json`
