# JoinFolk V1 Product Contract

## Authority

This is the canonical Phase C product-decision freeze. It inherits the accepted DB replay and Analytics R1-R4 authorities and does not reopen them. Exact machine-readable contracts live under `C:\dev\joinfolk-evidence\jf-v1-product-contract-decisions-v1`.

## V1 surface decisions

- `SURF-MISSING-001` public venue Web page: **V1_REQUIRED / LAUNCH_BLOCKER**. The Mobile app already emits `https://join-folk.com/venue/{id}` and accepted event/venue journeys need a privacy-minimized public destination.
- `SURF-MISSING-003` printable ticket: **POST_LAUNCH_P1**. V1 uses Mobile tickets, Web personal tickets and governed verification; no dead print affordance may ship.
- `SURF-MISSING-004` printable/shareable reservation pass: **POST_LAUNCH_P2**. V1 uses authenticated reservation status; no dead pass affordance may ship.

## Profiles

Public organizer/business aggregation and anonymous public user profiles are **POST_LAUNCH_P1**. For V1, the public venue page is the business destination, while Mobile authenticated social profiles remain the user/host relationship surface. Private account, authenticated social and anonymous public projections must stay separate. `/organizers/:id` and `/u/:handle` placeholders must not be advertised as completed V1 destinations. Public projections must never expose email, phone, owner IDs, tier/ops flags, private relationships, reservation contacts, payment, audit or security data.

## Operations V1

Operations is **V1_REQUIRED** with 20 minimum capabilities: nineteen read-only visibility/diagnostic capabilities and one explicit safe write, the existing audited host-identity-transfer workflow. Browser service-role use, generic RLS bypass, manual SQL as an in-product action, tier mutation and lifecycle override are not V1 write authorities. The exact capability table and authorization/failure rules are in `operations_v1_contract.json`.

## Photo likes and comments

Media likes and comments are **V1_REQUIRED + FIX_REQUIRED / LAUNCH_BLOCKER**. The UI/client model and database objects exist, but event-gallery wiring is incomplete and tracked canonical containment migrations revoke authenticated execution from the client-called RPCs. The repair must restore only justified authenticated RPC grants after internal authorization review, wire authoritative counts/actions, retain anon/PUBLIC denial unless explicitly safe, add behavioral/ACL tests and never place a service-role credential in a client.

Minimum likes: authenticated authorized viewer; one `(media_id,user_id)` toggle; server-authoritative count; optimistic rollback; hidden/deleted media denied. Minimum comments: authenticated owner or `_can_access_media_v1`-authorized viewer; list/count/create, one-level reply, author delete and owner hide; bounded empty/error/deleted states. Advanced reactions/thread depth/edit history are not V1.

## Sessions and reminders

Sessions are **V1_REQUIRED / LAUNCH_BLOCKER** when configured: host session authoring and buyer session selection form one ticket-purchase authority. They need bounded behavioral/ACL acceptance, not a new event schema. Personal/event reminders are **POST_LAUNCH_P1**: no accepted core V1 journey depends on them, so visible V1 reminder entry points must be disabled/removed unless a later explicit decision promotes and accepts the feature; local user data is not deleted.

## Event schema Phase D

Phase D is **D_MINIMAL_CONTRACT_FREEZE_ONLY**. Existing core fields support Phase-C V1 requirements. No template, arbitrary custom-field, no-code or shared-schema refactor blocks the next implementation. Duplicated client definitions remain maintainability debt.

## Frozen registry and counts

The canonical successor registry is `surface_registry_v1_frozen.json`: 116 total, 110 V1-required (82 physically complete, 27 incomplete, 1 missing), 6 post-launch, 0 rejected. Physical existence and product classification remain distinct.

## Next execution wave

`G_MEDIA_SOCIAL_INTERACTION_AUTHORITY_REMEDIATION` executes next because visible broken V1 behavior outranks hidden future features. It is limited to the Platform/Mobile authority and tests required to repair likes/comments locally. It does not authorize production or reopen closed DB replay.

## Do not repeat

Do not redo DB replay or Analytics R1-R4; do not create R5/R6; do not implement printable documents, anonymous public profiles, reminders, generic admin bypasses or broad design-system work as V1 scope; do not call manual SQL an Operations product action; do not begin UI finalization before the functional waves close.

## Phase G implementation authority (product semantics unchanged)

The frozen V1 Like and Comment semantics remain unchanged. Their locally accepted implementation authority is:

- Mobile: `9e487b7bea6bc71cc8f251bd486f45bb8b9229a0` (tree `26a8cdce33d7ea64669fa7da540490eebce4f96c`).
- Platform: `bdbd668dd8c519432e460f37f6494203fc42b2c8`, followed by line-ending-only normalization `03190e2e8f911c9265cc863734c6480f453ce4a8` (final tree `a9d180c58e31f56d9708e1cd021b3ab89d9cd1f5`).
- Prepared migration: `20260902090000_media_social_interaction_authority_v1.sql`, SHA256 `A6D69D9EEE8DD540A36BAD13C2B106B738D141D4B7550339FEE2B0CAC43702B1`.

The Mobile event gallery now loads authoritative counts/state, performs actor-scoped idempotent like toggles with deterministic rollback, opens the canonical comment sheet, and exposes persistence/list failures. Comment reactions remain post-launch; V1 retains one-level replies. Production apply and device/production UAT remain pending for the governed release phases.

## Phase D canonical Event / Session / Venue contract

Phase D is complete as `D_MINIMAL_CONTRACT_FREEZE_ONLY`; it does not expand the schema or authorize implementation. Machine-readable authority is `C:\dev\joinfolk-evidence\jf-v1-d-minimal-event-contract-freeze-v1`.

### Event

`public.events.id` is the Event identity and `host_id` is the active owner authority. The V1 parent time envelope is `starts_at` through `ends_at` (UTC instants, end strictly after start). The authoring client converts its local date/time to UTC; V1 stores no IANA event timezone. `multi-day` is derived UI state, not a persisted flag, and all-day events are not V1.

Free-text `location_name` plus an optional valid geo pair remains supported. `linked_venue_id` is optional, singular, active and same-owner. Event lifecycle remains `draft -> published -> live -> ended -> archived`; ordinary deletion is not a second V1 lifecycle. Ticket products, scanner authority and check-in lifecycle remain Event-owned.

### Session

A Session is exactly a first-class `event_sessions_v1` child, not a second Event and not client-only state. It has an ID, parent Event, optional label, required start, optional end and optional nonnegative capacity. It inherits Event visibility, venue/location and lifecycle; it has no independent V1 status or public route. Its time must remain inside the Event envelope. Canonical order is start then creation time.

No explicit sessions means the Event envelope is the implicit occurrence and existing event-scoped purchase/check-in behavior continues. With one or more explicit sessions, the buyer must carry the selected `session_id` into the session-aware purchase path. Ticket products remain Event-owned; Session supplies capacity and attribution. Check-in remains Event-scoped. Host management is the nested Dashboard `/events/:id/sessions` surface; buyer selection is embedded in the Event Detail purchase journey through Mobile `/event/[id]/session-picker`. A standalone public Session page is not V1.

### Venue

A Venue is a first-class `public.venues` entity owned by a host. Its canonical public identifier is the Venue UUID; the V1 public route is `/venue/:id` and share URL is `https://join-folk.com/venue/{id}`. One host may own multiple venues, one venue may host multiple events, and one event may link at most one venue. Events without a canonical venue and events using free-text location are supported.

The public page is an anonymous, active-only, privacy-minimized Venue identity -- not a full Public Business Profile. It may render public name/category/description/address or owner-authored location, public media/offerings and upcoming published/live public linked events. It must never expose `host_id`, contacts, reservation guest data/notes, internal configuration/status, audit/security data, or private/unpublished events. Active pages are indexable; unknown, inactive, archived or unavailable venues use one non-leaking noindex state.

The current anonymous venue RPCs expose `host_id` and omit the complete upcoming-event projection. Wave E therefore requires the smallest sanitized public projection plus the missing Web route. No migration was created in Phase D.

### Validation, parity and boundary

Draft creation requires governed owner identity, a working title, supported type, valid start/end, visibility and draft lifecycle; description/location/venue/media/capacity/ticketing/sessions remain optional. Publish additionally enforces owner/persona/tier/visibility, time, audience and configured-commerce readiness. Sessions require start within the Event envelope; end is optional but valid when present; capacity is null or nonnegative. Linked venues must be active and same-owner.

Field meaning, time, venue identity, Session ordering, visibility and publish validation are identical across Public Web, Dashboard and Mobile; layout is platform-specific. Custom fields, arbitrary schemas, advanced templates, recurring events, reminders, Session ticket inventories/check-in lifecycle, complex venue hierarchy and full public Business/User profiles remain post-launch.

### Implementation gaps and next wave

Event core has no V1 implementation gap. Session has one bounded behavioral-acceptance gap. Venue has two coupled gaps: the missing public Web surface and the missing privacy-safe complete projection. The next execution wave is `E_V1_SCOPE_BOUNDARY_AND_PUBLIC_VENUE`; `G_SESSION_BEHAVIORAL_CLOSURE` remains the following independent functional wave.

## Phase E public Venue implementation authority

