# Current Status

## 1. Metadata

- Status: Draft
- Version: 0.2
- Owner: Mustafa / JoinFolk
- Last reviewed: TBD
- Source confidence: User-stated + Prior audit summary
- canonical: false

## 2. Purpose

This document is the platform-level current status draft for JoinFolk. It describes current known handbook status and verification needs.

This is not a code audit, not an accepted product readiness report, not a release readiness report, and not a confirmed implementation status report. No implementation area is complete, incomplete, blocked, released, production-ready, launch-ready, or accepted until verified.

## 3. Current Status Definition

Current status must distinguish:

- Handbook draft status.
- Verified accepted status.
- Implementation status.
- Release status.
- Unknown / Needs verification.

Existing handbook drafts are non-canonical until verified. Exact implementation status, release readiness, launch readiness, completion percentage, blocker list, risk list, backlog state, audit findings, patch plans, ADR decisions, and production state are Unknown / Needs verification.

## 4. Status Authority Model

### What this document may state

- That handbook layers and drafts exist as non-canonical draft material.
- That known implementation surfaces and product domains need verification.
- That next major work is expected to be read-only implementation audit before patching.
- That production SQL, migrations, functions, RLS, storage, and auth changes require explicit approval.

### What this document may not claim without verification

- Completion percentage.
- Release readiness or launch readiness.
- Confirmed blockers or accepted risks.
- Accepted backlog items.
- Audit findings.
- Patch plans.
- Accepted ADR decisions.
- Exact implementation status.
- Exact production state.
- That any module, surface, backend behavior, frontend behavior, database behavior, security behavior, release behavior, or operations behavior is complete or accepted.

### What requires explicit approval before status changes imply implementation

- Production SQL changes.
- Migrations.
- Functions.
- RLS changes.
- Storage policy changes.
- Auth changes.
- Any uncontrolled production change.
- Any implementation change derived from status interpretation.

## 5. Handbook Baseline Status Draft

JoinFolk has handbook layers for governance, product, architecture, database, modules, security, operations, audits, patch plans, decisions / ADRs, and status/backlog.

Recently drafted handbook layers include module drafts, security drafts, operations drafts, audit index draft, patch plan index draft, and ADR index draft. These drafts are non-canonical until verified.

## 6. Known Handbook Layers Draft

- Governance: Draft status is known; accepted status is Unknown / Needs verification.
- Product: Draft status is known; accepted status is Unknown / Needs verification.
- Architecture: Draft status is known; accepted status is Unknown / Needs verification.
- Database: Draft status is known; accepted status is Unknown / Needs verification.
- Modules: Recently drafted; accepted status is Unknown / Needs verification.
- Security: Recently drafted; accepted status is Unknown / Needs verification.
- Operations: Recently drafted; accepted status is Unknown / Needs verification.
- Audits: Audit index draft exists; accepted audit process is Unknown / Needs verification.
- Patch plans: Patch plan index draft exists; accepted patch plans are Unknown / Needs verification.
- Decisions / ADRs: ADR index draft exists; accepted decisions are Unknown / Needs verification.
- Status/backlog: Current status draft exists; accepted backlog state is Unknown / Needs verification.

## 7. Known Implementation Surfaces Draft

### Mobile

JoinFolk has a mobile app surface. React Native / Expo concepts may apply. Exact mobile implementation status and readiness are Unknown / Needs verification.

### Dashboard

JoinFolk has a dashboard surface. Vite / React concepts may apply. Exact dashboard implementation status and readiness are Unknown / Needs verification.

### Web/Public

JoinFolk may have Web/Public surfaces. Exact Web/Public implementation status and readiness are Unknown / Needs verification.

### Supabase Backend / Database / Storage / Auth

JoinFolk uses or may use Supabase or Supabase-like backend concepts, including RLS, RPC, SECURITY DEFINER, storage policies, auth, and migrations. Exact backend, database, storage, auth, and production status are Unknown / Needs verification.

## 8. Known Product Domains Draft

Known security-sensitive or product domains include:

- Event lifecycle.
- Viewer roles.
- Personas and tiers.
- Ticketing.
- Reservations.
- Wallet/ownership.
- Media/gallery.
- Feed/discovery.
- Messaging where applicable.
- Notifications.
- Staff scanner/check-in.
- Venue/business tools.
- Host identity transfer.
- Ops/admin.
- Public sharing.

Exact implementation status and accepted behavior for each domain are Unknown / Needs verification.

## 9. Non-Accepted Status Areas

- Exact current implementation status is not accepted yet.
- Exact release readiness is not accepted yet.
- Exact launch readiness is not accepted yet.
- Exact completion percentage is not accepted yet.
- Exact blocker list is not accepted yet.
- Exact accepted risk list is not accepted yet.
- Exact backlog state is not accepted yet.
- Exact audit findings are not accepted yet.
- Exact patch plans are not accepted yet.
- Exact ADR decisions are not accepted yet.
- Exact production state is not accepted yet.
- Exact mobile/dashboard/web/backend readiness is not accepted yet.
- Exact security/database/operations readiness is not accepted yet.
- Exact testing, monitoring, incident, release readiness is not accepted yet.

## 10. Draft Current Handbook Status

The handbook baseline includes draft layers and recently drafted module, security, operations, audit index, patch plan index, and ADR index documents.

