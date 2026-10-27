# JF027-D-ENTITY-1 — Free launch, legal entity in parallel (Owner ruling 2026-10-25, pending-record · RECORDS-2b)

## Ruling
1. **Launch is free.** Packet C goes live with `paid_ticketing = off` (D-P8-ADD-1a). No Stripe account is opened for the platform before the legal entity exists. Everything else ships: Events (free entry, reservations without deposit), invitations, memories, walls, photos, friends, messages, organizer pages, follows.
2. **Operator at launch = the Owner as a natural person** (Impressum: name, address, e-mail; no Gewerbe required while there is no revenue, no ads, no paid feature). A UG (haftungsbeschränkt) is founded in parallel; Gewerbeanmeldung happens before the first paid advertising spend or before PAYMENTS-ON, whichever comes first. Impressum and store seller data are updated when the UG is registered; the apps are transferred to the organization developer accounts afterwards (Apple D-U-N-S requested at registration).
3. **PAYMENTS-ON** is a separate packet after UG registration + Stripe platform verification (account opened in the UG's name from the start, so no Connect migration): switch on (runbook 3.3b OWNER DECIDES), Connect onboarding visible, Organisator-AGB, DSA organizer identity mandatory for paid Events, live Stripe key (Owner operator secret), D-TICKET-CREATE-1 §3. Until then the Connect onboarding entry and every "sell tickets" surface stay hidden (STORE-READY verifies with the switch off).
4. **Consequences recorded elsewhere**: D-STORE-READY-2 SRP-12 (DSA fill UI → PAYMENTS-ON, not a submission gate), SRP-13 (review = case b, paid off); D-TICKET-CREATE-1 §2/§3; marketing copy carries no ticket/pricing/payout promises (MARKETING-INVENTORY-1 §6 rewrites → S-PW-R3).
5. **Legal texts route (D-LEGAL-ROUTE-1)**: launch texts from a generator subscription with Abmahnung cost coverage (IT-Recht Kanzlei Premium chosen pending their written scope answer); Organisator-AGB and payment clauses deferred to PAYMENTS-ON with individual lawyer review; `LEGAL-REVIEW-1` POST_LAUNCH after the first 30 organizers.

## Not changed
Platform, Web, Mobile code paths; P9's switch semantics; D-REVENUE-MODEL-1 / D-USER-MODEL-2 (P10 direction).

PRODUCTION NOT_APPLIED for migrations 121–205.
