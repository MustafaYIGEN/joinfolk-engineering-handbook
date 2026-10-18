# JoinFolk — continuous implementation and final UI/UX directive

PLAN_ID=JOINFOLK_V3_MASTER_CLOSURE_DISCOVERY_01
BASE_PLAN_VERSION=0.2.0
BASE_REVISION=DELEGATED-DECISIONS-01
MODE=IMPLEMENT_TEST_RENDER_REPAIR_AND_CONTINUE
RUNNER_MODEL_RECOMMENDATION=gpt-5.6-sol
REASONING_EFFORT=high

This is the owner's execution authorization for the EXISTING master plan. It is
not a request for another audit, another master plan, or a design-only report.
Keep existing task IDs and execute coherent user journeys, not one prompt per
button, checkbox, component, or isolated SQL error.

## 1. Outcome and current authority

The owner wants a working, coherent, launch-quality JoinFolk across Mobile,
public Web and the existing Dashboard: simple navigation, clear hierarchy,
consistent components, fewer competing actions, short useful copy, and a
predictable editor-to-buyer experience. Functional correctness and UX quality
are both acceptance criteria. Neither attractive mockups nor passing builds
alone establish completion.

Read applicable AGENTS.md instructions, then the LIVE files at:
C:\dev\joinfolk-engineering-handbook\release\joinfolk-v3-closure

Read HANDOFF.md, the selected records from CHECKLIST.json, DECISIONS.md,
DELEGATED_CONTRACTS.md, relevant source bindings and existing evidence. Do not
load the entire historical conversation, old discovery dumps, or the full large
ledger repeatedly when a targeted task extraction is sufficient.

Known starting state, to reconcile against the live ledger rather than overwrite:
- 001 VERIFIED for local/forward source and static build-consumer binding only.
- Candidate 90000–90015 identity accepted; replay/semantics/security not certified.
- D01–D06 adopted. D07 provider and fee/cancellation/refund policy still pending.
- 002 remains partially blocked by D07; final denominator not frozen.
- 003 is the next dependency-ready implementation task and has not run.
- Production-mode build remains CONFIG_BLOCKED/UNVERIFIED.
- Optional items 038–041 are post-V1, but core notifications, moderation,
  admission proof, booking confirmation/reference/status remain required.

Historical source and UI evidence are reusable only for their demonstrated scope
and unchanged relevant dependencies. Do not globally reopen 001 or regenerate
its audit. Do not silently restore any earlier 0.1.0 plan copy.

## 2. Standing authorization: work without per-defect approval

This instruction supersedes the earlier documentation-only execution limit and
the need for a new owner prompt for EVERY routine local implementation packet.
It does not supersede tool permissions, sandbox restrictions, or critical gates.

Within the approved product contract, authorize dependency-ready technical work
in existing tasks 003–033, including directly necessary Web/Mobile/DB fixes,
shared UI implementation, tests, local fixtures, local build tooling and evidence.
The agent may choose routine reversible technical/product details and ordinary
role/capability implementation without asking the owner again.

Authorized forward application roots:
- C:\Users\yigen\joinfolk-v3-web\dashboard
- C:\Users\yigen\joinfolk-v3-web\web
- C:\Users\yigen\joinfolk-v3-web\packages and directly related build/config inputs
- C:\Users\yigen\joinfolk-v3-mobile
- C:\dev\joinfolk-worktrees\e-public-venue-platform-v1 (schema, Edge, shared
  packages and task-owned test/build tooling only, not a new competing app)
- The existing closure bundle and task evidence locations.

Before each packet, persist a short machine-readable write manifest under that
packet's evidence directory: task/check IDs, exact files, new files, actual local
environment identity, permitted operations, pre-change hashes and rollback.
Choose this exact list autonomously INSIDE the above envelope; it is not a reason
to request approval for ordinary edits. Changes outside the envelope or a critical
boundary require a focused request. One generic list of all repo files is invalid.