This is handbook draft status only. It does not prove implementation status, release status, production state, or accepted behavior.

## 11. Draft Current Implementation Status

Implementation status is Unknown / Needs verification across Mobile, Dashboard, Web/Public where applicable, and Supabase Backend / Database / Storage / Auth.

No surface or domain is marked complete, incomplete, blocked, released, production-ready, launch-ready, or accepted in this document.

## 12. Draft Current Release Status

Release status is Unknown / Needs verification. This document does not claim release readiness, launch readiness, production readiness, release gates, rollout status, rollback status, or production state.

## 13. Draft Current Security Status

Security status is Unknown / Needs verification. Security-sensitive domains include event lifecycle, viewer roles, personas and tiers, ticketing, reservations, wallet/ownership, media/gallery, feed/discovery, messaging where applicable, notifications, staff scanner/check-in, venue/business tools, host identity transfer, ops/admin, and public sharing.

No security behavior, RLS policy, RPC contract, storage policy, auth behavior, permission behavior, or public exposure behavior is accepted by this document.

## 14. Draft Current Database Status

Database status is Unknown / Needs verification. Supabase or Supabase-like backend concepts, RLS, RPC, SECURITY DEFINER, storage policies, auth, and migrations are known concepts only.

Production SQL, migrations, functions, RLS, storage, and auth changes must not happen without explicit approval.

## 15. Draft Current Operations Status

Operations draft areas include build and release, testing strategy, monitoring and logging, and incident response.

Exact operational readiness, release gates, test strategy, monitoring/logging process, incident response process, and production behavior are Unknown / Needs verification.

## 16. Draft Current Audit Status

AuditIndex.md is a draft index for future audits. Exact audit findings, methodology, schedule, evidence requirements, severity model, priority model, owners, due dates, and remediation status are Unknown / Needs verification.

Future implementation audits should be read-only first.

## 17. Draft Current Patch Plan Status

PatchPlanIndex.md is a draft index for future patch plans. Exact patch plans, priorities, severities, owners, due dates, implementation steps, files, commands, release gates, rollback paths, and remediation status are Unknown / Needs verification.

Patch plans must not be created from unverified findings as accepted remediation.

## 18. Draft Current ADR Status

ADRIndex.md is a draft index for future ADRs. Exact ADR decisions, decision IDs, statuses, owners, dates, consequences, implementation requirements, supersession rules, approval history, and review cadence are Unknown / Needs verification.

ADRs must not be created from unverified assumptions as accepted decisions.

## 19. Draft Current Backlog Status

Backlog status is Unknown / Needs verification. This document does not accept backlog items, priorities, owners, due dates, blockers, risks, launch state, release state, or production state.

## 20. Next Verification Sequence Draft

The next major work after handbook baseline is expected to be read-only implementation audit before patching.

The expected sequence is draft only:

- Read-only implementation audit.
- Handbook vs implementation gap report.
- P0/P1 patch plan.
- Controlled patching only after approval.

Exact sequence details, scope, priorities, and acceptance criteria are Unknown / Needs verification.

## 21. Read-Only Audit Sequence Draft

The read-only implementation audit sequence is expected to cover:

- Supabase/backend.
- Dashboard.
- Mobile.
- Web/Public where applicable.
- Handbook vs implementation gap report.
- P0/P1 patch plan.
- Controlled patching only after approval.

This sequence is not an accepted audit process or remediation plan until verified.

## 22. Implementation Gap Report Draft

A future implementation gap report may compare handbook drafts against verified implementation facts. Exact gap report format, evidence requirements, finding status model, severity/priority model, owners, due dates, and remediation workflow are Unknown / Needs verification.

## 23. P0 / P1 Patch Planning Draft

P0/P1 patch planning is expected after read-only audit and gap reporting, but exact priorities, severity model, patch plans, owners, due dates, implementation steps, files, commands, release gates, rollback paths, and remediation status are Unknown / Needs verification.

## 24. Controlled Patching Draft

Controlled patching may happen only after approval. Future implementation changes must be scoped and reviewed before commit.

Production SQL, migrations, functions, RLS, storage, and auth changes must not happen without explicit approval.

Exact patching workflow, branch strategy, test/re-test workflow, release relationship, rollback model, and production approval workflow are Unknown / Needs verification.

## 25. Cross-Surface Consistency Requirements

### Mobile

Mobile status must remain separate from handbook draft status and must not be claimed as complete, incomplete, blocked, ready, or accepted without verification.

### Dashboard

Dashboard status must remain separate from handbook draft status and must not be claimed as complete, incomplete, blocked, ready, or accepted without verification.

### Web/Public

Web/Public status, where applicable, must remain separate from handbook draft status and must not be claimed as complete, incomplete, blocked, ready, or accepted without verification.

### Supabase Backend

Supabase Backend / Database / Storage / Auth status must remain separate from handbook draft status and must not be claimed as complete, incomplete, blocked, ready, production-ready, or accepted without verification.

### Handbook

Handbook status must distinguish draft documents from verified accepted facts.

## 26. Security Risks

- Treating draft handbook status as accepted security or implementation status.
- Claiming security-sensitive readiness without verified backend, RLS, RPC, storage, auth, database, or production evidence.
- Allowing status interpretation to imply production SQL, migration, function, RLS, storage, or auth changes without explicit approval.

