# HEADS — accepted and under-review code heads (JF-CLOSE-027)

Rewritten by JF027-RECORDS-4 (2026-10-29); the RECORDS-3 version is in the RECORDS-4 evidence (`before/docs/reference/HEADS.md`, SHA-256 005AC3813957E1DF521BCAB30585EA196B1FDFAA58D42F0AE19C8726E8D2BBA2). The ledger (CHECKLIST.json accepted-head leaves, G6 proof) is authoritative.

## Accepted

| Repo | Branch | Head | Ruling |
|---|---|---|---|
| Platform | p9 | `0619e58a1105c99425778cb884a74408f5f4e42c` | D-P9-OWNER-ACCEPTANCE (Packet C Platform head, #45-#206) |
| Web | spw | `d1d4224912cd9ce2e41764e37060c6f89a11d9e0` | D-SPW-R3-OWNER-ACCEPTANCE (S-PW-R3 + S-PW-R3-R1; review 120 PASS, snapshot 0f10c5a0; **Packet C Web head**; supersedes d32e64f7) |
| Mobile | d12 | `4bb5d821df5aba208924844edb38e848fbedce9b` | D-STORE-READY-OWNER-ACCEPTANCE (STORE-READY + STORE-READY-R1; review 121 PASS, snapshot cdab230d; supersedes d8e98ad6; carries D-14 b0ef6042 underneath, not accepted) |

## Under review / in progress

- Mobile `2863d3820c1372a95568bb70ed7f96b729c5b7b3` = 4bb5d821 + 4 (D-14-R1 on D-14) -> review 122 -> D-14-ACCEPT -> build 35 (BUILD-35 also blocks SYSTEM_ALERT_WINDOW, D-OQ-R121-1).

## G6 minimums (D-G6-MINIMUMS-20)

- Platform >= 0619e58a (unchanged), Web >= d1d4224 (was d32e64f7), Mobile >= d8e98ad6 (unchanged until D-14-ACCEPT). G6 NOT_DONE.

## Staging record

- `otzfwilsiqrvbpcyahuv` at 206 (head 20270223120000), functions 13/13 from `0619e58a`, `paid_ticketing` off, push mode unset (closed; D-SDE-E-2); snapshot 66ba031 (S-DE-E). Verified against the S-DE-E ledger block at RECORDS-4 (later nodes naming the project: none); not re-queried.

PRODUCTION NOT_APPLIED for migrations 121–206.
