# Event Visual Status Gates

## 1. Metadata

- Status: Accepted
- Version: 1.0
- Owner: Mustafa / JoinFolk
- Last reviewed: 2026-07-13
- canonical: true

## 2. Purpose

This status gate record captures the accepted JoinFolk event-visual product decision and the remaining implementation and release gates for image-or-video parity.

## 3. Status Gates

| Gate | State | Notes |
|---|---|---|
| EVENT_VISUAL_PRODUCT_DECISION | DECIDED | Creator-facing event visuals are IMAGE xor VIDEO by binding decision. |
| FEED_VIDEO_LOOP | OPEN_IMPLEMENTATION | Current feed player initializes `loop = false`; bounded loop-only fix remains open. |
| HOST_PRO_VIDEO_UI | OPEN_IMPLEMENTATION | Current mobile UI exposes video to all host tiers rather than host-plus-pro only. |
| HOST_PRO_VIDEO_BACKEND_ENFORCEMENT | OPEN_P0 | Backend/RPC enforcement for host-plus-pro entitlement is not yet proven. |
| VIDEO_AUTOMATIC_THUMBNAIL | OPEN_P0 | Automatic generated thumbnail is required as a canonical static fallback. |
| PUBLIC_VIDEO_TRANSCODING | OPEN_P0 | No proven active canonical derivative pipeline yet exists for final public launch. |
| RAW_MOV_PUBLIC_PLAYBACK | BLOCKED_FOR_FINAL_RELEASE | Raw MOV / HEVC / HDR input is not accepted as the final public feed source. |
| MOBILE_VIDEO_CREATE | PARTIAL_LEGACY_MODEL | Mobile currently supports poster image plus optional video rather than explicit IMAGE xor VIDEO. |
| DASHBOARD_VIDEO_CREATE | MISSING | Dashboard creation is currently image-only. |
| MOBILE_DASHBOARD_VISUAL_PARITY | OPEN | Mobile and dashboard do not yet support the same canonical visual states. |
| POSTER_VIDEO_DOMAIN_OVERALL | OPEN | The product decision is frozen, but implementation, processing, and parity remain open. |

## 4. Evidence Reference

- [09_Decisions/EventVisualCanonicalImageOrVideoDecision.md](../09_Decisions/EventVisualCanonicalImageOrVideoDecision.md)
- [08_PatchPlans/EventVisualCrossSurfaceClosurePatchPlan.md](../08_PatchPlans/EventVisualCrossSurfaceClosurePatchPlan.md)

## 5. Remaining Open Gates

- bounded feed loop fix;
- host-plus-pro UI restriction;
- host-plus-pro backend enforcement;
- automatic thumbnail generation;
- public canonical derivative processing;
- dashboard video creation parity;
- cross-surface compatibility and UAT.

## 6. Launch Completion V2 PD-006 continuation (2026-08-14)

PD-006 is now `OPERATOR_ACCEPTED_BOUND` with:

- provider: `CLOUDFLARE_STREAM`;
- operating model: `MANAGED_CLOUDFLARE_STREAM_PIPELINE`;
- direct creator upload via a server-created one-time URL;
- H.264 SDR output, maximum 1080p;
- provider-generated canonical thumbnail;
- Stream-managed playback and required downloadable MP4 derivative;
- signed webhook acceleration plus bounded server polling recovery;
- private media signed access when the event visibility contract requires it;
- no permanent Supabase raw-video duplicate for new uploads;
- server-authorized delete propagation to the provider.

Local implementation is complete for `EVENT-VISUAL-001` and is not production-active. `READY` requires thumbnail, playback, and MP4 references. Provider asset IDs and lifecycle state are service-role-only. Clients receive no Cloudflare credential or provider asset ID. A signature-only webhook is isolated from the authenticated lifecycle function, and legacy Supabase raw video remains renderable/deletable through the prior safe path.

Production prerequisites are: provider account/owner binding; operator plan/cost approval; least-privilege API token; webhook secret and callback registration; migration/function/mobile release authorization; non-destructive provider smoke test; disposable event-video upload/ready/playback UAT; and delete-propagation UAT. Provider legal/DPA binding remains linked to the Item11 legal-entity maturity gate.

Current local gate result: `LOCAL_REMEDIATION_PASS_PRODUCTION_VERIFY_REQUIRED`. Do not claim Cloudflare Stream is production-enabled until the separate deployment and UAT gate passes.
