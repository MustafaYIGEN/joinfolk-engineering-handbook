# Wave 10P Local Product and Claim/Transfer Patch Chain

Status: `DRAFT_PENDING_PRODUCTION_VERIFICATION`

Wave 10O approved local patch preparation only. Production apply, runner creation, UI finalization and release completion remain blocked.

## Corrected product table posture

`public.event_ticket_products_v1` has RLS enabled with zero policies. This is default-deny for anon/authenticated direct DML, not disabled RLS. Wave 10P adds explicit direct DML revokes for `PUBLIC`, `anon` and `authenticated`; `service_role` DML remains an explicitly recorded residual until all internal callers are inventoried and moved behind canonical RPC/internal authority.

## Local chain

- `20260805230000_wave10p_product_entrypoint_dml_containment_v1.sql` adds the exact dashboard-compatible v3 signature, guarded v1/v2 wrappers, an inaccessible internal helper and direct-DML containment.
- `20260805230100_wave10p_claim_transfer_lineage_lock_repair_v1.sql` applies the shared event mutation lock first, rejects fresh productless claims, preserves only explicit legacy lineage, adds nullable claim seat lineage and makes claim retries deterministic.
- `20260803100000_p0_ticket_product_area_mapping_invariant_v1.sql` is preserved byte-for-byte under `_quarantine_wave10p` and is not in the selected migration list because its v3 body lacked the current server authority guards.

## Canonical invariants

Product creation requires a positive `events.max_tickets_per_buyer`; product capacity is distinct from that buyer limit; `max_per_buyer` is nullable or positive; claim/transfer does not consume recipient quota or release original-buyer quota; no first-active-product fallback is permitted.

The chain is local-only and requires independent body review, exact production prechecks, service-role caller closure and an explicitly atomic apply sequence before any production authorization.