# Item07 Inventory Concurrency Proof Closeout

Status: `CLOSED`

Program: `JF-RELEASE-COMPLETION-V1`

Launch item: `ITEM07 — inventory race and concurrency proof`

## Production result

Migration `20260811100000_item07_inventory_concurrency_v1.sql` at SHA-256 `C34C13FD14F30CBDD6A36D59AE2AB412F34169E3BBCEDD0B777E806E3987792B` is durably applied from HostOS commit `ba47b9955e4ba5d571cb3ea42012e88c0870037c`.

The successful single-use attempt is `ITEM07-APPLY-V2-20260811T182648019Z-70894fd2`. PREWRITE passed with seven of seven preimages and a passing payload-dependency gate. G02, G03, and G06 passed, the G04 product decision was preserved, CANONICAL-AFTER passed, migration history recorded `20260811100000`, and COMMIT was acknowledged. Apply psql exited `0`.

The read-only postverify psql process also exited `0`, confirmed `transaction_read_only=on`, executed zero mutation statements, and completed 12 of 12 facts with no failures or unknowns. The historical runner reported a false failure because SQL emitted `I07_POSTVERIFY|D1_D2_D3_D4|PASS` as a PostgreSQL NOTICE while the runner searched stdout for `ITEM07_POSTVERIFY|PASS`. This `MARKER_TEXT_DRIFT` is control-plane only. Production does not require reopening, another observation, or a migration rerun.

The authoritative production apply closeout is SHA-256 `AD64B78EF80C0AEE880737C587BBEC13F7E37A090DBFED52840CDC9D8A9FAC92`. The recovered postverify is SHA-256 `E96A551B73ED01700E58A2E3A44431EE02BF069EE9128957D2BEAE73750A0BEF`.

## Final product semantics

- `public.event_ticket_products_v1.capacity` is canonical sellable product inventory.
- Numeric zero means sold out. Zero is not an unlimited-inventory representation.
- `public.events.max_tickets_per_buyer` is the independent per-buyer anti-hoarding limit; it is not product inventory.
- `public.events.capacity` remains legacy and is excluded from canonical product-inventory arithmetic.
- A host may configure finite capacity below already committed quantity. Existing entitlements remain unchanged, and future commitments fail closed until the configured boundary permits them.

## Gap closure

| Gap | Final adjudication |
| --- | --- |
| I07-G01 | `PROOF_COMPLETE_NO_DEFECT` |
| I07-G02 | `REMEDIATED_AND_PRODUCTION_VERIFIED` |
| I07-G03 | `REMEDIATED_AND_PRODUCTION_VERIFIED` |
| I07-G04 | `PRODUCT_DECISION_RESOLVED_AND_PRODUCTION_PRESERVED` |
| I07-G05 | `PROOF_COMPLETE_NO_DEFECT` |
| I07-G06 | `REMEDIATED_AND_PRODUCTION_VERIFIED` |

Open gaps, unresolved gaps, production fact gaps, and pending product decisions are all zero.

## Acceptance proof

| Criterion | Result | Final proof |
| --- | --- | --- |
| Single-path atomicity | PASS | Lock, validation, authoritative state mutation, and failure rollback are transaction-bound. |
| Cross-path serialization | PASS | Required purchase, release, revocation, and capacity-edit paths share the event transaction lock; all 12 inventory authorities are resolved. |
| Deadlock ordering | PASS | Multi-event baskets are not allowed; one event lock serializes same-event product work before product locks. |
| Capacity arithmetic | PASS | Same-product quantities aggregate before validation; zero is sold out; buyer limit and product capacity are independent. |
| Durable backstop | PASS | Locked authoritative state, seat uniqueness, issuance uniqueness/replay protection, migration history, and durable postverify are present. |
| Rollback and retry | PASS | Precommit failures leave no partial inventory residue and canonical retry/idempotency behavior remains intact. |
| Host capacity-edit concurrency | PASS | Host edits use the shared event lock; lower configured capacity preserves existing entitlements and blocks future excess commits. |
| Legacy/manual bypass absence | PASS | Legacy aliases are private or non-bypassable, and external legacy bypass count is zero. |

The final proof establishes no product oversale, no concurrent same-buyer limit bypass, same-product basket aggregation, purchase/release and purchase/revocation serialization, purchase/capacity-edit serialization, complete overload locking, no remaining deadlock cycle, durable seat uniqueness, and zero unresolved inventory authorities.

Items04, 05, and 06 remain closed and are not superseded or reopened by Item07.

## Golden Windows PowerShell harness rule

The Golden Windows PowerShell harness is mandatory for production-capable work in Items08–13. The complete rule requires:

- the actual Windows PowerShell 5.1 host;
- the exact Journal Control V2 runtime API and existing-destination update behavior;
- no `ProcessStartInfo.ArgumentList` dependency and no noninteractive secret workflow;
- preserved NOTICE/WARNING stderr with native exit `0`, plus fail-closed nonzero native exit handling;
- byte-preserving stdout and stderr, explicit encoding regressions, and wrap-safe record framing;
- runtime SQL persistence before native launch;
- actual SQL-derived marker contracts and the actual production parser;
- actual postverify SQL through FakePsql framing into the actual runner marker matcher;
- PASS-marker discovery and COMMIT nonreuse semantics in the full exact-path test.

The base harness is SHA-256 `040E29129DEFBE733F136443F8E8B869FBEAB47D5DCFD4BB6A4BBB54F048EB6C`. Its mandatory postverify-marker amendment is SHA-256 `D39E0CB34E98151F423E91E3F5FDEE961F0CF1126465FD63AA4F4693B4B7B698`.

## Governance routing

The controlling 13-item ledger records Item07 as closed. Seven of 13 launch items are closed. The existing next item is Item08, `push delivery device UAT`, currently `OPEN` and blocked on `closed-app device receipt unverified`; its ledger action is `RUN_PUSH_DELIVERY_DEVICE_UAT`.

Item08 was not started by this closeout.
