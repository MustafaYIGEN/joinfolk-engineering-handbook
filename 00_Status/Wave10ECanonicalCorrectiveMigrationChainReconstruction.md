# Wave 10E Canonical Corrective Migration Chain

Status: `JOINFOLK_WAVE10E_CANONICAL_CORRECTIVE_CHAIN_READY_FOR_INDEPENDENT_REVIEW`

Wave 10D production readonly evidence is authoritative for this reconstruction. Production project `nufwrcqjiwbtydgcsukv`, PostgreSQL 17.6, and `verify-full` readonly identity were verified. No Wave 10E production SQL, migration apply, or write was performed.

## Disposition

- The missing `20260805100000_c49_db_rls_security_hardening_v1.sql` was not recreated. Its provenance remains `MIGRATION_NEVER_COMMITTED_REPORT_INCORRECT`.
- `20260805120000_c49_event_lifecycle_hardening_v1.sql` was preserved byte-for-byte under `_quarantine_wave10e` and superseded by `20260805170000_canonical_event_lifecycle_replacement_v1.sql`.
- `20260805140000_c49_idempotency_unique_index_v1.sql` was preserved byte-for-byte under `_quarantine_wave10e`; its production effect is already present and must not be replayed.
- `20260805150000_c49_idempotency_namespace_hardening_v1.sql` was preserved byte-for-byte and superseded by `20260805171000_canonical_commerce_idempotency_replacement_v1.sql`.
- `20260805160000_c52_ticket_status_check_constraint_v1.sql` was preserved byte-for-byte and rejected because it omits `revoked` and admits unproven statuses.

## Apply Gate

The corrective chain is local-only and ready for independent review. Production apply remains pending. The lifecycle ACL must be captured by the Wave 10E precheck package before apply because the Wave 10D lifecycle function-result query did not include the current function ACL. Any body, overload, owner, search_path, ACL, index, column, or data-distribution drift fails closed.

Purchase canonicalization, reservation canonicalization, push closure, and missing Wave 06 RLS provenance remain separate blockers and are not included in this chain.
