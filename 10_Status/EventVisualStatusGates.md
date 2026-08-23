# Event Visual Status Gates

## 1. Metadata

- Status: Accepted
- Version: 1.1
- Owner: Mustafa / JoinFolk
- Last reviewed: 2026-08-23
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

## 7. Temporary Stream account binding and post-company obligation (2026-08-23)

The operator has bound Cloudflare account `373b97103eb62855ab08fb2598138531` as the intended Event Visual Stream account, approved Stream enablement and the recorded commercial baseline, and accepted the existing Cloudflare DPA for the current account holder. This makes `EVENT_VISUAL_001_PROVIDER_BINDING_NOW=AUTHORIZED_TO_PROCEED`; it does not itself configure the provider, deploy code, or prove production UAT.

Authority: `joinfolk-evidence/changes/JF-V2/V2-01/EVENT-VISUAL-001-STREAM-OPERATOR-BINDING-V1/event_visual_001_stream_operator_binding_decision_v1.json`, SHA-256 `24B7B9E3FAD15A33653FD5D9A4867B32AE01E44CE460A30A7C4DCBD80B324141`.

The mandatory future obligation is `CLOUDFLARE_STREAM_POST_COMPANY_ENTITY_REBIND_V1`, currently `PENDING_FUTURE_ENTITY_FORMATION`. It triggers when the JoinFolk legal entity is formed and ready to assume provider commercial and legal governance. This obligation is non-blocking for Event Visual launch after the temporary account-holder decision; it must not keep `EVENT-VISUAL-001` open after production acceptance.

The preferred result is to retain the same Cloudflare account, account ID, Stream assets, provider asset IDs, and Event Visual architecture while changing only commercial, legal, access, and credential governance. Whether Cloudflare supports that contracting-party transition must be verified under the procedures in force at the trigger date. The deterministic checklist and new-account fallback are maintained in [Item11LegalPagesTermsPrivacyRefundPolicy.md](Item11LegalPagesTermsPrivacyRefundPolicy.md#cloudflare-stream-post-company-entity-rebind-obligation).
