# Item11 Legal Pages, Terms, Privacy, Refund Policy

## Mandatory rule

> **DO NOT INVENT LEGAL ENTITY FACTS.**
>
> **READ THIS ITEM11 MATURITY CONTRACT WHEN FORMATION EVIDENCE BECOMES AVAILABLE.**

## Canonical status

- Canonical title: `legal pages, terms, privacy, refund policy`
- Status: `BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW`
- Gate: `ITEM11_LEGAL_ENTITY_MATURITY_TRIGGER_WAIT`
- Blocker: `ACTUAL_LEGAL_ENTITY_FORMATION_AND_EXTERNAL_LEGAL_REVIEW_PENDING`
- Launch state: 10 closed / 13 total / 3 remaining
- Items01-10 remain closed. Item12 and Item13 are independent later gates.

## Bound product decisions

| Decision | Operator-accepted contract |
|---|---|
| D02 | JoinFolk is a `PLATFORM_FACILITATOR`; organizers and venues contract for and fulfill their own offerings. |
| D03 | `PAID_COMMERCE_AT_LAUNCH=false`; current refund authority is not applicable. Future refund authority is deferred to a separate paid-commerce gate. |
| D04 | A generic absolute no-refund promise is not allowed. Paid refund/exchange rules must be bound before paid sales. |
| D05 | Current cancellation behavior is implemented status, availability, and notification behavior. Paid consequences are deferred. |
| D06 | Current payment fees and platform payment commission are zero. No paid-currency commitment exists. |
| D07 | No current refund engine is required. The minimum future paid capability is controlled manual full refund. Partial/automatic behavior remains deferred. |
| D08 | Product policy is 13+ with an under-18 guardian-consent representation. Legal validity and wording require external review. |
| D09 | Content rights are limited to service operation: technical processing, display, in-product sharing, and moderation. External marketing requires separate explicit opt-in. |
| D10 | Enforcement is limited to defined Terms/safety violations and operational necessity, with support-mediated review. Unlimited discretionary language is not allowed. |
| D11 | Versioned legal acceptance is required: document identifier/version, accepted time, exact user subject, and relevant context. Reacceptance is limited to configured material changes. |
| D12 | Launch is Germany-first and free-only. EEA expansion is post-launch and separately gated; international expansion is deferred. |

## D01: entity formation dependency

`LEGAL_ENTITY_STATUS=NOT_YET_FORMED`

Planning facts only:

- Planned initial form: `UG (haftungsbeschränkt)`
- Planned later transition: `UG_TO_GMBH_AFTER_LATER_CAPITALIZATION_OR_CORPORATE_DECISION`
- Target formation window: `EARLY_NOVEMBER_2026`

These are not current legal-operator facts. Do not publish `JoinFolk UG (haftungsbeschränkt)` before formation is complete.

Still unbound:

- `LEGAL_ENTITY_NAME`
- `LEGAL_FORM`
- `REGISTERED_ADDRESS`
- `COUNTRY_OR_JURISDICTION`
- `REGISTRATION_NUMBER` or authoritative not-applicable determination
- `VAT_ID` or authoritative not-applicable determination
- `LEGAL_CONTACT_EMAIL`
- actual legal-operator effective date/status

Known contact facts are limited to `CONTACT_EMAIL=support@join-folk.com` and `SUPPORT_EMAIL=support@join-folk.com`.

## Apple release boundary

- `APPLE_PUBLIC_APP_STORE_RELEASE_BEFORE_LEGAL_ENTITY=false`
- `APPLE_PRE_RELEASE_TESTING_BEFORE_LEGAL_ENTITY=true`

Canonical pre-release engineering and TestFlight/EAS testing may continue. Public App Store release waits for actual operator facts. At the later release-readiness gate, bind actual organization membership, Apple company/D-U-N-S verification requirements, Germany-first availability, and applicable trader/operator disclosures.

## Hosting and CDN fact

Canonical deployment evidence identifies Cloudflare Pages as the production web hosting and edge-delivery provider for JoinFolk web-facing surfaces. This is a product/process fact, not a controller/processor legal classification. External review must determine the legally accurate disclosure and the exact contracting entity/product names in force at review time.

## Entity-independent work completed locally

- Paid commerce guard: `PASS_BOUND_DISABLED`; `COMMERCE_PAYMENT_ENABLED=false`, with paid baskets blocked in both ticket-selection surfaces.
- Absolute no-refund product mismatch: zero after local removal from the reachable checkout and all four locale files.
- D09 content scope: locally aligned to service operation; external marketing requires explicit permission.
- D10 enforcement scope: locally aligned to defined violations/safety/operational necessity plus support-mediated review.
- Age policy: current signup enforces 13+ and current product copy carries the guardian representation.
- D11 foundation: local migration plus mobile integration prepared. No approved legal version is seeded or fabricated.
- Validation: targeted offline acceptance tests and mobile TypeScript validation pass.