## 27. Privacy Risks

- Claiming public exposure, media visibility, messaging, ticketing, reservation, wallet/ownership, ops/admin, or host identity transfer status without verification.
- Recording sensitive status details without accepted evidence and reporting rules.

## 28. Determinism Risks

- Mixing handbook draft status with implementation status.
- Treating unknown status as complete, incomplete, blocked, ready, or accepted.
- Assigning priorities, risks, blockers, owners, due dates, launch state, release state, or production state without accepted models.

## 29. Operational Risks

- Treating this document as a release readiness report.
- Starting patching before read-only audit and approval.
- Creating uncontrolled production changes from unverified status.
- Treating build, testing, monitoring/logging, or incident draft status as operational readiness.

## 30. Maintainability Risks

- Duplicating state across status/backlog, audits, patch plans, ADRs, operations, and module documents without a verified relationship model.
- Allowing non-canonical drafts to be interpreted as accepted current state.
- Failing to update status after verified audits, accepted ADRs, approved patch plans, or controlled implementation work.

## 31. Current Known Implementation

Known implementation surfaces and concepts include Mobile app, Dashboard, Web/Public where applicable, Supabase backend/storage/database/auth concepts, React Native / Expo concepts, Vite / React concepts, RLS, RPC, SECURITY DEFINER, storage policies, auth, and migrations.

Exact implementation status, production state, release readiness, launch readiness, completion percentage, blocker list, risk list, backlog state, audit findings, patch plans, ADR decisions, and operational readiness are Unknown / Needs verification.

## 32. Unknowns / Needs Verification

- Exact current implementation status.
- Exact release readiness.
- Exact launch readiness.
- Exact completion percentage.
- Exact blocker list.
- Exact accepted risk list.
- Exact backlog state.
- Exact audit findings.
- Exact patch plans.
- Exact ADR decisions.
- Exact production state.
- Exact mobile/dashboard/web/backend readiness.
- Exact security/database/operations readiness.
- Exact testing, monitoring, incident, and release readiness.

## 33. Acceptance Criteria for v1.0

For this document to become v1.0, JoinFolk must verify and accept:

- Status model distinguishing draft, accepted, implementation, release, and unknown states.
- Handbook baseline status.
- Read-only implementation audit process.
- Implementation gap report format.
- Audit-to-patch planning workflow.
- P0/P1 priority model, if used.
- Controlled patching workflow.
- Status/backlog relationship.
- ADR relationship.
- Release readiness and launch readiness reporting boundaries.
- Production state reporting boundaries.
- Explicit production-change approval constraints for SQL, migrations, functions, RLS, storage, and auth.

## 34. Open Questions

- What status model should distinguish handbook draft status, accepted status, implementation status, release status, and Unknown / Needs verification?
- What evidence is required before any implementation area can be marked complete, incomplete, blocked, ready, or accepted?
- What read-only implementation audit process should be accepted?
- What should the handbook vs implementation gap report contain?
- What priority model should P0/P1 patch planning use?
- What approvals are required before controlled patching begins?
- How should status/backlog relate to audits, patch plans, and ADRs?
- What evidence is required before release readiness or launch readiness can be claimed?
- What evidence is required before production state can be reported?
- How should status preserve cross-surface consistency across Mobile, Dashboard, Web/Public, Supabase Backend, and Handbook documents?

## 35. Notification Delivery Status

Notification delivery has moved to a conditional pass state, not a final close.

| Gate | State | Notes |
|---|---|---|
| SERVER_NOTIFICATION_RPC_BOUNDARY | PASS | Self-targeted wrapper is the approved mobile-facing RPC. |
| SERVER_PUSH_OUTBOX_SECURITY | PASS | Outbox is RLS-enabled, service-role constrained, and uses fenced atomic claim/retry semantics. |
| SERVER_PUSH_SCHEDULER | PASS | Scheduler uses pg_cron + pg_net + Vault and invokes only the internal helper. |
| SERVER_PUSH_AUTHORIZATION | PASS | push-dispatch requires the dispatch secret before service-role access. |
| SERVER_PUSH_POLICY_ENFORCEMENT | PASS | Reminder notifications are excluded from server push. |
| SERVER_PUSH_PROVIDER_DISPATCH | PASS | Guarded Expo dispatch and dead-token cleanup are recorded. |
| SERVER_PUSH_DEVICE_VISIBILITY | PASS | Item08 production UAT proved visible correlated server-push receipt on a physical iPhone while JoinFolk was terminated. |
| LOCAL_REMINDER_IMPLEMENTATION | IMPLEMENTED_NOT_RELEASED | Local reminder scheduling exists but is not yet accepted as released device evidence. |
| LOCAL_REMINDER_DEVICE_DELIVERY | DEVICE_UAT_REQUIRED | Closed-app reminder delivery must be confirmed on device. |
| LEGACY_NOTIFICATION_RPC_PHASE_B | ROLLOUT_DEPENDENT | Legacy authenticated RPC access remains temporary during installed-client rollout. |
| NOTIFICATION_DOMAIN_OVERALL | CONDITIONAL_PASS / NOT_FULLY_CLOSED | Server delivery is proven; device UAT and legacy RPC Phase B remain open. |

