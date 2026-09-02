# Current Handoff - JoinFolk V1 Production Release Preflight

## RELEASE_CANDIDATE

RC_ID=JOINFOLK_V1_RC_V2_20260903. RC_BINDING=PASS. Owner-product completeness, filesystem authority, local validation, and the exact Web/Mobile/Platform/Handbook authorities remain accepted. No local product work was reopened.

- Web: `2629b51e36329cc92d1a423d2e853a1f7e6397c2` / `bedcce89e453b021089100399e277892b5721a8f`.
- Mobile: `e3cfc23cfb76abe94c8a96937b8af3625149e644` / `75d8b570bbabb3c0637637407697cbfec6a0794c`.
- Platform: `8befe24301558f5e7685d3b7a222c8a41cf1dd5e` / `25bcfeef733eb4f5900535fe925ec2a3f9d173c0`.
- RC manifest SHA256: `9A45B7CF0DB0D0A6F55433777135FC757F773C5F8EE7610F14C36E2920FA8A19`.

## PRODUCTION_PREFLIGHT_STATE

TECHNICAL_PRODUCTION_PREFLIGHT=FAIL and PRODUCTION_EXECUTION_READY=NO because required fresh production authority is unavailable, not because of a reproduced local RC defect.

- Production DB read-only catalog authority: UNAVAILABLE. The accepted Model-B verifier is intentionally revoked/not credentialed in this process; no password or database token is stored or requested in chat. Current migration head, six-migration absence/equivalence, schema drift, RLS/RPC ACL state, aggregate data compatibility, and backfill need are therefore UNKNOWN.
- Supabase Advisor: OWNER_READONLY_EXPORT_REQUIRED. No Supabase Management API token/CLI session is present. Historical Advisor output is not promoted as current.
- Cloudflare: public Web and Dashboard roots return HTTP 200 through Cloudflare, but `wrangler pages deployment list` cannot authenticate without a scoped read-only token. Current deployment commit/ID and exact rollback deployment remain UNKNOWN.
- EAS/TestFlight: read-only authority PASS. Build 24 is the highest observed finished iOS build; build 25 is available and remains recommended. No upload occurred.

## MIGRATION_PRECONDITION_STATE

All six immutable RC migrations remain hash-bound and locally validated, but each production precondition is `BLOCKED_UNKNOWN` until the live catalog snapshot proves it is `SAFE_TO_APPLY`, `ALREADY_SATISFIED`, or `CONFLICT`. No migration was applied.

## LEGAL_HOLD

LEGAL_RELEASE_HOLD=OPEN. Fresh HTTP inspection shows the deployed localized Terms and Privacy routes return 200 but contain explicit placeholder bodies; canonical RC source contains the same placeholder bodies and no complete Impressum authority. Therefore `PUBLIC_PRODUCTION_DEPLOYMENT_BLOCKED_BY_LEGAL_HOLD=YES`. This is a technical exposure fact, not legal advice or approval.

## PRODUCTION_ACTIONS

PRODUCTION_DB_APPLY_PERFORMED=NO. PRODUCTION_WEB_DEPLOY_PERFORMED=NO. TESTFLIGHT_UPLOAD_PERFORMED=NO. No Supabase or Cloudflare mutation occurred.

## OWNER_ACTION_REQUIRED

1. Provision a fresh temporary hardened Model-B read-only verifier per the existing Handbook runbook, securely enter its password into the approved hash-bound `psql` runner, and revoke it immediately after capture. Do not paste credentials into chat or evidence.
2. Provide a fresh Supabase Advisor Security/Performance JSON export for project `nufwrcqjiwbtydgcsukv`, or inject a scoped Management API token at runtime into the existing GET-only exporter.
3. Inject a scoped Cloudflare Pages read-only API token at runtime so deployment ID/commit/domain and rollback target can be listed for `joinfolk-web` and `joinfolk-dashboard-live`.
4. Supply owner-approved legal entity data, Terms, Privacy, Impressum, document versions/acceptance policy, and cookie/SDK consent conclusion before public deployment.

## NEXT_EXACT_ACTION

`OWNER_RESOLVE_EXACT_PREFLIGHT_BLOCKER`. Then rerun only the fresh DB/Advisor/Cloudflare/legal portions against this same RC and, if clean, request explicit production execution authorization.

## EVIDENCE

`C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1`

## DO_NOT_REPEAT

Do not rebuild or change the RC, apply migrations, deploy Web, upload TestFlight, infer live catalog state from source, reuse stale Advisor output, or treat HTTP 200 as deployment-identity/rollback proof. Do not publish placeholder legal content.