All application/platform work above is local only. No production migration, source deployment, or final legal content is authorized by this status document.

## Legal-entity maturity trigger

`ITEM11_LEGAL_ENTITY_MATURITY_TRIGGER=NOT_YET_SATISFIED`

The trigger becomes satisfied only when actual formation evidence proves all of:

1. registered legal entity name;
2. actual legal form;
3. registered business address;
4. country/jurisdiction;
5. registration number or authoritative not-applicable determination;
6. VAT ID or authoritative not-applicable determination;
7. legal contact email; and
8. actual legal-operator effective date/status.

Planned names, draft incorporation documents alone, memory, and operator intention do not satisfy the trigger.

## Exact continuation and closure sequence

### Phase 1 — legal-entity binding

Bind actual D01 values, reverify the actual Cloudflare/hosting processor identity, preserve Germany-first free-only scope, bind contacts, and bind applicable Apple trader/operator disclosures.

### Phase 2 — external legal review

Submit the frozen product-decision contract, product/refund/privacy/Terms fact matrices, actual entity facts, current third-party list, and the 16 canonical questions below. Do not self-classify review as approval.

### Phase 3 — final legal content

After review, finalize the approved Terms, Privacy Policy, Refund/Cancellation Policy, imprint/company disclosures, required cookie/SDK notice, and account-deletion disclosures. Required route languages are EN, DE, ES, and TR; translations must preserve approved meaning.

### Phase 4 — legal-surface implementation

Remove placeholders and product mismatches; complete routes, footer/signup/mobile links, account-deletion alignment, commerce-accurate checkout notices, required refund links, and any required imprint/cookie surfaces.

### Phase 5 — versioned acceptance

Bind approved document versions to the prepared foundation, activate required contexts, verify `accepted_at` and exact-version persistence, and enable only configured material-change reacceptance. Never fabricate historical acceptance.

### Phase 6 — safe production deployment

Perform a separate hash-bound source review, local tests, explicit deployment authorization, deploy, and live route/link/acceptance verification.

### Phase 7 — App Store release readiness

Record actual Apple organization/trader requirements and Germany-first availability. Public submission is cross-item release readiness and is not itself required to close Item11 if valid production legal surfaces are ready.

### Phase 8 — Item11 close

Close only when every condition is true:

- `LEGAL_ENTITY_BOUND=true`
- `PRODUCT_DECISIONS_BOUND=true`
- `LEGAL_REVIEW_COMPLETE=true`
- `FINAL_LEGAL_CONTENT_APPROVED=true`
- `REQUIRED_LEGAL_ROUTES_COMPLETE=true`
- `REQUIRED_LANGUAGES_COMPLETE=true`
- `PRODUCT_FACT_MISMATCHES=0`
- `REQUIRED_LEGAL_LINKS_COMPLETE=true`
- `VERSIONED_ACCEPTANCE_VERIFIED=true`
- `PRODUCTION_LEGAL_SURFACE_VERIFICATION=PASS`

Then and only then set Item11 closed and the ledger to 11/13 closed and 2 remaining.

## Canonical external legal-review questions

1. Which entity is controller/platform operator and which entity contracts with attendees, hosts, and venues?
2. Which mandatory company/imprint disclosures apply in each launch jurisdiction?
3. What consumer withdrawal rights apply to event tickets, digital services, reservations, and date-specific leisure services?
4. Can any category lawfully be described as final sale/no refunds, and what mandatory exceptions must be disclosed?
5. How must host cancellation, postponement, material event change, and organizer non-performance be treated?
6. What governing-law, jurisdiction, dispute-resolution, and consumer venue clauses are permissible?
7. What liability, warranty, indemnity, and platform-intermediary language is lawful and product-accurate?
8. What copyright/content license is necessary for in-product display, sharing, moderation, and promotion?
9. What GDPR/UK GDPR/KVKK or other privacy roles and processor disclosures apply to Supabase, Expo, Resend, Google Fonts, and the actual host/CDN?
10. What lawful bases, purposes, recipients, international-transfer safeguards, and data-subject rights must be disclosed?
11. What minimum-necessary financial/accounting/legal retention categories and numeric periods apply; no blanket duration is authorized?
12. How should support-mediated export, self-service deletion, resumable cleanup, pseudonymization, and third-party propagation be described?
13. Does the completed-deletion auditability gap require disclosure, a records-of-processing update, or only engineering/governance remediation?
14. What age threshold, guardian consent, child privacy, and age-assurance wording is required?
15. Are versioned acceptance records or separate consents required for Terms, Privacy, marketing, cookies, host terms, or checkout?
16. Is a cookie/SDK notice or consent mechanism required given current public-web font delivery and mobile service SDK behavior?

Authoritative question source: `item11_legal_product_review_preparation_v1.json`, SHA-256 `C31E477E3C15E4F58454A45E9BADB3C2C5EE658FD006504B9DF4F2B3DD5AEB5D`.

## Governance routing while waiting