See [NotificationDeliveryStatusGates.md](NotificationDeliveryStatusGates.md) for the canonical status gate record.

## 36. Auth Email Status

AUTH-EMAIL-01 is in active closure under a browser-first contract.

| Gate | State | Notes |
|---|---|---|
| AUTH_EMAIL_CURRENT_CONTRACT | FAIL | Current reset and confirmation behavior remains mixed and not yet aligned to the accepted browser-first contract. |
| AUTH_EMAIL_FLOW_MODEL | BROWSER_FIRST | Password reset and confirmation are browser-first by decision. |
| AUTH_EMAIL_TARGET_HOST | DECIDED_JOIN_FOLK_COM | `join-folk.com` is the accepted canonical auth email host. |
| AUTH_EMAIL_HOST_READINESS | PARTIAL | Host and route contract are decided, but rollout evidence remains incomplete. |
| AUTH_REDIRECT_ALLOWLIST | PASS_WITH_LEGACY_CLEANUP_REQUIRED | Exact canonical routes are allowlisted, but legacy and wildcard entries remain cleanup candidates. |
| AUTH_HOOKS | NONE | No auth hooks are configured. |
| CUSTOM_SMTP | PASS | Custom SMTP is configured and operating under the verified production auth-email setup. |
| SPF | PASS | Sender SPF is verified. |
| DKIM | PASS | Sender DKIM is verified. |
| DMARC | PASS_MONITORING_POLICY | DMARC is configured in monitoring mode only. |
| DMARC_POLICY | p=none | DMARC policy remains `p=none`. |
| AUTH_EMAIL_LOGO_ASSET | PASS | Verified canonical logo asset is live on `join-folk.com`. |
| AUTH_CONFIRMATION_EMAIL_UAT | PASS | Confirmation email flow passed operator UAT. |
| AUTH_CONFIRMATION_SURFACE | WEB_FIRST_PASS | Web confirmation behavior passed operator UAT. |
| EMAIL_CONFIRMATION_NATIVE_ROUTE | NOT_REQUIRED_BY_DECISION | Native confirmation is no longer a launch blocker. |
| PASSWORD_RESET_TARGET_SURFACE | WEB_ONLY | New password-reset requests must complete on the public web reset page. |
| PASSWORD_RESET_WEB_IMPLEMENTATION | DEPLOYED | Browser-first production reset implementation is deployed on the canonical web route. |
| PASSWORD_RESET_WEB_PRODUCTION_UAT | OPEN | Token-bearing browser reset production UAT remains open. |
| PASSWORD_RESET_MOBILE_REQUEST_REDIRECT | IMPLEMENTED_PENDING_NEW_BINARY_UAT | Mobile reset requests were updated to the canonical web route and await new-binary UAT. |
| PASSWORD_RESET_NATIVE_ROUTE | LEGACY_COMPATIBILITY_ONLY | Native reset may remain temporarily for legacy email and installed-client compatibility. |
| RECOVERY_ONBOARDING_ISOLATION | IMPLEMENTED_PENDING_NEW_BINARY_UAT | Recovery intent isolation is implemented and awaits new-binary UAT. |
| AUTH_AASA_POLICY | AUTH_ROUTES_BROWSER_ONLY | Auth routes must remain browser-only and MUST NOT be captured by AASA. |
| AUTH_EMAIL_TEMPLATES | PASS | Production auth email templates are configured and verified. |
| AUTH_APP_DOMAIN_FALLBACK | REJECTED_AS_CURRENT_AUTH_EMAIL_HOST | `app.join-folk.com` remains an organizer/dashboard surface and is not an auth-email host. |
| AUTH_PUBLIC_RESET_FALLBACK | PARTIAL | Canonical browser reset is deployed, but token-bearing production UAT remains open. |
| AUTH_PUBLIC_CONFIRMATION_FALLBACK | PARTIAL | Browser confirmation fallback exists and passed operator UAT, but visual polish remains open. |
| AUTH_LIVE_AASA | FAIL | Live AASA is still missing on `join-folk.com`, but this does not block browser-only auth-email completion. |
| AUTH_EMAIL_IMPLEMENTATION | AUTHORIZED_UNDER_ACCEPTED_BROWSER_FIRST_PATCH_PLAN | Implementation may proceed under the accepted browser-first patch plan. |
| SOURCE_CONTROLLED_EMAIL_TEMPLATES | OPEN_REPRODUCIBILITY_GAP | Dashboard templates are live, but a source-controlled template authority remains open. |
| SENDER_AVATAR_BIMI_APPLE | DEFERRED_NON_BLOCKING | Sender avatar / BIMI / Apple Branded Mail remains deferred and is not a launch blocker. |
| AUTH_EMAIL_DOMAIN_OVERALL | ACTIVE_CLOSURE | The domain is not closed yet, but the final browser-first contract is accepted and implementation is active. |

See [AuthEmailStatusGates.md](AuthEmailStatusGates.md) for the canonical gate record.

## 37. Event Visual Status

EVENT-VISUAL-01 is now frozen at the decision layer, but implementation and release closure remain open.

