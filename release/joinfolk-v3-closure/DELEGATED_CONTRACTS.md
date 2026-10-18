# DELEGATED_CONTRACTS — UNIFIED-V1-01

**Canlı plan:** `JOINFOLK_V3_MASTER_CLOSURE_DISCOVERY_01` · **sürüm:** `0.4.0` · **tarih:** 30 Eylül 2026.

## D02/D03 ↔ v0.2 uzlaştırması — mevcut yetki korunur

Bu ek yeni grant/RPC adı yaratmaz; altındaki kabul edilmiş sözleşmeler geçerlidir. v0.2’nin Scanner ağırlıklı Staff anlatımı tüm Staff kapsamını tanımlamaz. CHECKLIST içindeki V3-JNY-007/008, 009/011/012/016/017/028 bağlantıları korunur.

| Gerçek görev | Sunulacak iş / durum | Otorite ve yasak sınır | Kabul sahibi |
|---|---|---|---|
| İşe erişim | Personal kimliği altında atanmış Host/Event, görev ve varsa geçerli zaman aralığı | `web_dashboard` entry-only; veri/işlem yetkisi vermez; tier/role ayrı | 005/007/009 |
| D02 rezervasyon kuyruğu | Referans + ad/soyad baş harfi, Venue/offering, zaman, kişi sayısı, gerçek durum; yükleme/empty/error ayrı | Açık read grant; seçili Host/Venue/resource ve atanmış interval, en çok24saat/request,100rows/page. İletişim/özel profil/bulk tarihçe yok | 016/017 |
| D02 varış işlemi | Uygun approved/confirmed kayıtta açık check-in eylemi; pending→gerçek sonuç, tekrar idempotent | Ayrı write grant; hizmet aralığı ve expected version/idempotency; read izni write değildir. Staff approve/reject/cancel/refund/edit/override/reverse yapamaz | 017/028 |
| D03 exact-Event işi | Minimal program ve atanmış iş; tamamlanmış bilgisi yalnız gerçek persisted completion’dan | Exact Event/resource/interval. Claim/unclaim veya claim approval completion değildir. Canonical mapping doğrulanmadan completion butonu açılmaz; gereksinim kaldırılmaz | 012/017 |
| Pro ticket Scanner | Atanmış Event ve sunucunun geçerli scan/undo sonucunu hızlı ayırt et | Pro Host capability veya bağımsız exact-Event grant; diğer görevler Scanner izni yaratmaz; cache göstermek canlı doğrulama değildir | 011/014 |

Bu görevlerde wrong Host/Event/actor, expired/revoked/pending grant, stale response, dolu kişisel alanların sızmaması normal kullanıcı kimlikleriyle test edilir. Sunucunun verdiği izinler UI’a paralel yeniden hesaplanmaz. Mevcut Staff deny, daha geniş onaylı işi “gereksiz” yapmaz; mevcut olumlu/olumsuz branch tek başına yetki sözleşmesini değiştirmez.

## Değişmeyen diğer sözleşmeler

D01 üç ayrı canonical entegre kaynağın güncel Git kimliği SOURCE_AND_CLEANUP_MAP içinde gösterilir; eski root onayı ile yeni root yazma zarfı ayrılır. D04 Host/Venue/offering/resource, D05 kendi Auth ile çalışan daveti, D06 eski/public/deep-link devamlılığı korunur. Phone/address signup zorunluluğu eklenmez. E03 owner handoff kabulü korunur; WP-01 genişleme kararı ayrıdır.

D07 geçici yük profili: 2 aktif Host, en az20 Event,10resource,10.000 ticket/booking satırı;100 ordinary session,20read/s+10mixedwrite/s,15dk ve50 eşzamanlı son-birim isteği. p95 read≤1000ms/write≤1500ms (provider hariç), beklenmeyen error<%1 ve sıfır oversell/duplicate/cross-scope disclosure **önerilen kabul hedefleridir; ölçülmüş kapasite/SLA değildir**. İlk metindeki warmup/window uygulaması 029 test manifestinde kesinleştirilir. Sağlayıcı ve mali politika açıkları DECISIONS tablosundadır.

---

## Korunan önceki kayıt — v0.3.0 ve tarihsel devam notları

Aşağıdaki içerik önceki sürümden değiştirilmeden korunmuştur. Buradaki “current/next” ve eski kaynak kökü ifadeleri kendi kayıt tarihine aittir; bugünkü durum yukarıdaki UNIFIED-V1-01 bölümü ve CHECKLIST.json alanlarıdır. Tarihsel PASS kapsamı genişletilmez.

# Delegated V1 contract matrices