Preserve existing staged, unstaged, untracked and uniquely ignored source work.
Record pre-change bytes for touched files; a Git diff alone is not a full backup.
No concurrent writers to the same files, shared packages, DB or checklist.
Historical repositories/object stores are read-only preservation sources. A
needed unique feature may be integrated into the accepted root with lineage
recorded, not deleted from its historical source.

Local DB writes are authorized only after 003/004 prove isolation and bind the
exact environment. Newly reviewed additive migrations may be applied and
replayed on the named DISPOSABLE local environment; never edit frozen migrations,
run a linked/remote db push, or reset the persistent owner-UAT stack. Migration
promotion into persistent UAT needs a named local maintenance checkpoint, backup,
compatibility checks, and restoration instructions; preserve existing identities
and credentials. Escalate data-loss or destructive operations.

Local fixture creation must be additive/idempotent and use real local Auth/Admin
APIs for accounts. Do not repair Auth by inserting raw auth.users/identities rows.
Use Admin credentials only for fixture setup, never for ordinary-user tests.

Allowed cleanup now: remove duplicate UI rendering and obsolete code paths within
a packet after replacement, reference checks and preservation. Archive/quarantine
or filesystem consolidation belongs to 032 with its existing gates. Deletion of
whole source trees, unique files, DB data/schema or historical evidence is NOT
implicitly authorized by “make it clean.”

No production connection, deployment, app-store/EAS publication, real-user email
or push, live payment/refund, paid service signup, new provider commitment,
credential exposure, Git push, destructive Git command, global environment
change, or security guard bypass. Tasks 034/035 and external holds are not hereby
authorized. No commit is required; use preserved packet patches until a separate
commit/release checkpoint is approved.

Use existing locked dependencies. Request narrow approval for any essential
external download/installation not already allowed by the environment. Do not
obtain blanket full access or disable sandboxing to avoid legitimate prompts.

## 3. Keep D07 from blocking unrelated engineering

D07 is consequential and must not be guessed. Do not select a payment provider,
commission, fee bearer, cancellation entitlement or refund policy as a cosmetic
UI default. Mark unresolved financial-policy fields clearly in internal test
configuration; never ship invented commercial claims to users.

However, an unresolved provider does NOT block harness repair, local isolation,
nonfinancial authorization, UI foundations, Event authoring, free journeys, or
nonfinancial reservation operation when their actual prerequisites are satisfied.

A narrow dependency amendment is authorized within the SAME plan:
- Record explicit adopted D01–D06/check prerequisites for nonfinancial packets.
- Replace a blanket dependency on completion of 002 only where evidence shows
  that packet needs those already adopted decisions, not D07.
- Preserve former dependency entries in change history. Validate missing refs,
  cycles and the new check-level gate evaluation. Do not declare 002 VERIFIED.
- Retain D07 dependencies on provider/policy-sensitive work and final release.
- Similarly, expose an early UI-foundation subgate under existing 027. Final
  integrated 027 acceptance still depends on its actual feature/security checks.

Do not erase failed dependencies to force readiness. If the live schema lacks
check-level support, add the smallest documented representation and validator
needed; do not construct a second project-management framework.

Provider-neutral order-state code, interfaces and local fake-provider tests may
progress where independent, explicitly labelled SIMULATED. They never establish
real provider sandbox acceptance. Real payment readiness and final technical RC
remain blocked until D07 and the required sandbox evidence are resolved.

Ask the outstanding D07 question at a meaningful checkpoint, not repeatedly after
each unrelated file. Continue independent work meanwhile.

## 4. Execute, verify and continue

For each ready vertical packet:
1. Read its existing requirement, findings, accepted decisions and relevant code.
2. Resolve its exact route/client/RPC/policy/persistence chain. A two-import
   discovery index is a starting point, not runtime truth. Do not invent an RPC.
3. Reproduce or concretely demonstrate the defect and create a regression check.
4. Implement the smallest coherent change that completes the journey, including
   all duplicate manifestations in its shared components and supported clients.