| Gate | State | Notes |
|---|---|---|
| EVENT_VISUAL_PRODUCT_DECISION | DECIDED | Creator-facing event visuals are IMAGE xor VIDEO by accepted decision. |
| FEED_VIDEO_LOOP | OPEN_IMPLEMENTATION | Current feed player still initializes `loop = false`; bounded loop-only fix remains open. |
| HOST_PRO_VIDEO_UI | OPEN_IMPLEMENTATION | Current mobile UI shows video to all host tiers instead of host-plus-pro only. |
| HOST_PRO_VIDEO_BACKEND_ENFORCEMENT | OPEN_P0 | Backend currently proves event ownership but not host-plus-pro entitlement. |
| VIDEO_AUTOMATIC_THUMBNAIL | OPEN_P0 | Video events still need a canonical generated static thumbnail boundary. |
| PUBLIC_VIDEO_TRANSCODING | OPEN_P0 | No proven canonical public derivative pipeline exists yet. |
| RAW_MOV_PUBLIC_PLAYBACK | BLOCKED_FOR_FINAL_RELEASE | Raw MOV / HEVC / HDR input is not public-launch safe. |
| MOBILE_VIDEO_CREATE | PARTIAL_LEGACY_MODEL | Mobile still operates as poster image plus optional video. |
| DASHBOARD_VIDEO_CREATE | MISSING | Dashboard create flow remains image-only. |
| MOBILE_DASHBOARD_VISUAL_PARITY | OPEN | Both surfaces do not yet support the same canonical visual states. |
| POSTER_VIDEO_DOMAIN_OVERALL | OPEN | Decision is accepted, but parity, entitlement, and processing remain open. |

See [EventVisualStatusGates.md](EventVisualStatusGates.md) for the canonical gate record.

## 38. Release Completion Item07 Inventory Concurrency

Release Completion V1 Item07, `inventory race and concurrency proof`, is closed from the durable production and postverify evidence recorded in [Item07InventoryConcurrencyProofCloseout.md](Item07InventoryConcurrencyProofCloseout.md).

The canonical sellable-inventory field is `public.event_ticket_products_v1.capacity`, with numeric zero meaning sold out. `public.events.max_tickets_per_buyer` remains an independent per-buyer limit, and legacy `public.events.capacity` is excluded from canonical product-inventory arithmetic.

All six Item07 gaps are closed, all eight concurrency-proof criteria pass, migration `20260811100000` is durably applied and nonreusable, and Items04–06 remain closed. The postverify runner's missing marker was a local `MARKER_TEXT_DRIFT` false negative; preserved read-only evidence completed 12 of 12 facts with no failures.

The Golden Windows PowerShell harness, including the actual postverify SQL-to-FakePsql-to-runner marker contract, is mandatory for production-capable workflows in Items08–13.

The controlling launch ledger is now 7/13 closed. Item08, `push delivery device UAT`, remains the next existing item and was not started by the Item07 closeout.

## 39. Release Completion Item08 Push Delivery Device UAT

Release Completion V1 Item08, `push delivery device UAT`, is closed from the privacy-safe physical-device evidence recorded in [Item08PushDeliveryDeviceUATCloseout.md](Item08PushDeliveryDeviceUATCloseout.md).

The guarded production `push-dispatch → Expo → APNs` path returned `sent`, and a physical iPhone visibly received the exactly correlated notification while JoinFolk was terminated. The earlier manual `401 UNAUTHORIZED` was caused by submitting a displayed secret digest rather than the actual Vault secret; no production secret drift, authentication defect, rotation requirement, or configuration patch was proven.

The dispatcher reported two registered targets. Because no duplicate visible notification was observed and Item08 does not require single-token cardinality, this remains a non-blocking token-hygiene observation.

This closes the server-push device-visibility gate only. Separate local-reminder device acceptance and legacy RPC rollout gates remain governed independently, so the broader notification domain remains conditional.

The controlling launch ledger is now 8/13 closed. Item09, `auth email and dashboard recovery UAT`, is the next existing item and was not started by the Item08 closeout.

## 40. Post-Item08 Normal Push Pipeline Sanity

The scoped aggregate-only production observation `I08-NORMAL-PUSH-20260812T084103536Z-bc108cec` completed in a read-only transaction with explicit rollback. The cron was active with 1,440 successful and zero failed executions in the bounded 24-hour window, both due-backlog samples were zero, no in-flight or recent failed delivery existed, and a current successful batch response was observed.

The binding classification is `NORMAL_PUSH_PIPELINE_CURRENTLY_HEALTHY_PAST_OUTAGE_UNRESOLVED`. No current defect or repair requirement is proven; the historical outage root cause remains `UNRESOLVED_NON_BLOCKING`. Item08 remains closed and the launch counter remains 8/13.

## 41. Release Completion Item09 Auth Email and Dashboard Recovery UAT

Existing Item09, `auth email and dashboard recovery UAT`, is now active. Its accepted contract remains browser-first on `https://join-folk.com`: password recovery completes at `/auth/reset-password`, confirmation completes at `/auth/verified`, and `app.join-folk.com` is not an auth-email host.

The current blocker is `browser-first recovery UAT incomplete`. The scoped closure work is token-bearing browser reset UAT (valid, expired, invalid, already-used where distinguishable, and network failure), explicit post-success CTA behavior, dashboard sign-in with the recovered password, legacy-native recovery isolation, normal onboarding regression, and rollout-safe cleanup proof. No production mutation or cleanup is authorized by starting this UAT.