Plan JOINFOLK_V3_MASTER_CLOSURE_DISCOVERY_01; v0.2.0; revision DELEGATED-DECISIONS-01; 2026-09-08. Authority: [new owner instruction](C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-002/delegated-decisions-20260908-run01/OWNER_DELEGATION.md). These are new delegated decisions and required future behavior/tests, not retrospective owner sign-off, implementation or security acceptance.

## Common authority and delegation ceiling

One Auth identity/Personal account per person; employees use their own credentials. One person can have different roles across independent Hosts. Authorization intersects authenticated person, active relationship, product entitlement, explicit capability/resource bounds and canonical operation state. Host switching never grants permission. Exact-Event grants are independent and never mint Host membership. Zero capabilities preserves membership.

| Actor | Ordinary actions | Team/delegation ceiling | Denials |
|---|---|---|---|
| Owner | Selected Host entitled Event/business/reservation operation and governed transfer | Managers and Staff, within tier | Personal credentials/unrelated Hosts are never Host assets; sold/used inventory and customer commitments remain protected |
| Manager | Selected Host tier-appropriate Event creation/publication, ticket products, business creation and reservation operation | Invite/remove/edit Staff only; ceiling is entry, valid Pro scanner, bounded queue/arrival/Event read/item completion below, intersect own resource authority/expiry | No self/peer/Owner role changes, Manager creation/removal, transfer, payout/bank/provider secrets, bulk PII export or automatic refunds |
| Staff | Only separately explicit operations below; role gives neither management nor scanner | Cannot grant rights, manage team or enlarge scopes | No business/Event creation/publication/pricing, high-risk settings, financial/refund/export or ownership |
| Exact-Event Manager/Scanner | Preserve existing exact-Event operation and Mobile activation under011 | No automatic Host role or Host-wide grant; existing grantor rules independently traced | Wrong Event, Host-wide bleed or assumed Staff scanner denied |

Owner/Manager nonfinancial reservation approval/rejection/cancellation/edit and arrival reversal remain ordinary selected-Host operations subject to lifecycle/capacity/commitments. Attached financial effects need separately governed policy/authority; Manager role alone cannot refund. ALL actors protect sold/used inventory and existing commitments.

Grantor: Owner, or active Manager limited to Staff and the above ceiling; never beyond grantor resources/authority. Invitations bind real user_id, recipient acceptance, issuer authority and expiry. No role-derived backfill. Server rechecks effective scope on each read/write, including removal, expiry, transfer and loss of delegator authority. Revoke cached/in-flight authority; clear old Host data on switch/signout/403. Retain redacted actor/resource/action/time/outcome audit. Zero-capability membership remains. Payload cannot enlarge its own ceiling. Exact-Event grants keep independently verified grantor rules under011.

## D02 reservation action/field/scope/transition matrix

Proposed labels are design identifiers, not implemented RPC/key declarations. Only web_dashboard and scanner are currently reported implemented. Reuse safe existing concepts/signatures before proposing new keys; storage/server mapping remains005/009/016/017 work.

| Action | Exact permitted projection/write | Resource bounds | Transition | Grantor/revocation |
|---|---|---|---|---|
| web_dashboard | Entry and permitted navigation only, no automatic totals/queue/PII | Active selected Host | None | Owner/Manager Staff ceiling; revoke entry immediately |
| reservation_queue_read (proposed) | Opaque booking reference; booking-specific display name (first name + surname initial, reference-only fallback); venue/offering/resource display label; reservation start/end; party size; canonical status | Explicit Host and venue/resource IDs; Event IDs for linked booking only; interval within one assigned operational shift/session, max24 elapsed hours/request; max100 rows/page, rate limited, no bulk endpoint | Read only; intersect row scope with grant and authorized interval | Owner/Manager; active grant/expiry each page; dates cannot open historical browsing |
| reservation_check_in (proposed) | Opaque booking reference, idempotency token, expected state/version; server resolves target, stamps actor/time, writes only arrival | Same bounded resources; read never grants write, write never implicitly grants queue; reference confirmation returns minimal outcome | Existing eligible approved/confirmed -> checked_in during validated service window; repeated request has one effect; already-arrived result no extra mutation | Separate Owner/Manager grant; deny expired/revoked even with page already open |

Allowlist excludes auth/customer user_id, surname beyond initial by default, phone/email/address, private/free-form notes, sensitive traits, customer history, full joined profiles, payment instruments, credentials and exports. Booking name is deliberate new bounded PII access authorized in this attachment, never previously approved/deployed by assumption. If safe minimization is unavailable show reference; duplicate names use reference, not contact lookup. Internal resource IDs do not authorize exposing personal identifiers.

