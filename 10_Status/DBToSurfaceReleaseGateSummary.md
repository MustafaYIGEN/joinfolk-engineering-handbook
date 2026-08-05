# DB-to-Surface Release Gate Summary

## 1. Metadata

- Status: Draft
- Version: 0.3
- Owner: Mustafa / JoinFolk
- Last reviewed: 2026-07-16
- canonical: false

## 2. Purpose

This record summarizes the binding release-gate state for the JoinFolk DB-to-surface audit.

## 3. Gate Summary

| Gate | State | Notes |
| --- | --- | --- |
| PROD_FUNCTION_AUTHORITY_BASELINE | OPEN | Wave 02 ACL export is complete and waves `09` and `10c` materially improve family certainty, but several P0 families remain unresolved. |
| PROD_OBJECT_INVENTORY_COMPLETENESS | OPEN | Wave 01 raw exports remain missing canonically. |
| PROD_RUNTIME_EVIDENCE | PASS_WITH_LIMITATIONS | table runtime evidence exists; `pg_stat_statements` evidence exists; `pg_stat_user_functions` is expected zero because `track_functions = none`; zero observation is not non-use proof. |
| PROD_VERSIONED_RPC_EVIDENCE | PASS | wave `09` family evidence is confirmed; raw normalization remains open but execution is not pending. |
| PROD_PRIORITY_CONTRACT_EVIDENCE | PARTIAL | `10a` through `10g` are confirmed, with `10d` through `10g` now `COMPLETE_VALIDATED`; `10h` through `10j` remain pending. |
| PAYMENT_AUTHORITY_MARK_ORDER_PAID_V1 | APPLIED_AND_VERIFIED / CLOSED | Client execution of `public.mark_order_paid_v1(uuid)` was contained by platform commit `35dc24ba` and migration `20260716013000_p0_mark_order_paid_client_containment`; production final ACL is PUBLIC=false, anon=false, authenticated=false, service_role=true explicit. Function body remained unchanged and exact remote migration history was verified. |
| CHECKIN_LEGACY_COMPATIBILITY | APPLIED_AND_VERIFIED / CLOSED | Legacy client EXECUTE was contained by `745b5846` / `20260716013100_p0_legacy_checkin_client_containment`; exact body and final ACL were verified. Current scanner RPCs were not changed, and legacy `event_tickets` was not merged with `tickets`. |
| PURCHASE_RPC_CANONICALIZATION | BLOCKER | Legacy `v3`, both `v4` overloads, and `v5` client execution are closed separately. Overall canonicalization remains blocked by the open replay/idempotency, inventory concurrency, section-price authority, gift-contract parity, and remaining purchase-authority gates listed below. |
| PURCHASE_LEGACY_DIRECT_ISSUANCE_SURFACE | APPLIED_AND_VERIFIED / CLOSED | Commit `aff0c2a` removed the active v3 fallback; canonical migration `20260716013200_p0_purchase_legacy_client_containment` narrowed legacy direct issuance to service_role and retained authenticated/service_role commerce order creation. Production dry-run, postcondition, history reconciliation, reserved-seat and standing UAT passed. |
| COMMERCE_ISSUANCE_REPLAY_GAP | P0 / OPEN | Separate from legacy client containment. |
| INVENTORY_RACE_RISK | P0 / OPEN | Separate from legacy client containment. |
| SECTION_PRICE_AUTHORITY_GAP | OPEN | Separate from legacy client containment. |
| GIFT_COMMERCE_CONTRACT_DRIFT | OPEN | Separate from legacy client containment. |
| RESERVATION_RPC_CANONICALIZATION | BLOCKER | All three reservation exact signatures are live; reservation function names are observed, but exact `create_reservation_v2` overload-level runtime use remains unresolved. |
| SEARCH_USERS_CALLER_DRIFT | CLOSED / NOT_ACTIVE_RUNTIME | Runtime ownership was reconciled. Mobile active source uses `search_users_v2` and passed operator-attested UAT; dashboard and web actual package roots have no search caller; the stale `search_users_v1` reference belonged to an inactive root source copy. No production database or source patch was required. |
| DM_CONTRACT_STRUCTURE | PASS | `10d` through `10g` are `COMPLETE_VALIDATED`: exact live DM relations, eight RPC signatures, twelve authenticated-only table policies, and RI-only trigger inventory are now production-backed. |
| DM_BODY_AUTHORIZATION | PASS | `11a` is `COMPLETE_VALIDATED`: all eight exact live DM RPC bodies were reviewed in production, all explicitly acquire `auth.uid()`, reject unauthenticated callers, use fixed `search_path = public`, and contain no dynamic SQL. No confirmed body-authorization vulnerability was found. |
| DM_STATIC_CALLER_PARITY | PASS_WITH_NOTES | Mobile and dashboard active callers match the reviewed production bodies. Wrapper-only `dm_archive_conversation_v1` and `dm_delete_message_v1` have no confirmed active UI caller; direct `dm_participants` reads still exist; some wrappers may run before explicit session resolution; fail-soft wrappers can hide auth errors. These are stabilization notes, not blockers for exact anon containment. |
| DM_BODY_AND_AUTHORITY_REVIEW | CLOSED | Exact live body review and caller-body parity review are complete. The review remains closed and is not reopened by the containment closure. |
| DM_ANON_EXECUTE_CONTAINMENT | APPLIED_AND_VERIFIED | Migration `20260714223000_p0_dm_anon_execute_containment` from commit `40e804b6` is applied and present in remote migration history. Exact ACL postcondition is PASS 8/8: anon false, authenticated true, service_role true, PUBLIC false. Mobile and dashboard authenticated operator-attested manual UAT: PASS; rollback was not used. |
| PUSH_FINAL_CONTRACT_CLOSURE | OPEN | cron job linkage is confirmed; `10h` through `10j` remain pending. |
| STORAGE_BUCKET_RAW_EXPORT_HYGIENE | OPEN | Production bucket state is result-confirmed, canonical raw `06a` remains missing, and no storage mutation is authorized. |
| REALTIME_PRODUCT_CONTRACT | DECIDED | `POLLING_FIRST_V1`; launch non-blocking; realtime is post-launch only. |
| PRUNING_AUTHORIZATION | BLOCKED | Runtime evidence exists, but no candidate has completed an approved deprecation observation window and no removal is approved. |