Substantial physical-iPhone UAT subsequently proved that the recovery email opens Safari rather than the installed app, browser password update succeeds, continuation remains explicitly user-controlled, the new password signs in through the browser/dashboard, and reuse of the consumed link fails safely. The remaining scoped defects were I09-S01 (no recovery entry on personal or host browser sign-in) and I09-S02 (invalid/expired recovery dead-end).

Those two browser-only defects are now repaired and deployed from clean production-branch commits: JoinFolk platform `5a16882584eecb4b82134cae7ee911c490c37ad0` and dashboard `239cad8979bcd14438ba4b2b476eafd00965e6ea`. Twelve focused deterministic gates pass, both production login surfaces expose the canonical recovery request, and `/auth/forgot-password` is live. No database, Auth configuration, AASA, mobile, onboarding, or general dashboard redesign change was made.

Item09 remains blocked only on the minimal post-patch operator recheck. Its gate is `ITEM09_SCOPED_PATCH_DEPLOYED_OPERATOR_RECHECK_REQUIRED`, blocker `MINIMAL_ITEM09_POSTPATCH_BROWSER_UAT_PENDING`, and next action `RUN_MINIMAL_ITEM09_POSTPATCH_BROWSER_UAT`. The launch counter remains 8/13 and Item10 has not started.

The hash-bound minimal operator recheck subsequently passed all nine browser-production observations. Item09 is closed at `ITEM09_AUTH_RECOVERY_PRODUCTION_CLOSED`; the launch counter is 9/13. No database connection or write was used for the closeout.

## 42. Release Completion Item10 Account Deletion and Data Retention

Existing Item10, `account deletion and data retention`, is now started from the controlling ledger and binds to LB-019 / RR-GAP-020 / BLR-007 and the existing [PP-03 Account Deletion / Data Request Decision Pack](../08_PatchPlans/PP03AccountDeletionDataRequestDecisionPack.md).

The narrow current-source check found no self-service account-deletion, erasure, data-export, or privacy-request implementation signal superseding the canonical evidence. PP-03 remains decision-first and expressly does not authorize code, SQL, production deletion, or export work.

The Item10 product model is now accepted: in-app self-service deletion control, domain-scoped minimum-necessary treatment, support-mediated export V1, and deferred self-service export. Blanket retention, a default 30-day grace rule, and deactivation-only deletion are rejected.

The subsequent read-only verification reviewed all 24 PP-03 domains. Two are structurally aligned, eight are partial, and fourteen have a current gap or unresolved behavior. No account-level deletion authority, deletion preflight/idempotency/audit contract, or support export workflow exists. Six exact high-risk treatment decisions and five definition-only production fact groups remain before a safe implementation graph can be designed. Item10 remains `IN_PROGRESS` at `ITEM10_DOMAIN_DELETION_IMPLEMENTATION_CONTRACT_BINDING_REQUIRED`; blocker `ITEM10_DOMAIN_TREATMENT_AND_PRODUCTION_DEFINITION_GAPS`; next action `RESOLVE_ITEM10_DOMAIN_TREATMENT_PARAMETERS_AND_PREPARE_MINIMAL_READONLY_PRODUCTION_FACT_BINDING`. Application and database patches remain unauthorized, and no production connection or write occurred.

The independently reviewed Item10 implementation was subsequently applied by production run `ITEM10-PRODUCTION-APPLY-V4-20260813T085518295Z-67026ca5`. The database migration committed and passed the frozen post-apply verifier; the account-deletion and support-export Edge functions were deployed, required web routes were verified, and the frozen mobile production update was deployed. The browser delivery defect found by the first disposable-account UAT was limited to account-deletion Edge CORS headers, repaired under exact source identity `8FA55AB465F6C7826B50CFFAE38360E5CCCC5CCB04A83EF93AE32E24EA14AFD5`, and verified by production preflight without a deletion request.

The final exact-UUID disposable-account UAT used Auth UUID `68092c3a-c7e6-4ea3-95d4-00ac34c88197`. The production self-service request was delivered exactly once, the server-side state machine completed every cleanup step, `auth_admin_delete=succeeded`, the terminal state was `completed`, the frozen Auth identity and its ordinary profile identities are absent, and all bounded event, venue, commerce, ticket, reservation, DM, and Storage reference counts remain zero. No other Auth user was deleted by this final retry.

Item10 is closed at `JOINFOLK_ITEM10_ACCOUNT_DELETION_DATA_RETENTION_PRODUCTION_VERIFIED_CLOSED`; the launch counter is 10/13 and Item11 is next. The non-empty financial-retention, DM-tombstone, Storage-delete, and sole-host branches were not exercised by the empty-account production UAT and remain covered by the accepted deterministic tests, independent review, and production verification evidence.

A non-blocking auditability follow-up remains: completed deletion evidence does not retain enough privacy-compatible pseudonymized correlation data to recover the deleted Auth UUID after terminal cleanup. `COMPLETED_DELETION_AUDIT_IDENTITY_GAP=true` and `AUDITABILITY_FOLLOWUP_REQUIRED=true`; this technical debt is recorded without silently reopening Item10.