Window bounds use actual venue/service scheduling and existing Event/Session envelope. Cross-midnight/DST must resolve actual service instants in013/016; UTC-date equality is forbidden. Missing/ambiguous window denies arrival until resolved. No invented lifecycle state, timezone schema migration or indefinite employee-history access. The24h request cap is reversible and does not change Event lifecycle.

Staff cannot approve/reject/cancel/refund/edit/override capacity/reverse check-in by this default. Semi-Pro arrival never grants Pro ticket scanning.

## D03 Event action/field/scope/transition matrix

| Action | Exact permitted projection/write | Resource bounds | Transition | Grantor/revocation |
|---|---|---|---|---|
| event_operations_read (proposed) | Event ID for selected routing, title, start/end, authorized location label; selected operational item ID, bounded title, order, assigned-to-self boolean and canonical completion boolean where supported | Explicit Event IDs within authorized Host and operational interval; only items approved for employee display | Read only; no attendee list/count/contact, raw assignee ID, audience/custom private fields or unrelated checklist | Owner/Manager within own scope; independent of Event Manager/Scanner; clear cached projection on revoke/switch |
| assigned_checklist_item_complete (proposed) | item ID, expected state/version, idempotency token; server writes completion only and audit | Explicit Event/item, assigned to caller with approved assignment where model requires it | Located legacy event_checklist.is_completed false -> true; repeat true idempotent. No reverse, claim approval, reassign, title/order/structure edit | Separate Owner/Manager grant; active grant/assignment checked atomically; other assignee/revoked assignment deny |
| scanner (existing Pro Host capability) | Preserve bounded ticket scan/check-in and permitted undo contract | Explicit Pro Host-wide grant only | Existing canonical ticket state with replay/undo invariants | Existing governed Host capability mechanism, scope/revocation regression011 |
| exact-Event Scanner (existing independent grant) | Preserve Event Personnel scanner/control activation and scoped scan | Only granted Event; can exist without Host membership | Existing canonical ticket transition | Existing authorized exact-Event grantor; no silent Host-wide/membership expansion |

Canonical mapping remains012/017: dashboard api.ts:640 fetches get_event_checklist_v2; type and event_checklist_items_v2 (baseline SQL:5301) expose assignment without completion. Legacy event_checklist (SQL:28403) has is_completed, assigned_to and claim_status; approve_checklist_item (SQL:3782) approves assignment, not completion. Never substitute that RPC for completion or invent a done state. Trace supported callers/signatures and integrate verified canonical completion or a separately reviewed additive proposal. Until this gate passes proposed write is unimplemented/denied; useful completion stays mandatory, not silently removed.

## D04-D06 entities, onboarding and surfaces

Host owner_user_id binds personal Auth while Host identity/assets survive transfer. Venue is location; offering and bookable unit/resource distinct. hosts.tier=user and missing proposed historical handle are005/016/019 compatibility checks, not a new sale tier or permission to merge entities. Manager creation must carry selected Host authority through verified existing contracts; create_venue_v1 legacy auth.uid is not distinct-account proof.

Self-signup -> @username lookup -> real user_id -> pending invitation -> recipient acceptance -> bounded relationship. Minimal rate-limited lookup, no contacts directory/employer passwords. Expired/reused/wrong-recipient invites and revoked issuer deny; duplicate retries idempotent. Transfer email resolution stays separate.

Private Personal workspace lists own managed/work relationships. Public Person /u/:handle, Host microsite /organizers/:id, Venue /venue/:id and Event /e/:id retain discovery/information/bookings and entitled purchase links. Existing private Dashboard stays operational. Transfer preserves Host URLs/assets, not personal identity or unrelated Hosts. Legacy links/deep links remain; no public team directory, vanity migration or replacement Dashboard.

## D07 reversible sandbox port and provisional load profile

Under015 map existing order/reservation states before implementation. Provider-neutral port input: internal order reference, minor-unit amount, currency, idempotency key. Output: provider reference and opaque sandbox checkout/session outcome. Operations: create checkout, query status, cancel authorization where supported, request full/partial refund under approved policy, verify raw-body webhook signature, normalize event and reconcile missing/out-of-order events. Persist provider event identity and guarded state version atomically with inventory/issuance. Signature authenticity does not establish amount/currency/order/transition validity. Secrets stay server-side; logs redact contacts/payment tokens. Simulate timeouts, duplicate/out-of-order events, invalid signatures, mismatch, retry/oversell, then require same contract against the actual selected-provider sandbox. No invented DB/RPC signature is approved.

