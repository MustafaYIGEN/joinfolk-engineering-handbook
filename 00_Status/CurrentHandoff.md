# Current Handoff - JoinFolk V1 Launch Completion

## WHERE_ARE_WE

Phase D minimal Event / Session / Venue contract freeze is accepted. No application source, schema, migration or production state changed. The contract now deterministically unblocks public Venue and configured-Session implementation.

## WHAT_IS_CLOSED

- Database replay and Analytics R1-R4 remain `CLOSED_ACCEPTED`; do not reopen them.
- Phase C product decisions remain frozen.
- Phase G Like/Comment local remediation remains accepted with device/production UAT pending; its migration remains prepared and unapplied.
- Event is the parent lifecycle/time/location/ticket/check-in authority.
- Session is a first-class `event_sessions_v1` child inside the Event envelope, with no independent V1 lifecycle or public entity page.
- Venue is a first-class host-owned record identified publicly by UUID at `/venue/:id`; it is the bounded V1 public business identity -- not a full Public Business Profile.
- Phase D product ambiguity count is zero.

## CANONICAL SOURCE AUTHORITIES

- Mobile: `9e487b7bea6bc71cc8f251bd486f45bb8b9229a0`, tree `26a8cdce33d7ea64669fa7da540490eebce4f96c`.
- Platform: `03190e2e8f911c9265cc863734c6480f453ce4a8`, tree `a9d180c58e31f56d9708e1cd021b3ab89d9cd1f5`.
- Web: `d72857b333424e75a9e4033181ea421f7eb9ee63`, tree `12e8ddf212fa8f31ea1d5dfa2527c12360b8cf68`.
- Database contract: post-R2 canonical V3 baseline `20260830190000`, SHA256 `ADA6018D7BCFACC7EAE9460DD8BEA12E99C2D6DEF3561F2328288590B81CFADC`.
- Phase G migration remains prepared and unapplied at SHA256 `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1`.

## LAUNCH BLOCKER STATE

Seven governed blockers remain: public Venue, configured Session closure, minimum Operations, integrated release candidate, production UAT, and the two media interactions remediated pending production UAT. Phase D closed contract ambiguity only; it did not close implementation blockers. Advisor authority and final legal authority remain carried to their existing phases.
## CANONICAL CONTRACT

- Event: UTC `starts_at`/`ends_at` parent envelope; multi-day derived; free-text location or one optional same-owner active Venue; lifecycle `draft/published/live/ended/archived`.
- Session: optional label, required start, optional end, optional capacity; ordered by start/creation; visibility/location/lifecycle inherited from Event.
- No explicit Session: Event envelope is the implicit occurrence. Explicit Session(s): buyer selection and `session_id` are required in the session-aware purchase path.
- Tickets/check-in: Event-owned; Session is a conditional capacity/attribution dimension only.
- Venue: UUID route `/venue/:id`, anonymous active-only, indexable active page, non-leaking unavailable/noindex state.
- Public Venue payload excludes `host_id`, contacts, reservation notes/guest data, internal configuration/status, audit/security data and private/unpublished events.

## OPEN IMPLEMENTATION

- `VENUE-V1-001`: implement the missing public Web `/venue/:id` surface.
- `VENUE-V1-002`: create the minimum sanitized anonymous Venue projection. Current anonymous venue RPCs leak `host_id` and omit complete upcoming public events. A DB change is required in Wave E; none was created here.
- `SESSION-V1-001`: later execute configured-session behavioral/ACL/purchase acceptance on the existing canonical model and UI.
- Photo Like and Comment remain `REMEDIATED_PENDING_PRODUCTION_UAT`.
- Minimum Operations, integrated release candidate, production UAT, Advisor authority and final legal authority remain open under their existing phases.

## NEXT_EXACT_ACTION

Execute `E_V1_SCOPE_BOUNDARY_AND_PUBLIC_VENUE`.

Implement only the privacy-safe active Venue projection and missing Public Web route/states/SEO on the frozen UUID contract. Preserve canonical Event free-text location, Mobile authenticated Venue actions, all Phase G work, and the unapplied G migration. Do not expand into a full Public Business Profile.

## CURRENT DIRTY STATE WARNINGS

Preserve all original dirty repositories and worktrees. Do not reset, clean, restore, stash, delete or overwrite them. The unrelated Handbook `10_Status` changes remain preserved and excluded from the Phase D commit.

## DO_NOT_REPEAT

Do not redesign Event Schema, add custom fields/templates/reminders, normalize client definitions, introduce Session ticket inventories/check-in lifecycle, add a standalone public Session page, build full public Business/User profiles, apply the G migration, redo Like/Comment, reopen DB replay or Analytics R1-R4, or claim production acceptance.

## EVIDENCE_BINDINGS

- `C:\dev\joinfolk-evidence\jf-v1-product-contract-decisions-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-g-media-social-interaction-remediation-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-d-minimal-event-contract-freeze-v1\final_evidence.json`
- `C:\dev\joinfolk-evidence\jf-v1-d-minimal-event-contract-freeze-v1\manifest.json`
