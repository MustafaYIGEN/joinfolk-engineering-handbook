# HEADS — accepted and under-review code heads (JF-CLOSE-027)

Recorded by JF027-RECORDS-3 (2026-10-28); the ledger (CHECKLIST.json accepted-head leaves, G6 proof) is authoritative.

## Accepted

| Repo | Branch | Head | Ruling |
|---|---|---|---|
| Platform | p9 | `0619e58a1105c99425778cb884a74408f5f4e42c` | D-P9-OWNER-ACCEPTANCE (Packet C Platform head, #45-#206) |
| Web | spw | `d32e64f7f663f7dcfd898a8b8d1185580c9126a5` | D-SPW-OWNER-ACCEPTANCE |
| Mobile | d12 | `d8e98ad68f7c3338b1933b3824d6ac48938c7e0f` | D-D13-OWNER-ACCEPTANCE (D-13-ACCEPT; review 116 PASS, snapshot c8854b3b; supersedes 5d781858) |

## Under review / in progress

- Mobile `50de21ea5c54c4c0bf371998a14f72a01a7806fe` = d8e98ad6 + 10 (STORE-READY) -> review 117 -> STORE-READY-ACCEPT -> build 35.
- Web S-PW-R3 in progress in spw-web from d32e64f7 (S-PW-R3 / S-PW-R3b; not accepted) -> review 118.

## G6 minimums (D-G6-MINIMUMS-19)

- Platform >= 0619e58a (unchanged), Web >= d32e64f7 (unchanged), Mobile >= d8e98ad6 (was 5d781858). G6 NOT_DONE.

## Staging record

- `otzfwilsiqrvbpcyahuv` at 206 (head 20270223120000), functions 13/13 from `0619e58a`, `paid_ticketing` off, push mode unset (closed; D-SDE-E-2); snapshot 66ba031 (S-DE-E). Verified against the S-DE-E ledger block at RECORDS-3 (no later node names the project); not re-queried.

PRODUCTION NOT_APPLIED for migrations 121–206.
