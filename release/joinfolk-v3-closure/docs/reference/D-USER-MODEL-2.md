# JF027-D-USER-MODEL-2 — Post-launch user model: two identities, four organizer kinds, revenue follows the money (P10 framework)

Reference file (Owner-proposed, pending-record). Scope: **P10**, after Packet C and the store release. Nothing here changes launch; `JOINFOLK-SYSTEM-REFERENCE.md` §15 links to this file as the P10 framework. Companion: `D-REVENUE-MODEL-1.md` (product kinds).

## 1. The model
**Two identities per person**
- **Kişi** (personal): friends, groups/share lists, personal Events (≤ 30, invitee-only), memories, relics. Never receives money. Free.
- **Organizatör**: one account kind with a declared **organizer kind** that decides which money flows are open. One person may own one organizer (transferable, Ops-reviewed), be a team member of others, and be a member of many.

**Four organizer kinds** (replaces semi_pro / pro as the user-facing concept)
| Kind | Who | Opens | Money flows (Stripe Connect, bps) | Never |
|---|---|---|---|---|
| **Topluluk** (community) | societies, student clubs, charities, running/language groups | free Events, member-only Events, memberships (≤ 4 y) | contribution ticket, donation product, membership dues (default bps 0 for donations) | seat plans |
| **Mekân** (venue) | cafés, bars, galleries with an address | venue page, reservations, venue-linked Events (venue = Event centre) | reservation deposit / no-show fee, offerings | ticket sales |
| **Promotor** (promoter) | collectives, concerts, stage, markets with entry | ticketed Events, seat plans, scanner team | tickets | reservations |
| **Hizmet** (service) | wedding/event organizers working **for a person** | manages a person's personal Event on their behalf: invitation packages, guest lists, RSVP | invitation package sold to the person | own public Events |

**One rule**: JoinFolk takes `bps` of any payment that passes through; everything without a payment is free. "Upgrading" = turning on a money flow (Connect onboarding), never a subscription.

## 2. Mapping to today's code (additive, forward-only)
- `hosts.tier` stays; add `hosts.kind text` (`community|venue|promoter|service`), backfilled: `semi_pro → venue`, `pro → promoter`, hosts with neither commerce → `community`; `service` only by Ops at first.
- New lookup `organizer_kind_capabilities_v1(kind, capability)` replaces the scattered checks: `_event_native_commerce_allowed_v1` (promoter), reservation entitlement (venue), module allow-list per kind (community: gallery/voting/checklist/poll/participants; venue: + reservation; promoter: + ticketSales; service: participants/checklist on the client's Event), video cover (promoter + venue), seat plans (promoter).
- Product kinds (D-REVENUE-MODEL-1): `ticket` (exists), `reservation` (+ deposit), `membership_dues`, `contribution`, `donation`, `invitation_package` (new, service kind).
- Service kind: `event_service_assignments(event_id, host_id, scope)` — a personal Event grants a service organizer `manage` on guest list/invitations only; the Event stays personal (creator = the person), memories stay invitee-only.
- Ops: kind change with audit; dashboard shows kind-appropriate pages only; Mobile create step 3 derives its options from the capability lookup (no `hasCap` constants).
- Proof: 028E pins per kind, plants for each forbidden flow per kind, behaviour rows asserting old tier behaviour = new kind behaviour before the tier reads are removed.

## 3. Packets
- **P10-a** data model: `kind` + capability lookup + backfill + capability reads switched; no UI change except labels ("Topluluk / Mekân / Promotor").
- **P10-b** product kinds: contribution, donation (+ `donation_fee_bps`), membership dues, reservation deposit; Dashboard + Mobile band states.
- **P10-c** service kind: `event_service_assignments`, invitation packages, guest-list tools, RSVP.
- **PRICING-1** sets bps per product kind after 30 days of data.

## 4. What stays decided at launch
Launch runs with tiers as today (semi_pro = venue behaviour, pro = promoter behaviour, Pro without reservations per P9 A3), commission 0, four product kinds absent. The model above is the direction, validated with the first 30 organizers before P10-a is briefed.

PRODUCTION NOT_APPLIED for migrations 121–205.