Item11 is parked, not failed and not closed. Continue Item12 under a separate gate. When actual formation evidence exists, return here and execute Phase 1. Do not restart Item11 discovery and do not reopen Items01-10.

## Cloudflare Stream processor maturity link (PD-006)

The product architecture for new event-video derivatives is bound to `CLOUDFLARE_STREAM` under the managed Stream operating model. This is a technical/product fact only; it is not evidence of a current contracting legal entity, DPA approval, processor-law disclosure approval, or production enablement.

At Item11 maturity Phase 1/2, bind the actual Cloudflare account owner and contracting product/entity, current processor/subprocessor facts, applicable international-transfer terms, and DPA/legal wording. `PROCESSOR_LEGAL_DPA_FINAL_BINDING=PENDING_ACTUAL_LEGAL_ENTITY_AND_EXTERNAL_LEGAL_REVIEW`. Item11 status is unchanged.

## Cloudflare Stream post-company entity rebind obligation

### Current temporary authority

For `EVENT-VISUAL-001`, the operator has approved the following pre-formation provider state:

- Stream account: `373b97103eb62855ab08fb2598138531`;
- Stream service enablement and the recorded usage-based cost baseline: approved;
- DPA decision: `ACCEPT_EXISTING_CLOUDFLARE_DPA_FOR_CURRENT_ACCOUNT_HOLDER`;
- current classification: `EVENT_VISUAL_001_PROVIDER_BINDING_NOW=AUTHORIZED_TO_PROCEED`.

Authority: `joinfolk-evidence/changes/JF-V2/V2-01/EVENT-VISUAL-001-STREAM-OPERATOR-BINDING-V1/event_visual_001_stream_operator_binding_decision_v1.json`, SHA-256 `24B7B9E3FAD15A33653FD5D9A4867B32AE01E44CE460A30A7C4DCBD80B324141`.

This bounded decision permits Event Visual provider configuration before final company formation. It does not establish final legal-entity facts, close Item11, or waive future cost controls.

### Deferred obligation

- Obligation: `CLOUDFLARE_STREAM_POST_COMPANY_ENTITY_REBIND_V1`
- State: `PENDING_FUTURE_ENTITY_FORMATION`
- Trigger: `JOINFOLK_LEGAL_ENTITY_FORMED_AND_READY_TO_ASSUME_PROVIDER_COMMERCIAL_LEGAL_GOVERNANCE`
- Event Visual classification: `POST_COMPANY_CLOUDFLARE_ENTITY_REBIND=DEFERRED_GOVERNANCE_OBLIGATION`

This is a post-company governance obligation, not an `EVENT-VISUAL-001` launch blocker after the current temporary account-holder decision. Normal Stream usage does not trigger or close it.

### Preferred strategy

`KEEP_EXISTING_CLOUDFLARE_ACCOUNT_IF_PROVIDER_AND_LEGAL_CONTRACT_ALLOW`

Prefer to retain account `373b97103eb62855ab08fb2598138531`, its Stream assets, provider identifiers, and the existing Event Visual architecture. No database redesign, video re-upload, or Event Visual reimplementation is expected merely because company governance changes. Do not assume Cloudflare permits a contracting-party transfer; verify the then-current provider and legal procedure first.

### Triggered checklist

When the trigger is satisfied:

1. Bind the exact new JoinFolk legal entity identity from formation evidence.
2. Verify whether the current Cloudflare account can transfer its contracting party or customer legal identity without changing the account ID.
3. Update supported company, billing, tax, and account-holder information.
4. Verify the Cloudflare DPA and processor/controller binding for the new entity.
5. Review account membership and roles; remove obsolete personal-only access where appropriate and add company-governed administrator access.
6. Create or rotate a least-privileged `Stream Write` server token restricted to account `373b97103eb62855ab08fb2598138531` if that account remains canonical.
7. Replace the canonical Supabase Edge secret `CLOUDFLARE_STREAM_API_TOKEN` without exposing its value in logs, chat, or evidence.
8. Verify that `CLOUDFLARE_ACCOUNT_ID` remains correct.
9. Revoke the superseded token only after the replacement secret is proven operational.
10. Review the webhook binding. Company-governance change alone does not require webhook-secret rotation.
11. If the callback changes, expect provider signing-secret rotation and replace `CLOUDFLARE_STREAM_WEBHOOK_SECRET` with the newly returned secret.
12. Run only bounded provider-connectivity verification.
13. Do not rerun full `EVENT_VISUAL_001` production UAT unless provider/account migration changes functional behavior or contradictory production evidence appears.
14. After completion, mark this obligation closed and synchronize the Handbook governance state.

### Conditional new-account branch

If the then-current provider or legal contract requires a new company account, stop and create a separate migration decision before moving resources. Do not automatically create a new Cloudflare account. That decision must cover Stream asset portability, provider asset IDs, webhook binding, signed access, Edge secrets, billing, downtime risk, and retirement of old credentials.
