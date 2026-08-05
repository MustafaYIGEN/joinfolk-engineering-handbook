# Wave 10T - Production Runner Preparation

Status: `TRANSACTION_MODEL_BLOCKED`

Wave 10S independently approved preparation for the exact chain:

1. `20260805230000_wave10p_product_entrypoint_dml_containment_v1.sql`
2. `20260805230100_wave10p_claim_transfer_lineage_lock_repair_v1.sql`
3. `20260806010000_wave10r_service_role_product_dml_revoke_v1.sql`

Wave 10T prepared hash-pinned tooling, a fixed selected-input manifest, a fixed psql include bundle, rollback references, FakePsql tests and an invalid non-authorizing authorization template. No production connection, password prompt, production SQL, migration apply or valid authorization occurred.

The selected migration files each own an explicit `BEGIN`/`COMMIT`. The current chain therefore requires ordered multiple transactions. Migration-history recording cannot be proven atomic with all three applies without editing the approved migration files or accepting unproven partial-apply semantics. The runner refuses `ExecuteProduction` until this transaction/history contract is repaired and independently reviewed.

UI Finalization, release completion and cleanup remain pending. Future-agent contract remains `DRAFT_PENDING_PRODUCTION_VERIFICATION`.