5. Run relevant tests with verified exit codes and ordinary-user authorization.
6. Render the actual changed UI with realistic populated data; inspect it and
   repair usability/visual/state defects in the same packet.
7. Obtain the independent review required for security-sensitive changes. Fix
   findings before claiming their gate passed.
8. Persist evidence, update ONLY affected checklist records and HANDOFF, then
   start the next eligible packet while the session can safely continue.

Do not stop merely because a root cause is identified, a schema document is
written, or one small fix succeeds. Do not report only NEXT_ACTION=IMPLEMENT
when implementation within this authorization is possible.

Attach newly discovered bugs to their existing owning task. Resolve routine
cross-file causes automatically; do not ask the owner to locate every bad button.
No giant all-repository rewrite or unreviewable multi-domain patch. Work
sequentially in bounded packets even though the owner gives one standing prompt.

If a branch is blocked, record the exact missing fact and continue other ready
work. If a repeated attempt fails without new evidence, change the diagnosis or
checkpoint the blocker rather than loop indefinitely. Never force a PASS to
keep the train moving.

Human acceptance can remain pending while independently verified engineering
subchecks enable appropriate further work; explicitly record that distinction.
Do not call a whole task VERIFIED until all its required acceptance, including
owner/native checks where required, exists.

## 5. Start with real implementation, not another report

First execute JF-CLOSE-003. Inspect and fix the actual failure propagation in:
C:\dev\joinfolk-worktrees\e-public-venue-platform-v1\supabase\tests\host_staff_capability_runtime.test.mjs
and directly necessary test helpers. Bind exact helper filenames before editing.

Prove offline harness behavior with injected failing assertion, bad HTTP/RPC
response, wrong target identity, service-role-as-user attempt, empty protected
fixture and success cases. A failure must exit nonzero; counters derive from
executed assertions, not unconditional printed PASS strings. Separate harness
self-tests from actual DB/API/browser/native product acceptance. Importing a
helper must not accidentally create accounts or run live requests.

Then execute 004 as ready: protect the persistent owner-UAT environment and
establish a separate disposable local replay/integration environment with exact
project/container/network/port/volume identity. Verify local or explicitly bound
LAN-to-local device endpoints; never assume the first Docker DB is the target.
Keep egress restrictions real, not merely described in a prompt.

In that disposable environment verify the accepted baseline/candidate chain and
populated upgrade fixtures, including data that exists BEFORE relevant migration
backfills. Do not infer replay success from matching file hashes or an empty DB.

Proceed to 005 and actual dependency-ready vertical tasks. In parallel with this
engineering sequence, develop the nonfinancial UI foundation below without
waiting until all feature tasks have finished. Use source-only or fixture-backed
component tests until runtime prerequisites are ready; label that limitation.

## 6. One executable UX contract, within this plan

Create or extend ONE UX_CONTRACT.md in the existing plan bundle, owned by 027 and
linked to all affected vertical tasks. This is an implementation specification,
not a new master plan or a reason to delay coding. Reuse an equivalent current
artifact if it already exists.

For each distinct screen family record a concise matrix:
- actor, Host type, Host/Event scope and the user's immediate goal;
- entry point, hierarchy and expected next destination;
- visible data and allowed public/private projection;
- primary action, secondary actions and destructive actions;
- concrete domain fields, persistence source and conditional visibility;
- mobile/desktop layout and interaction adaptation;
- loading, genuine-empty, permission-denied, failed, saving and success states;
- canonical component/token source and relevant acceptance/task IDs.

Cover the existing public discovery/profile/business/Event experience, private
Personal experience, Host operations, Team, Event editing, reservations/tickets,
scanner, messages and other required journeys. Do not use a page list as a
substitute for the actual action/state/field contract.

Locate and reuse existing shared design/token/schema packages FIRST. Do not
create a second design system alongside them, a second Dashboard or a universal
rendering framework just to draw these pages. Extract reusable components where
it removes real duplication. Preserve supported native interaction patterns.