`SURF-MISSING-001` is locally accepted as `EXISTS_COMPLETE`. Canonical Web authority is `2d7012a133764bca51c843312b3948132e01db37` (tree `3d5608ee590190c9168b6311bbf05c6e49c0166e`). Canonical Platform authority is `10b96722a7246b25898142e54355deba28257f62` (tree `0f43152a2ddc0f10e17809fd7b1e90dd94cbf77d`).

The public route is exactly `/venue/:id`, where `id` is the Venue UUID. `get_public_venue_surface_v1(uuid)` is the sole new browser data authority: it is stable, read-only, active-only, grants exact execution to anon/authenticated/service_role after revoking PUBLIC, and returns only the frozen Venue allowlist plus active media/offerings and upcoming published/live public Events linked by `linked_venue_id`. It does not expose `host_id`, reservation/contact data, operational configuration or private/ineligible Events.

The prepared migration is `20260902130000_public_venue_surface_v1.sql` (SHA256 `5A5A54F71B6247AEDD1F4491C8ED816ADB4924F82A5522011EEDFB8236958616`). It has not been applied to production. The Web route includes meaningful loading, ready, no-events, unavailable and authority-error states. SEO metadata and server-readable fallback content are provided by `web/functions/venue/[id].js`; production deployment/UAT are pending.

The full Public Business Profile and Public User Profile remain `POST_LAUNCH_P1`; Venue UUID remains the only canonical V1 public identity. Do not add a slug route or broaden the projection. The 116-record Phase-E successor Registry reports 110 V1-required surfaces: 83 complete, 27 incomplete and 0 physically missing.

The next wave is `G_SESSION_BEHAVIORAL_CLOSURE`; Venue completion does not change the frozen Session model.
## Owner product-completeness override and accepted implementation

The product owner supersedes the earlier narrow exclusion of central Event Schema, Templates, Custom Fields, public organizer/user identity, Dashboard Event Editor finalization and unified UI work. This section is later authority and overrides contradictory earlier POST_LAUNCH or maintainability-only classifications for those capabilities.

The corrected owner registry is C:\dev\joinfolk-evidence\jf-v1-owner-product-completion-train-v1\owner_product_surface_registry.json: 119 total, 115 owner-required complete, 0 owner-required incomplete, 0 owner-required missing and 4 explicit post-launch items. Newly explicit workflow records are Dashboard Event edit, Event template workflow and Custom Event Field builder. /organizers/:id and /u/:handle are promoted to required, complete public identity destinations.

`joinfolk.event-schema.v1` is the governance/system label for the single V1 Event-definition authority; it is not the persisted runtime schema identifier. The canonical artifact is `packages/event-schema/event-schema-v1.json`, whose artifact-schema declaration is `joinfolk.event-definition.v1`, whose runtime `schema_id` is `joinfolk.event.v1`, and whose runtime version is `1`. Platform migration `20260902210000_event_definition_system_v1.sql` persists that same runtime identifier and version. Web and Mobile require `joinfolk.event.v1`/`1` when consuming the authority. This single authority defines every canonical field's stable identity, key, label, data type, requirement/default/validation/visibility/editor/display/order/group/applicability/template/public/edit/version semantics and the System/Template/Custom/Internal/Derived category boundary; templates and Custom Fields remain integrated through its versioned database authority. Clients may render differently but may not invent different meaning.

Templates are versioned overlays on that schema, never a parallel Event model; applying or changing one preserves authored Event data. Custom Fields are bounded structured types (short_text, long_text, number, boolean, single_select, multi_select, date, time, date_time) with stable IDs and validated options/order/group/visibility/public-display state. Arbitrary code, HTML, SQL and client-defined columns are prohibited.

Dashboard create/edit is one progressive editor authority at /events/new and /events/:id/edit. Mobile uses the same schema identity and persistence model. Dashboard Pro event video now uses the accepted managed Stream edge authority with a generated poster and mutually exclusive image/video persistence; provider credentials never enter the browser.

Public identity authority get_public_identity_surface_v1(text,text) powers /organizers/:id and /u/:handle, exposing only bounded public identity and eligible public Events. Private account/contact, operational and relationship data remain absent.

The Universal Design System token document has exact SHA256 F365E689195FE94CC180C94A08C5C17153623D383B597E01375A4EFB445A4CD5 across Platform, Dashboard and Mobile. It governs typography, spacing, radius, semantic surfaces, component/state/accessibility and responsive primitives. UI parity means coherent semantics and interaction hierarchy, not pixel identity.

The accepted local authorities are Web e882a6d9763748ba08ab49a1a4308875b41cc125, Mobile 4ad99f40a6fe087617ad64f77f78b6df31c40f37, and Platform 5c219f846b090655f51e54e8ad23aef58abd252e. No production migration, deploy or TestFlight action occurred. The legal and production-release holds remain open.
