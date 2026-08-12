# Item08 Push Delivery Device UAT Closeout

Status: `CLOSED`

Program: `JF-RELEASE-COMPLETION-V1`

Launch item: `ITEM08 — push delivery device UAT`

## Acceptance result

The controlling Item08 blocker, `closed-app device receipt unverified`, is closed. A guarded production `push-dispatch` request was accepted by Expo and delivered through APNs to a physical iPhone while JoinFolk was intentionally terminated. The visible notification carried correlation ID `I08-UAT-20260811T191352508Z-f3b4c5e6`, and the operator confirmed an exact correlation match.

The acceptance facts are:

- a real supported production device was used;
- notification permission and JoinFolk notification permission were granted;
- the app state at send was `TERMINATED`;
- guarded dispatch authentication passed;
- the provider response was `sent`;
- the physical device received and visibly presented the notification while the app was terminated; and
- the correlation ID matched.

Registration and provider acceptance are retained as supporting facts, not substitutes for device receipt. Tap/open and deep-link behavior were not part of the controlling Item08 acceptance criterion.

## Production path

The accepted path was:

`guarded production push-dispatch → Expo Push Service → APNs → physical iPhone`

Production cron `joinfolk-notification-push-dispatch-v1` remains active as job `8` on schedule `* * * * *`. The scheduler reads the named Vault secret `joinfolk_push_dispatch_secret` and supplies the `x-joinfolk-dispatch-secret` header; the Edge Function compares it with `PUSH_DISPATCH_SECRET`.

No secret value, user UUID, raw Expo token, or plaintext Vault material is recorded in this closeout.

## Earlier 401 adjudication

An earlier manual Dashboard request returned `401 UNAUTHORIZED` because the Dashboard-displayed secret digest was used as the request secret. The production secret was not proven to have drifted. Using the actual Vault secret authenticated successfully, the provider returned `sent`, and the physical device received the push.

Therefore:

- `PUSH_DISPATCH_SECRET_DRIFT_PROVEN=false`;
- `PRODUCTION_PUSH_AUTH_DEFECT_PROVEN=false`;
- `SECRET_ROTATION_REQUIRED=false`; and
- `PRODUCTION_CONFIG_PATCH_REQUIRED=false`.

## Token hygiene observation

The dispatcher reported `target_count=2`. Only one visible notification was observed on the tested device. Item08 does not require single-token cardinality, so this is recorded as `NON_BLOCKING_TOKEN_HYGIENE_OBSERVATION`; it does not reopen or widen Item08 and does not create another launch item.

## Scope boundary

This closeout proves the Launch Item08 server-push closed-app visibility criterion. It does not silently close the separately governed local-reminder device acceptance or legacy notification RPC rollout gates. The broader notification domain remains conditional while those distinct gates remain open.

No notification code, Vault secret, cron job, Edge Function, database object, or production configuration was changed in the closeout wave.

## Governance routing

The controlling 13-item ledger records Item08 as closed. Eight of 13 launch items are closed. The existing next item is Item09, `auth email and dashboard recovery UAT`, currently `OPEN`, blocked on `browser-first recovery UAT incomplete`, with ledger action `RUN_SCOPED_AUTH_RECOVERY_UAT`.

Item09 was not started by this closeout.
