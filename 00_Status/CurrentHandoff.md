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

## OWNER_ASSISTED_READONLY_RESOLUTION

A visible secure local prompt was launched on 2026-09-03, but no credential input was completed and no sanitized capture file was produced. The managed Codex window was stopped cleanly. No credential was captured, persisted, printed, or placed in chat, and no production connection or mutation occurred.

A self-contained retry mechanism is prepared at `C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\owner-assisted-readonly-resolution-v1\Run-OwnerAssistedReadonlyCapture.ps1`. It uses the existing Model-B runbook boundary, forces PostgreSQL `default_transaction_read_only=on`, uses `BEGIN READ ONLY`, rejects privileged DB usernames, performs only aggregate/catalog SQL, calls Supabase Advisor and Cloudflare through GET-only APIs, persists sanitized response data only, and clears process-scoped secrets.

Run it in an owner-controlled local PowerShell window after provisioning the temporary hardened Model-B verifier:

`powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\owner-assisted-readonly-resolution-v1\Run-OwnerAssistedReadonlyCapture.ps1"`

Enter credentials only into that local masked prompt. Do not paste them into chat, source, Handbook, evidence, or command arguments. When the script reports completion, tell the next Codex session only `capture complete`; it must read the sanitized files under the adjacent `capture` directory and resume only the blocked DB/Advisor/Cloudflare determinations.
## TEMPORARY_MODEL_B_VERIFIER_LIFECYCLE

PROGRAM=JOINFOLK_V1_TEMPORARY_MODEL_B_VERIFIER_PROVISION_AND_CAPTURE_V1 remains BLOCKED because the managed Codex GUI did not surface the secure input window. The exact child process was stopped; no lifecycle result, verifier safety record, or capture artifact was produced. No credential was captured or persisted. Because fresh DB authority was not available after the interrupted prompt, current production role state remains UNKNOWN and must be verified by the owner-controlled run before any release action.

The bounded lifecycle runner is `C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\temporary-model-b-verifier-provision-and-capture-v1\Run-TemporaryModelBVerifierLifecycle.ps1`. It uses the historical role `jf_pp01_verifier_20260707`, the recorded Model-B attributes, exact metadata and aggregate-read grants only, `default_transaction_read_only=on`, `BEGIN READ ONLY`, GET-only Advisor/Cloudflare reads, and a `finally` revocation path that sets `NOLOGIN`, removes the password, and removes temporary grants. It performs no application/schema migration/data/Web/TestFlight mutation.

Run from an owner-controlled local PowerShell window:

`powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\temporary-model-b-verifier-provision-and-capture-v1\Run-TemporaryModelBVerifierLifecycle.ps1"`

Enter secrets only into its masked prompts. After it reports `Final lifecycle status: PASS` and `Verifier revoked/disabled: PASS`, tell Codex only `capture complete`.
## MODEL_B_RUNNER_PATCH_20260903

ROOT_CAUSE=PUBLIC_SCHEMA_USAGE_REGRANT_WITHOUT_GRANT_OPTION. Fresh owner-supplied read-only catalog evidence proves all five aggregate-read target tables have RLS enabled; `public` is owned by `pg_database_owner`, PUBLIC already has USAGE, and `postgres` has USAGE without grant option. The local lifecycle runner now grants schema USAGE only on owner-controlled `supabase_migrations` and `extensions`; it does not alter the `public` schema ACL.

Patched runner: `C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\temporary-model-b-verifier-provision-and-capture-v1\Run-TemporaryModelBVerifierLifecycle.ps1`, SHA256 `7274B87731EF82194B530E31A420D5D12D3E5455A1C677A75643263A6FC540A0`. The second reproduced root cause was `POWERSHELL_C_STYLE_BACKSLASH_IDENTIFIER_ESCAPING_GENERATED_INVALID_PSQL_COMMAND`: every SQL identifier path now interpolates one PostgreSQL-safe `$QuotedRoleName`; literal `\"` occurrence count is zero. PowerShell syntax, secret-redaction fixtures, and credential-free generated-SQL CREATE/ALTER/GRANT/REVOKE/DROP shape tests pass. Failure handling remains hardened: it marks an existing or newly created role as lifecycle-touched immediately, independently rechecks role existence during every credentialed cleanup path, forces `NOLOGIN`/password invalidation and grant removal when present, and surfaces only secret-redacted provisioning stderr.

Current owner-observed verifier state is safe and dormant: `rolcanlogin=false`, no elevated attributes or bypass, no inheritance, and the historical read-only settings remain. No production command or credential request was executed during this patch.

Owner rerun command:

`powershell.exe -NoProfile -ExecutionPolicy Bypass -File "C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1\temporary-model-b-verifier-provision-and-capture-v1\Run-TemporaryModelBVerifierLifecycle.ps1"`
## OWNER_ACTION_REQUIRED

1. Provision a fresh temporary hardened Model-B read-only verifier per the existing Handbook runbook, securely enter its password into the approved hash-bound `psql` runner, and revoke it immediately after capture. Do not paste credentials into chat or evidence.
2. Provide a fresh Supabase Advisor Security/Performance JSON export for project `nufwrcqjiwbtydgcsukv`, or inject a scoped Management API token at runtime into the existing GET-only exporter.
3. Inject a scoped Cloudflare Pages read-only API token at runtime so deployment ID/commit/domain and rollback target can be listed for `joinfolk-web` and `joinfolk-dashboard-live`.
4. Supply owner-approved legal entity data, Terms, Privacy, Impressum, document versions/acceptance policy, and cookie/SDK consent conclusion before public deployment.

## NEXT_EXACT_ACTION

Run the owner-controlled temporary Model-B lifecycle command above. Require `Final lifecycle status: PASS` and `Verifier revoked/disabled: PASS`, then report only `capture complete`; resume only the blocked DB/Advisor/Cloudflare determinations.

## EVIDENCE

`C:\dev\joinfolk-evidence\jf-v1-production-release-preflight-v1`

## DO_NOT_REPEAT

Do not rebuild or change the RC, apply migrations, deploy Web, upload TestFlight, infer live catalog state from source, reuse stale Advisor output, or treat HTTP 200 as deployment-identity/rollback proof. Do not publish placeholder legal content.