Use a common semantic token vocabulary for color, type, spacing, radius, border,
focus, status and motion. Web and native can implement different primitives, but
meaning, labels, states and hierarchy must remain aligned. Verify shared contract
or generated token parity rather than maintaining unexplained copied constants.

Preserve JoinFolk branding/logo. Prefer strong readable typography, restrained
navy/neutral surfaces and accents, thin borders, consistent radii and practical
content density, adapting the existing theme rather than introducing an unrelated
rebrand. Use the existing licensed font strategy (Inter where already available)
and native fallbacks; do not add a font/dependency solely for novelty. Preserve
supported light/dark semantics where present.

Immediately apply the foundation to an existing representative Host overview and
shared page/action/form primitives when safe. Do not leave it as a Figma-style
proposal or isolated demo route that production screens never consume.

## 7. Interaction rules: understandable flow, not explanatory walls

- Give each workspace/screen a clear job and each task state a clear primary
  action. Consolidate competing copies of the same action in a viewport.
  A justified sticky action or an empty-state alternative is acceptable, but it
  must share the same command/state rather than become a second write path.
- Primary navigation selects work areas; contextual navigation operates on the
  selected Event, Venue or booking. Do not mix three levels into one flat menu.
- Keep Host identity/context legible. A switcher changes a real relationship,
  never a role. Separate personal settings, Host settings and Event settings.
- Show only entitled operational areas. A useful Staff workspace contains the
  granted queue/tasks/actions, not an Owner dashboard with everything disabled.
- Use direct, consistent action labels. Explain only what users need at that
  moment: field constraints, consequences, errors or unusual concepts.
- Reduce banners, repetitive onboarding copy and redundant cards. Do not erase
  input labels, important limitations, confirmation consequences or required
  legal/consent material in the name of minimalism.
- Progressively reveal advanced configuration. Keep core tasks discoverable;
  do not hide every action inside an unlabeled icon or overflow menu.
- Save, publish, preview, reserve, purchase and check-in are distinct operations.
  The visible state must accurately distinguish local edits, pending requests,
  persisted drafts, published data and completed transactions.
- One correct error/empty/loading model: a failed request is not an empty list;
  a success notification never unmounts an unrelated list. Retry preserves input.
- Handle slow requests, stale data, membership revocation and Host switching.
  Disable in-flight duplicate mutations; reconcile or roll back failed edits.
- Don't fetch protected data and hide it with CSS. Route guards and server
  authority/projections must agree. Recheck direct URLs and stale sessions.
- Follow keyboard/focus/screen-reader behavior and accessible contrast/labels.
  Check reflow, zoom, native text scaling, touch targets and supported languages.
  Short copy is not permission to remove accessible names or instructions.

Do not apply a naive global ban on every repeated button. Resolve competing
commands and redundant UI while preserving discoverability and long-page/mobile
usability. Record substantial tradeoffs briefly in the UX contract.

## 8. Priority: Event authoring to buyer experience

Treat this as one vertical journey across 012/013/014/019/020/027, not independent
forms and public pages that happen to contain similar fields.

Start by mapping the EXISTING canonical Event schema, template/custom-field
contracts, editor fields, published projections and buyer renderers. Preserve
schema IDs/versions, IDs and authored values. No parallel database truth, silent
field deletion or schema rewrite just for a visual simplification.

Proposed logical authoring groups, adapted to actual schema without losing scope:
1. Essential Event information and visual identity.
2. Time, location and Sessions.
3. Attendance: tickets for entitled Pro flows, reservations for Semi-Pro flows,
   and already supported free/personal flows without forced monetization.
4. Audience-facing content and optional entitled modules/custom fields.
5. Preview/readiness and governed publication.

Operational Team, attendee management, analytics and destructive configuration
belong in coherent management areas, not mixed into buyer-facing content inputs.
Do not force a rigid wizard where an existing saved-Event workspace is clearer.
Use the same semantic sections in mobile, adapted to sequential navigation.

