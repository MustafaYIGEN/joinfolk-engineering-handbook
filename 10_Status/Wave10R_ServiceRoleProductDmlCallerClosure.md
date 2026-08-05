# Wave 10R â€” Service-Role Product DML Caller Closure

Status: `DRAFT_PENDING_PRODUCTION_VERIFICATION`

Wave 10Q's residual `UNKNOWN_ACTIVE_CALLER` bucket was reconciled against the active HostOS, active mobile, dashboard/web, Edge Function, CI/CD, operational-tool and migration surfaces.

## Result

- Active dashboard product writes use `upsert_event_ticket_product_v3` through the canonical RPC boundary.
- Active mobile and browser clients contain no service-role credential or direct product-table DML path.
- `send-test-push` and `push-dispatch` use service-role clients only for push/notification surfaces; they have no reachability to `public.event_ticket_products_v1`.
- Product-table writes found in tracked SQL are controlled migration-only or quarantined historical artifacts.
- No `UNKNOWN_ACTIVE_CALLER` remains in the product-table caller inventory.

## ACL disposition

Production evidence records RLS enabled with zero policies (`RLS_ENABLED_ZERO_POLICIES_DEFAULT_DENY`) and a residual `service_role` direct-DML grant. Wave 10R prepares `20260806010000_wave10r_service_role_product_dml_revoke_v1.sql` after Wave 10P. It revokes service-role product-table DML without changing rows, RLS, policies, or canonical RPC execution grants.

The migration is local preparation only. Production apply, production runner creation, UI finalization and release completion remain pending. Its preconditions require the exact Wave 10P stage and fail closed on ACL, RLS or policy drift.

## Residual controls

Future migrations must use an explicit selected migration list and re-run the product-table ACL precheck. The privileged Edge Function clients remain authorized for unrelated notification tables and are outside the product-table writer set.