See [Item10 Account Deletion and Data Retention Closeout](Item10AccountDeletionDataRetentionCloseout.md).

## 43. Release Completion Item11 Legal Pages, Terms, Privacy, Refund Policy

Item11, `legal pages, terms, privacy, refund policy`, has its product contract bound for D02-D12. The launch scope is Germany-first and free-only. JoinFolk is a platform facilitator; organizers and venues contract for and fulfill their own offerings. Paid commerce, payment fees, commissions, paid-currency promises, and a current refund engine are not part of launch. Versioned legal acceptance is required, the minimum-age product policy remains 13+ with an under-18 guardian-consent representation, external marketing use requires separate explicit opt-in, and account/content enforcement is limited to defined Terms or safety violations plus operational necessity with support-mediated review.

D01 remains intentionally unbound because the legal entity is not yet formed. The planned initial form, `UG (haftungsbeschränkt)`, and target formation window, early November 2026, are planning facts only and MUST NOT be presented as current operator identity. Public App Store release before actual entity formation is blocked; canonical pre-release/TestFlight/EAS engineering may continue. The actual entity name, form, registered address, jurisdiction, registration/VAT status, legal contact, and effective operator status must come from formation evidence.

Entity-independent local preparation is complete: paid purchase surfaces remain guarded off; contradictory absolute no-refund copy is removed locally; D09/D10 product-level copy is aligned locally; age behavior is consistent; and a local-only versioned legal-acceptance schema/client foundation is prepared with exact subject binding, document/version/context/timestamp persistence, idempotency, fail-closed configured-version enforcement, and no fabricated approved version. No migration, source, or legal content from this work is deployed.

Item11 is parked at `ITEM11_LEGAL_ENTITY_MATURITY_TRIGGER_WAIT` with status `BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW`. Items01-10 remain closed; Item12 may proceed independently. When formation evidence exists, resume from [Item11 Legal Pages, Terms, Privacy, Refund Policy](Item11LegalPagesTermsPrivacyRefundPolicy.md), beginning at Phase 1 rather than restarting discovery.

## 45. Release Completion Item12 CI Build and Typecheck Baseline

Item12, `CI build and typecheck baseline`, is CLOSED. Deterministic lockfile installs, strict typechecks, and canonical non-release builds pass for the platform, independent nested mobile repository, public web, and organizer dashboard. Verification-only GitHub workflows now bind those commands without production secrets, deployment jobs, or masked failures. Local validation executed 12 commands with 12 exit-zero results; remote GitHub Actions was not run and is not required for this closure.

The controlling launch ledger is 11/13 closed with 2 remaining. Item11 remains `BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW`; its maturity contract and local-only acceptance foundation are preserved. Item13 is ready only under a separate gate. See [Item12CIBuildTypecheckBaseline.md](Item12CIBuildTypecheckBaseline.md).
## 46. Release Completion Item13 Cross-Repo Deployment and Source-Root Provenance

Item13, cross-repo deployment and source-root provenance, is CLOSED. Canonical production roots are now bound per surface: public web is C:\dev\hostos\apps\web; dashboard is C:\dev\joinfolk-web\dashboard; mobile is the independent nested repository C:\dev\hostos\apps\mobile; database migrations are only C:\dev\hostos\supabase\migrations; and Edge Functions are only C:\dev\hostos\supabase\functions.

The fail-closed validator rejects wrong repositories, the platform root as a mobile deploy source, staging/evidence/quarantine inputs, alternate Cloudflare roots, unknown Supabase targets, unbound identities, and modified tracked deployment inputs. Its 20-case offline suite passes. Item12 CI remains verification-only and contains no deployment command.

The canonical account-deletion Edge source had regressed locally to its pre-CORS bytes while production contained the accepted repair. Item13 restored only the already deployed CORS delta, producing exact SHA-256 8FA55AB465F6C7826B50CFFAE38360E5CCCC5CCB04A83EF93AE32E24EA14AFD5; 14 targeted CORS tests and Deno check pass. No production deployment, connection, migration, or write occurred.

Current source-ahead states are explicit: platform/database include parked Item11 local-only work, dashboard contains later local source, and mobile contains later local source. Public web and Edge are aligned with known production evidence. None of these classifications fabricates a deployment.

The controlling ledger is 12/13 closed with one remaining. Item11 remains BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW, Item12 remains closed, and Item11 work does not resume until its recorded maturity trigger is satisfied. See Item13CrossRepoDeploymentSourceRootProvenance.md.

## 47. Launch Completion V2 Product Surface and Runtime Truth Map

The one-time Launch Completion V2 truth map is frozen at 8264923282725F18753D099A945748AE5D8B294A76038D11A0C2DF01B22C0D7E. It adds the operator's product/runtime/UX/UI/public-surface/lint/taxonomy bar without reopening Release Completion Items 01-10, 12, or 13 and without invalidating parked Item11.

The baseline contains 116 launch-relevant surfaces (83 source-traced complete, 6 functionally broken, 13 UX incomplete, 8 UI incomplete, and 6 missing required surfaces), 46 capability nodes (25 connected, 5 broken, 6 missing UI, 3 unresolved, and 7 internal-only), and 33 stable issues: 8 P0, 17 P1, 4 P2, and 4 P3. Source-traced completion is not a production UAT claim.