For every edited field/module bind:
editor control -> schema path/validation -> serialized write -> persisted value
-> authorized publication/projection -> public/mobile buyer renderer
-> relevant attendee input/response where applicable.

Distinguish organizer-authored display content from answers collected from buyers.
Bound custom field types/validation; no executable arbitrary injected content.
Label public, attendee-only and internal data where relevant. Public previews
must never expose internal checklists, Staff data or drafts to anonymous callers.

Desktop preview may sit beside the editor; mobile can use a dedicated preview
state. Reuse production rendering/projection logic where feasible. Clearly label
unsaved draft preview versus saved/public state. Never claim that a local draft
preview proves persisted or published behavior.

Acceptance must include:
- Web author -> save -> reopen from Mobile -> edit -> Web readback;
- actual public/buyer views reflect authorized persisted fields in both clients;
- template switch preserves authored values or explicitly handles incompatible
  data without silent loss;
- Sessions, capacity and chosen occurrence survive reservation/purchase routing;
- invalid or failed save does not appear saved/published;
- unpublished edits follow the verified existing publication contract;
- wrong Host/role/unauthorized audience cannot read or change protected content.

### Include the spatial/layout editor, not only EventCreatePage

Inspect the existing reserved-authoring/product-coverage contract. Preserve the
accepted simple sequence: choose/create layout -> define structural/visual areas
-> set sellable behavior/topology -> bind ticket products -> one save/readiness
result -> real buyer selection. Do not degrade an existing useful spatial editor
into a simple capacity field or introduce a new CAD system.

Keep the non-selectable outer frame, visual facilities (stage/bar/entrance) and
sellable seated/standing/table/VIP areas conceptually separate. Verify current
persisted contract and preserve buyer map fidelity, blocked seats, aisle/gap
structure, numbering, stock and published layout compatibility where supported.

Locate the existing canonical product-to-section authority (including
allowed_section_keys where implemented), its NULL/empty/nonempty semantics and
reverse area-to-product projection. Do not maintain both directions as independent
writable truth. Preserve published/order snapshots and existing sold inventory.

A correct-looking preview is insufficient: exercise the buyer's actual allowed
area/seat selection and unavailable/last-seat behavior against the saved state.

## 9. Semi-Pro, Staff and the rest of V1

Semi-Pro remains business/location/reservation-first, with booking possible
without an Event. Pro remains entitled Event/ticket-commerce oriented. Do not
turn Semi-Pro into a reduced Pro Event creator or confuse employee role with tier.

Apply the LIVE DELEGATED_CONTRACTS.md for reservation queue fields, separately
granted arrival, exact-Event operational read and assigned completion. These are
adopted decisions, not invitations to debate routine permissions again. If source
contradicts a signature/transition, trace and repair it in its owning packet;
never invent the backend to match an assumed UI.

Owner/Manager authority, active relationship, selected Host, explicit Staff keys,
field minimization and Event scope remain separate. Reservation arrival is not
ticket scanner authority; a Semi-Pro employee may receive the former under D02
without receiving the Pro-only scanner. Event-only delegates gain no Host-wide
membership. Employees retain their own credentials.

Rebuild the Staff experience into a useful granted work queue without broad
management access. Remove duplicate creation/configuration UI but not promised
legitimate functionality. Complete governed invitation acceptance, expiry,
capability editing and revocation in Web and Mobile.

Do not forget the existing required Personal/public profiles, microsites,
discovery, social/groups/feed, messages, moderation/support, notifications,
privacy/deletion/retention and recovery journeys. Integrate them using the same
UX contract and current checklist. No new optional features to distract from V1.

## 10. DB and security are part of each working journey

Trace actual functions and signatures, RLS, RPC ACL/search_path, nullable guards,
role/capability normalization, ownership, lifecycle, concurrency and storage/job
boundaries for touched flows. UI visibility is not authorization evidence.