Provisional isolated029 profile, NOT measured capacity/SLA: two active Hosts, at least20 Events, ten venue/resources,10000 ticket/booking rows including sold/used/cancelled/protected records;100 concurrent ordinary-user sessions,20 reads/s and10 mixed writes/s for15 minutes after warmup;50 simultaneous attempts at last capacity unit. Starting targets p95 read<=1000ms, write<=1500ms excluding separately measured provider latency; unexpected errors<1%, zero oversell/duplicate issuance/cross-scope disclosure. Loading/error/backpressure remains correct. Bind actual fixture/hardware/provider latency; revise reversible load assumptions with evidence without erasing correctness invariants or claiming targets met.

Critical D07 remainder: evidenced JoinFolk provider and applicable fee/cancellation/refund policy. Routine delegation chooses neither commitment nor financial terms. Track002/015 decision checkpoint; resolving it does not require implementing015 or completing its code dependencies. Independent003 remains ready. Only live onboarding/credentials/activation belong to HOLD-PAYMENTS-LIVE. Denominator stays provisional until critical disposition.

## Positive/negative acceptance and realistic fixture

004 uses generated local Auth users through Admin APIs with real login: OwnerA, ManagerA, StaffA, OwnerB, StaffB, exact-Event-only Manager/Scanner, guest. HostA Semi-Pro has two venues and bookings with/without Event; HostB Pro has ticket Event. One person also works in unrelated Host with different rights. Include nonempty contact/private-note/customer-history data, duplicate/minimized names, canonical pending/approved/confirmed where present/cancelled/rejected/checked_in records, assigned/unassigned items, sold/used/last-unit inventory, expiry/revocation, cross-midnight/DST. Never raw auth.users inserts or persistent persona reset.

Positive: Owner/Manager entitled creation/operation; separately granted Staff queue/arrival/schedule/assigned completion; exact-Event personnel without Host membership; self-signup/invite acceptance; zero-capability membership preserved; accessible admission proof and booking confirmation after refresh; transfer preserves Host URLs/assets.

Negative: entry-only denies data/write; wrong Host/venue/Event/item/interval/assignee; absent/false/expired/revoked grant, too-wide pagination, manipulated grant, unaccepted invite, Manager peer promotion/removal/transfer/refund/secrets/export deny. Protected nonempty fields must be absent in network AND UI. Direct URLs and ordinary-user RPCs both deny. Concurrent revocation/arrival/completion and duplicate requests have one authorized effect. Read cannot write, arrival cannot list, Event read cannot scan, exact-Event grant cannot act Host-wide, Semi-Pro cannot sell tickets.

Owning browser/native acceptance: real distinct logins, direct URL/refresh/host switch/back/stale cache/session expiry, request failure distinct from empty, keyboard/accessibility/locales. Physical supported native build is mandatory where applicable; API/SSR is no substitute. Independent security028 and populated upgrade030 remain mandatory. No runtime tests executed by this document.

## Official pattern references

Eventbrite separates attendee check-in in its [permissions glossary](https://www.eventbrite.com/help/en-us/articles/362073/) (official search excerpt; full page fetch429). Shopify explains [roles grouping granular permissions](https://help.shopify.com/en/manual/your-account/users/roles/). Square documents [location-bounded team access](https://squareup.com/help/us/en/article/8356-add-and-manage-team-members). These inform operation/resource separation, not JoinFolk policy or import of credential/payroll/export/full-customer features. Retrieved2026-09-08; bounded-contract-observations.json records results and limits.

## D07 final Owner-approved financial contract (2026-10-04)

Supersedes the "Critical D07 remainder" paragraph above (provisional sandbox port and load profile stay adopted). Full contract: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-002/d07-owner-decision-20261004/D07_CONTRACT.md. Stripe Connect V1 provider behind a provider-neutral adapter; platform fee 0; provider cost on Host/organizer side, no buyer surcharge; EUR launch; cards + Apple Pay/Google Pay where eligible; Host owns routine refunds (Ops not routine owner); controlled manual full+partial refunds to the original payment method; Host-cancelled paid entitlement = full buyer refund, no fee deduction; buyer cancellation follows published Host/Event policy subject to mandatory law; failed/expired = no refund; duplicate successful charge reconciled and fully refunded, entitlement exactly once; disputes via Stripe lifecycle + reconciliation; free tickets provider-independent; real Stripe sandbox acceptance mandatory in 015; legal/compliance separate. Legal/compliance review and live activation (HOLD-PAYMENTS-LIVE) remain separate; real Stripe sandbox acceptance is mandatory in JF-CLOSE-015.