The initial P0 wave binds the observed City Memory Wall and free-ticket wallet failures plus the discovered profile-visibility ACL/client mismatch and the open event-video contract. The seat architecture follows in V2-02. Security/performance snapshot warnings remain unadjudicated until separately authorized production read-only rebinding; they must be fixed or intentionally hash-bound, not blindly zeroed.

Use LaunchCompletionV2ProductSurfaceRuntimeTruthMap.md and the machine-readable V2 ledger. Do not repeat the broad audit. Item11 remains BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW. TECHNICAL_PRODUCT_LAUNCH_READY and PUBLIC_LAUNCH_READY remain separate; public readiness cannot pass while Item11 is blocked.

Current gate: JF_LAUNCH_COMPLETION_V2_WAVE_01_P0_FUNCTIONAL_INTEGRITY_READY. The next action is a separate Wave V2-01 gate; it was not started by this baseline.

## 48. Launch Completion V2 Wave01 PD-006 / Event Visual Local Completion

PD-006 is operator-accepted and bound: new JoinFolk event videos use the managed Cloudflare Stream pipeline. The launch output contract is H.264 SDR, maximum 1080p, provider-generated thumbnail, managed streaming playback, and a downloadable MP4 derivative. Upload is direct creator-to-Stream through a one-time server-provisioned URL; no provider credential is permitted in a web or mobile client.

`EVENT-VISUAL-001` is locally remediated and awaits a separately authorized scoped production release and UAT. The local architecture uses an authenticated event-video lifecycle function, a distinct signature-verified webhook function, service-role-only provider-state persistence, bounded polling recovery when the webhook is delayed or missed, readiness only after thumbnail/playback/MP4 convergence, retryable provider deletion, and legacy raw-video rendering compatibility. The creator sees upload/processing/ready/failure product states without provider terminology. No provider call, production connection, database write, migration apply, or deployment occurred.

Cloudflare Stream is not yet production-active. Production enablement remains blocked on the intended provider account and owner binding, plan/cost approval, least-privilege API token, webhook secret and callback registration, the hash-bound migration/functions/mobile release projection, provider smoke testing, disposable event-video lifecycle/delete UAT, and the Item11 processor/DPA review at legal-entity maturity. Item11 remains `BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW`.

All four Wave V2-01 assigned P0s now have local remediation and require production verification. The next gate is a hash-bound scoped Wave01 production release projection that excludes unrelated parked Item11 source-ahead work. Wave V2-02 has not started.

## 49. Launch Completion V2 Wave01 Scoped Release Projection Freeze

Wave V2-01 remains locally closed at 4/4 assigned P0 remediations; every issue remains `LOCAL_REMEDIATION_PASS_PRODUCTION_VERIFY_REQUIRED`. No production verification is claimed.

The production release source is frozen as canonical-repository Git refs built from the immutable Item10 production bases, never from the source-ahead development heads. Two safe release units are defined: a non-video unit for `FUNC-MEMORY-001`, `FUNC-TICKET-001`, and `PRIVACY-PROFILE-001`; and a full Wave01 Event Visual roll-forward that preserves the non-video mobile changes while adding `EVENT-VISUAL-001`. The grouping reflects the whole-bundle EAS update boundary and prevents later issue-only bundles from overwriting earlier remediations. Web has no Wave01 delta and requires no release unit.

Parked Item11 commits and files, Item12 CI-only changes, Item13 tooling, unrelated tests, evidence, scratch, and later-wave work are absent from the projected trees. The profile ACL and Event Visual migrations are separate files; the Event Visual migration contains no Item11 legal-acceptance schema. Both projected trees were generated twice from the same declared inputs with identical results, and projected typechecks, platform builds, unsigned Android exports, and 55 targeted tests pass.

Cloudflare Stream production enablement remains operationally unbound: Stream/account ownership, plan/cost approval, least-privilege API token, webhook signing secret, and provider callback registration still require operator action. The callback code route, server-authorized direct upload, bounded polling recovery, and retryable delete propagation are implemented locally. Explicitly authorized pre-release technical testing may proceed later under an operator-controlled account, but public launch legal/DPA processor binding remains incomplete while Item11 is blocked.

This freeze grants no production authority. Database/Edge/mobile deployment and production UAT require a subsequent explicit authorization bound to the frozen manifest hashes. No production connection, migration apply, Edge deployment, Cloudflare call, EAS update, or production UAT occurred, and Wave V2-02 has not begun.

## 50. Launch Completion V2 Wave01 Non-Video Production Partial State

The hash-bound non-video authorization was consumed. Its exact production prewrite passed, and the sole authorized profile-visibility migration committed and passed immediate read-only postverification. Item11 and Event Visual remained excluded; no Edge, web, Cloudflare, or unrelated migration deployment occurred.

The EAS phase failed closed before publication because the read-only production-branch prelist was invoked outside the frozen mobile project working directory. No EAS update was sent, and the three UAT contracts were not executed. The gate is single-attempt, so no retry occurred. All three non-video issues remain `LOCAL_REMEDIATION_PASS_PRODUCTION_VERIFY_REQUIRED`. A separate explicit EAS-only continuation authorization is required and must not rerun the committed migration. See `10_Status/Wave01NonVideoProductionPartialState.md`.
