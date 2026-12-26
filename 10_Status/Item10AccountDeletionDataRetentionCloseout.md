# Item10 Account Deletion and Data Retention Closeout

## Status

`CLOSED`

Final classification: `JOINFOLK_ITEM10_ACCOUNT_DELETION_DATA_RETENTION_PRODUCTION_VERIFIED_CLOSED`

Launch ledger after closure: 10 closed / 13 total / 3 remaining.

## Production evidence

The frozen implementation was deployed and post-apply verified by `ITEM10-PRODUCTION-APPLY-V4-20260813T085518295Z-67026ca5`. The database transaction committed, the exact post-apply database verifier passed, the required account-deletion and support-export Edge functions were deployed, the public account-deletion routes were verified, and the mobile production update was recorded.

The first disposable-account UAT exposed a browser-to-Edge CORS preflight defect before server acceptance. The repair changed only the account-deletion Edge CORS contract and was deployed at source SHA-256 `8FA55AB465F6C7826B50CFFAE38360E5CCCC5CCB04A83EF93AE32E24EA14AFD5`. Production OPTIONS verification passed for the required `authorization`, `apikey`, `content-type`, and `x-client-info` headers and for `POST` and `OPTIONS` methods.

The final production UAT was bound to disposable Auth UUID `68092c3a-c7e6-4ea3-95d4-00ac34c88197`. The exact production web form was submitted once. A request created after the final-run floor reached terminal state `completed`; all ordered state-machine steps completed, `auth_admin_delete=succeeded`, and the false-completed guard passed. The exact Auth UUID, profile, and user-profile are absent. Owned-event, owned-venue, commerce, ticket, reservation, active-DM-identity, and Storage-reference counts are all zero. The account had no Storage objects, so zero Storage deletions is the expected result. The authoritative absence of the Auth identity proves that it can no longer authenticate.

The final request was server-bound to its authenticated subject. Exactly one request existed in the bounded final-run window, the authorized frozen target is absent, and no second request was issued. No other Auth user was deleted by this final retry.

## Scope boundary

This was deliberately a safe empty-account production UAT. The real-financial-retention, non-empty DM tombstone, non-empty Storage deletion, and sole-host transfer/archive branches were not exercised against production data. Those branches remain supported by the accepted implementation tests, independent review, frozen production preimages, and post-apply verification; this closeout does not claim additional runtime coverage.

## Auditability follow-up

`COMPLETED_DELETION_AUDIT_IDENTITY_GAP=true`

`AUDITABILITY_FOLLOWUP_REQUIRED=true`

Terminal deletion currently removes the direct subject identity before later forensic correlation can recover the deleted Auth UUID. Governance should define a privacy-compatible, non-reversible correlation contract. This follow-up is recorded as technical debt and does not silently reopen Item10 unless governance classifies it as a separate launch blocker.

## Governance routing

Item10 requires no further migration, deployment, disposable-account creation, or destructive UAT. The next launch work is Item11 under a separate gate.
