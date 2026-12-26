# Wave V2-01 Non-Video Production Partial State

The hash-bound `V2-01-RU-NON-VIDEO` authorization was consumed on 2026-08-14. The production read-only prewrite guard passed against Supabase project `nufwrcqjiwbtydgcsukv`, including the exact profile-function preimage, the bound free-ticket issuance hash, the subject-scoped Wallet RPC hash and ACL, and the Item11/Event Visual exclusions.

Exactly one authorized database migration committed: `20260813220500_v2_wave01_profile_visibility_self_service_acl_v1.sql` at SHA-256 `5BD0F9DE6CECAF28BF086C9F50DB3EE13081923F256BC190078AA8660F01BDFF`. Immediate read-only postverification passed. No Edge function, Event Visual function, Cloudflare call, web deployment, or unrelated migration was executed.

The EAS phase failed closed before publication because its production-branch prelist command was invoked outside the frozen mobile project working directory. No EAS update was sent and no update-group ID was created. The gate is single-attempt, so the operation was not retried. The three production UATs were not started because the frozen mobile projection was not released.

`FUNC-MEMORY-001`, `FUNC-TICKET-001`, and `PRIVACY-PROFILE-001` therefore remain `LOCAL_REMEDIATION_PASS_PRODUCTION_VERIFY_REQUIRED`; no production closure is claimed. Event Visual remains excluded and provider-configuration blocked. Any continuation requires a new explicit EAS-only authorization and must not rerun the already committed database migration.
