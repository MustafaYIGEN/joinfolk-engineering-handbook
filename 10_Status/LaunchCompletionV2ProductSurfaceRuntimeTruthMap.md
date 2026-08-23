# Launch Completion V2 Product Surface and Runtime Truth Map

## Authority

- Program: JF-LAUNCH-COMPLETION-V2
- Baseline: LAUNCH_COMPLETION_V2_BASELINE_FROZEN_EXECUTION_READY
- Ledger: C:\dev\joinfolk-evidence\changes\JF-LAUNCH-COMPLETION-V2\governance\launch_completion_v2_ledger_v1.json
- Ledger SHA-256: 8264923282725F18753D099A945748AE5D8B294A76038D11A0C2DF01B22C0D7E
- Frozen: 2026-08-13
- Production connection: false
- Production writes/deploys: none

## Why V2 exists

Release Completion V1 closed its intended governance and technical gates. It did not define the operator's final product-completeness, runtime, UX, UI, public-surface, lint-adjudication, and repository-taxonomy bar. V2 records that broader bar without reopening Items 01-10, 12, or 13 and without invalidating Item11.

Item11 remains BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW. Technical product readiness and public launch readiness are distinct: public launch readiness cannot pass while Item11 remains legally blocked.

## One-time audit rule

This is the only broad V2 discovery pass. Do not restart a whole-product audit. Execute against the frozen ledger. Add an issue only when it is directly observed during scoped execution/UAT, proven by runtime evidence, or caused by a scoped change.

## Frozen baseline

| Inventory | Total | State |
|---|---:|---|
| Launch-relevant surfaces | 116 | 83 complete by source trace; 6 functional defects; 13 UX incomplete; 8 UI incomplete; 6 required surfaces missing |
| Capability nodes | 46 | 25 connected; 5 broken; 6 missing UI; 3 unresolved; 7 internal-only |
| P0 | 8 | Open |
| P1 | 17 | Open |
| P2 | 4 | Open |
| P3 | 4 | Explicit post-launch/deferred |
| Product decisions | 5 | Operator binding required in scoped waves |
| Security lint snapshot | 315 | Production read-only rebind and adjudication required |
| Performance lint snapshot | 243 | Production read-only rebind and adjudication required |

A COMPLETE surface in the static matrix means the route and its client/backend path were traced. It is not a fabricated production UAT pass. V2-12 supplies cross-surface runtime acceptance.

## Highest-priority facts

- FUNC-MEMORY-001: City Memory Wall sharing follows Storage plus post_standalone_photo_v1; the client exposes raw backend messages and the operator observed the action blocked.
- FUNC-TICKET-001: `CLOSED_PROVEN`. The shared amount-due-zero flow now has terminal production acceptance across order/line/issuance provenance, reserved-seat ticket creation, wallet/QR rendering, event-bound staff scan, canonical checked-in persistence, safe Undo, Mobile Undo reachability, and Web Undo parity. See [terminal acceptance](FuncTicket001TerminalAcceptance.md).
- PRIVACY-PROFILE-001: mobile Settings calls set_profile_visibility_v1 as the authenticated user while the later canonical ACL grants it only to service_role.
- SEAT-001: editor, template adapters, buyer snapshot reads, area selection, seat picker, holds and assignment pieces exist but are not one frozen runtime-verified architecture.
- EVENT-VISUAL-001: host/pro entitlement, thumbnail, and public derivative handling remain open under the existing event-visual gate.
- Security P0s remain warning classes, not pre-judged vulnerabilities: 284 SECURITY DEFINER execute warnings, 26 mutable search-path warnings, and 4 public-bucket-listing warnings require exact rebind/adjudication.

## Public and presentation gaps

The public web has a localized marketing shell. /organizers is explicitly a coming-soon placeholder, /u aliases it, and there is no canonical dynamic public venue or event page. Ticket QR/detail UI exists but no frozen digital-pass/A4 document system exists. Reservation operations exist but no launch-quality pass/print/share document exists.

## UI and UX contract

Do not redesign wholesale. Extract and consolidate the successful current language across mobile token sources, public web, and dashboard. The final schema must bind typography, spacing, color roles, surfaces, radius, elevation, borders, icons, buttons, inputs, cards, lists, tabs, sheets/modals, navigation, empty/loading/success/error states, ticket/reservation passes, public profile/venue pages, motion, responsive behavior and accessibility.

Motion remains STRONG_MINIMAL_PURPOSEFUL, must explain navigation/state and respect reduced motion. Instructional copy must not compensate for unclear interaction architecture.

## Repository taxonomy

Item13 runtime roots remain authoritative. V2-08 must classify, not blindly delete or mass-move, root-level scratch, logs, generated outputs, historic evidence, mobile migration/Supabase mirrors, dashboard build outputs, and web repository shadow trees. Immutable evidence remains immutable and non-runtime.

## Execution waves

1. V2-01 P0 functional integrity
2. V2-02 seat plan/ticketing canonical architecture
3. V2-03 public web identity
4. V2-04 UX flow/navigation/dashboard creator flows
5. V2-05 ticket and reservation visual/print system
6. V2-06 UI schema, motion and cross-surface polish
7. V2-07 marketing/acquisition web
8. V2-08 repository/directory hygiene
9. V2-09 Supabase security lint closure
10. V2-10 Supabase performance lint closure
11. V2-11 capability-to-UI wiring closure
12. V2-12 full cross-surface release-candidate UAT and freeze

## Readiness distinction

TECHNICAL_PRODUCT_LAUNCH_READY requires all frozen ledger criteria, including P0/P1 zero, required surfaces, seat/ticket/memory/navigation/presentation/creator/marketing passes, UI schema freeze, zero unadjudicated lint, taxonomy pass, cross-surface UAT, and production alignment or explicit Item11-only deferral.

PUBLIC_LAUNCH_READY additionally requires Item11 legal maturity and cannot be inferred from technical completion.

## Current gate

- Closed issue: `FUNC-TICKET-001=CLOSED_PROVEN`
- Current gate: `JF_LAUNCH_COMPLETION_V2_WAVE01_EVENT_VISUAL_001_EXISTING_PRODUCTION_VERIFICATION_REQUIRED`
- Next existing blocker: `EVENT-VISUAL-001`
- Existing blocker state: `LOCAL_REMEDIATION_PASS_PRODUCTION_VERIFY_REQUIRED`
- Next exact action: `RESUME_EVENT_VISUAL_001_FROM_EXISTING_FROZEN_LEDGER_STATE_WITHOUT_BROAD_AUDIT`
- Stop rule: do not reopen `FUNC-TICKET-001` without contradictory hard evidence and do not start Event Visual production work without its scoped authorization.