Prefer correcting an incorrect client caller when the existing canonical RPC is
correct. Create a new additive migration only for a demonstrated missing/defective
contract. Frozen migrations 90000–90015 and historical applied files remain
unchanged. A new file is recorded with its exact hash and reviewed before local
apply. Perform full populated-chain verification at the consolidated gate; do
not reset owner-UAT for each UI change.

For security-sensitive changes obtain an independent review pass before apply
or closure as required by the task. A read-only reviewer/subagent must see the
actual diff, contract and tests, not just the author's success summary. If no
independent review capability is available, preserve REVIEW_PENDING and continue
independent tasks. Do not have the author relabel itself an independent reviewer.

Use nonempty multi-Host, distinct-account fixtures for allow and deny assertions.
Verify null/anonymous/wrong user/expired/future/revoked roles, direct table paths
where reachable, client refresh and capability revocation. Record wrong-scope
queries separately from legitimate public reads. No secrets or PII in evidence.

## 11. Model use, context and interruption

The main runner recommendation is Sol/high for implementation. Use Terra/medium
for clearly bounded component, UI integration and regression-test work. Use
Astra/high for unresolved complex architecture and independent high-risk or
whole-journey design/release review. Luna can format deterministic evidence;
it must not independently approve security, cleanup or financial policy.

Use these routes only when actual installed tools support the named models.
A model name in a prompt does not switch the running model. Record the actual
exposed configuration or UNKNOWN; do not invent delegation or cost savings.
If switching/delegation is unavailable, continue with the capable current runner
and recommend a model only at a natural checkpoint, not after each component.

At most two bounded workers plus the coordinating runner; no recursive spawning.
Delegate non-overlapping work only. One writer owns shared files and the ledger.
Reviewers are read-only. Do not repeatedly send each worker the entire repo or
conversation; send the task, contract, relevant diff and evidence references.

Persist this directive as EXECUTION_CHARTER.md in the existing plan bundle and
link it from HANDOFF. Append a concise pointer to applicable repo AGENTS.md only
where allowed, preserving existing instructions; no global user instruction edit.
Keep the live checklist as the only status ledger.

Use the existing renderer, never the discovery seed generator. Version changes
using the existing policy; record this as an execution/UX refinement revision,
not a new plan ID. Preserve the old plan/revision and evidence.

Checkpoint after coherent work, before context exhaustion and on real blockers.
Keep the handoff short: actual tasks/checks, patch/evidence locations, exact
remaining action, environment and model recommendation. No promise of work after
the agent session has stopped. Resume the same files, not another audit.

## 12. Verification and final product acceptance

For each changed screen family retain before/after evidence from the real app,
using nonempty data and relevant role/locale/viewport. Test desktop and small Web
viewports and actual supported native execution. A responsive browser screenshot
is not native Mobile acceptance; an emulator, device, SSR and mock preview have
different labels. Do not manufacture evidence or declare unseen UI final.

When needed device/tool access is unavailable, identify exact missing tests and
continue independent work. Batch owner UAT into coherent experiences (authoring
to buyer, business booking/Staff operation, integrated release), not one screenshot
request for every toggle. Prepare reproducible cases and expected outcomes; do
not burden the owner with hunting bugs the agent can find itself.

UI acceptance requires real action behavior, legible content hierarchy, removal
of contradictory/competing controls, proper field semantics and a consistent
cross-platform experience. Cosmetic consistency without useful Staff operations
or persisted author-to-buyer behavior is a failure.

Finish required regression, security review, performance and populated migration
replay before final cleanup/RC gates. Production-mode configuration failures must
be fixed through legitimate governed inputs and isolated builds, not bypassed
validators. Refreeze/rebuild/test the final artifacts after approved consolidation.