## 4. Current Outcome

PASS:

- service-only posture is already live for `_issue_tickets_from_order_v1`, `confirm_order_payment_v1`, `expire_stale_orders_v1`, `checkin_ticket_v2_unsafe`, and the push outbox worker functions
- DM base tables are RLS-enabled with authenticated policies
- push outbox table is RLS-enabled and service-role scoped
- runtime evidence exists and confirms positive usage for purchase family function names, reservation function names, legacy and v2 check-in names, `search_users_v2`, and the DM family
- versioned RPC family split is confirmed
- V1 live-update authority is decisively polling-first

OPEN:

- canonical raw export hygiene remains incomplete for waves `01`, `06a`, `07`, `08`, `09`, and `10a` through `10c`
- storage bucket raw export hygiene remains open
- push final contract closure remains P1 open pending `10h` through `10j`

BLOCKER:

- payment authority review
- legacy check-in compatibility containment is closed; future legacy-object removal is a separate dependency, data-retention, and pruning decision
- purchase family exact-signature canonicalization
- reservation family exact-signature canonicalization
- DM anon execute containment is applied and verified

RISK:

- archive/delete wrappers have no confirmed active UI callers; direct `dm_participants` reads remain; some wrappers may execute before explicit session readiness; fail-soft wrappers may obscure authentication errors. These remain non-blocking stabilization notes, not reopened body-authorization or caller-parity blockers.
- purchase and reservation runtime evidence is name-level rather than exact overload-level
- ROOT_DUPLICATE_SOURCE_PRUNING is P1 / DEFERRED: root app/lib copies may be stale, but they must not be deleted without a dedicated repo-topology and deployment-ownership audit; this is not an active launch blocker.

DECISION REQUIRED:

- none in this evidence-reconciliation wave

## 5. Next Authorized Audit Action

The next authorized audit actions are:

1. normalize existing raw Downloads evidence into canonical exports where available for `08c`, `08f`, and `09`
2. normalize or capture result-confirmed but raw-missing evidence for `07d` and `10a` through `10c`
3. preserve the closed DM containment record without reopening body authorization, caller parity, or service_role minimization
4. execute `10h` through `10j`
5. run the polling-contract technical verification wave

No implementation wave is authorized before those remaining evidence gaps are reviewed.

## Wave 10G corrective chain repair

- Status: BLOCKED - local corrective chain reconstructed; production apply remains unauthorized.
- Classification: `JOINFOLK_WAVE10G_ROLLBACK_OR_BASELINE_BINDING_INSUFFICIENT`
- Evidence: `C:\dev\joinfolk-evidence\joinfolk-finalization-master\run_20260804_233957\waves\10G_CORRECTIVE_CHAIN_CONCURRENCY_IDEMPOTENCY_REPAIR`
- Repairs: shared event mutation lock, nullable lifecycle authorization, atomic lifecycle dual-write, canonical commerce normalization, SHA256 idempotency fingerprint/conflict path, persisted active-mobile purchase intents.
- Blockers: Wave 10D did not capture the exact lifecycle ACL set required for hash-bound rollback; full capacity-mutating path inventory remains separate.
- Production SQL/write/apply: none.
- UI Finalization: blocked.
- Runtime concurrency/rollback PASS: not claimed.
