# JF027-D-REVENUE-MODEL-1 — Owner note: who opens which Event type, how they earn, what JoinFolk collects (basis for post-launch packet P10)

Packet: JF-CLOSE-027 · Reference file (pending-record) · Date: 2026-10-24
Status: product decision note. Launch runs with commission 0 (D-PLATFORM-FEE-1); nothing here changes Packet C. P10 (first post-launch product packet) implements the two new product kinds.

## 1. One collection channel
Every payment in JoinFolk goes through Stripe Connect (organizer's Express account) with `application_fee` = `platform_fee_bps` of the paid amount. No cash handling, no invoices by JoinFolk; the organizer is the merchant (intermediary model, legal §2.6). Free Events cost nothing and earn nothing — they are acquisition and community.

## 2. Product kinds (today → P10)
| Kind | Exists | Used by | Fee |
|---|---|---|---|
| Ticket (fixed price, tiers, seat plan) | yes | nightlife, live music, stage, culture, markets with entry | bps |
| Reservation (free, host-confirmed or instant) | yes | venues, supper clubs, workshops with limited seats | 0 (free) |
| **Reservation with deposit / no-show fee** | **P10** | cafés, tastings, supper clubs | bps on the deposit |
| Time-limited membership (Üyeler) | exists as membership; **paid dues P10** | running clubs, language exchange, hobby groups, collectives | bps on dues |
| **Contribution ticket** (pay-what-you-want, min 0, suggested amount) | **P10** | workshops, yoga, meetups, open mics, community dinners | bps on the paid amount |
| **Donation product** (causes) | **P10** | charity, volunteering, animal welfare, Soli events | 0 by default (Owner may set a separate `donation_fee_bps`) |

## 3. Who opens which type, why, how they earn
| Group | Typical opener | Why they open on JoinFolk | Earns via | JoinFolk collects |
|---|---|---|---|---|
| Nightlife, live music, stage | promoter, venue, collective | ticketing + door QR + memory wall promo | ticket | bps |
| Culture & arts, markets & pop-ups | gallery, market organizer | visibility, free entry with RSVP; paid entry when relevant | ticket or free | bps / 0 |
| Food & drink, venues | café, restaurant, host | tables filled, no-shows reduced | reservation deposit, offerings | bps on deposit |
| Social & community, sports, outdoor | community founder | followers, members, recurring group | membership dues, contribution | bps |
| Workshops, wellness | instructor | sell seats without a shop | ticket or contribution | bps |
| Causes | association, collective | reach, volunteers, donations | donation | 0 (default) |
| Family & kids | venue, instructor, community | sell seats / bookings to parents | ticket, reservation | bps |

## 4. Rulings (pending-record)
- **D-REVENUE-MODEL-1**: the table above is the product's revenue map; the type picker may show a one-line hint per group ("Bu tür için: bilet / rezervasyon / katkı / bağış") in a later design pass (not D-13).
- **P10 scope**: deposit reservation, paid membership dues, contribution ticket, donation product (+ `donation_fee_bps` setting), Ops report per product kind. Server + Web + Mobile; after Packet C.
- **PRICING-1** (POST_LAUNCH) decides the bps per kind after 30 days of data; launch 0.

PRODUCTION NOT_APPLIED for migrations 121–204.