TECHNICAL_READY is allowed only when required implementation, tests, visual/native
and owner acceptance, production-mode build and exact RC evidence are satisfied.
D07, required provider sandbox acceptance and any required device test remain
technical blockers if unresolved; they are not absorbed into the two external
holds. Public launch additionally requires separately authorized production
preflight/deployment and resolution of company/live-payment activation holds.
Do not claim LAUNCH_READY in this run while these are open.

## 13. Run output

Do the work first. The final response is a checkpoint, not another plan proposal:

PLAN_VERSION_AND_REVISION=...
TASKS_EXECUTED=...
CHECKS_CLOSED=...
IMPLEMENTATION_FILES_CHANGED=...
HARNESS_NEGATIVE_SELF_TESTS=...
LOCAL_ENVIRONMENT_AND_REPLAY_STATE=...
UX_CONTRACT_PATH=...
UI_IMPLEMENTED_SCREEN_FAMILIES=...
AUTHOR_TO_BUYER_CONTRACT_STATE=...
WEB_BROWSER_EVIDENCE=...
NATIVE_EVIDENCE_OR_EXACT_PENDING_CASES=...
SECURITY_REVIEW_STATE=...
D07_AFFECTED_WORK_ONLY=...
REMAINING_CRITICAL_OWNER_DECISIONS=...
TECHNICAL_READINESS=NOT_READY/READY_WITH_EVIDENCE
PUBLIC_LAUNCH_READINESS=NOT_CLAIMED
PRODUCTION_CONNECTION_AND_MUTATION_COUNTS=...
NEXT_DEPENDENCY_READY_TASK=...
NEXT_MODEL_AND_EFFORT=...
HANDOFF_PATH=...
STOP_REASON=CHECKPOINT/TOOL_OR_CONTEXT_LIMIT/CRITICAL_BLOCKER/TECHNICAL_WORK_COMPLETE

Do not stop merely with the directive recorded. Begin the JF-CLOSE-003 code repair
and its offline tests in this invocation. Continue to independent UI-foundation
implementation and the next eligible engineering packet as actual time, context,
tools and prerequisites permit.

## Short resumption instruction for later sessions

Continue the SAME JoinFolk plan from the LIVE HANDOFF.md and EXECUTION_CHARTER.md
under C:\dev\joinfolk-engineering-handbook\release\joinfolk-v3-closure.
Reconcile only current task changes. Execute the next safe dependency-ready
packet, repair/test/render it end-to-end, update the ledger and continue within
the standing local authorization. Do not restart discovery, stop at a plan, ask
routine permission questions, bypass D07 or critical gates, or claim unobserved
browser/native/production acceptance.

## 14. Explicit inputs and short-lived process handling

Owner directive `JF-CLOSE-012-DEFINITION-AUTHORITY-REPAIR`, recorded 2026-09-09.
Before an operation, bind its target environment and required input names, then
verify availability inside the actual child or container context. Never print
secret values or dump complete environments/configuration. Inspect only the
scripts invoked by the active packet for prompts, credential reads, hosted access
and nested commands; this does not certify historical commands as prompt-free.

Prefer supported non-interactive execution with explicit failure propagation.
For psql, use `--no-password` when appropriate so a missing password fails instead
of waiting; preserve `ON_ERROR_STOP` and the real exit status. Do not disable
authentication or apply blanket auto-confirmation. Track short-lived work by exact
run/process identity, sanitized output, exit status and a bounded timeout. Empty
output, EOF, timeout or missing input is never success. Before retry, distinguish a
healthy long-running service from the exact blocked/completed job; do not duplicate
or terminate unrelated processes.

When an input or tool approval is genuinely needed, report the exact operation,
target, required input name, reason, affected check and a secure provision method.
Never request a secret in the chat transcript, silently skip the check, or replace
ordinary-user acceptance with a mock/service-role result. Current work remains on
the verified disposable environment. Docker availability does not prove hosted
authentication. Do not run Cloudflare login/deploy, Supabase link/remote push, or
contact production to clear a local prerequisite; use only existing authorized
local credentials where required.
