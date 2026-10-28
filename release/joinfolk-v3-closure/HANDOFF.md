# HANDOFF — CG-08 definition authority: canonical promotion (2026-09-30)

- Platform commit `edb783e47806a2b18828c9b8108ff0ab41314a8f` (parent 334858cc): `supabase/migrations/20260917120028_event_definition_host_authority_v1.sql` (sha256 76082E4A...4FA7; body from `BEGIN;` byte-identical to historical 20260909110000 EACFD870...E694, only version + provenance header differ) + SQL and static contract tests. Historical file/overlay/evidence preserved unchanged.
- NULL owning_host_id: validated CHECK makes it a Personal/system Event only; Personal creator keeps access; removed Host creator loses it by design. No backfill.
- Verified: pre-fix catalog rebuilt from canonical predecessor, new file -> approved md5/ACL, 697-row snapshot diff = 3 functions only; SQL contract 41/41 (fails pre-fix); node 15/15; run02 applied idempotently (ledger 46), matrix 24/24; browser 7/7 reused. Independent review APPROVE_WITH_CONDITIONS (conditions recorded). System-managed runtime denial still PENDING (no canonical system profile).
- run02 recipe: SCHEMA_APPLY_BINDING.v3.json (44 files + canonical file). Production NO OPERATION. Acceptance owners: JF-CLOSE-030 consolidated chain, integration, production.
- Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/canonical-forward-20260930`. Next: see CHATGPT_BRIDGE.txt.

---
# HANDOFF — CG-08 definition authority: LOCAL run02 apply (2026-09-30)

- Cause: run02's definition read/save guard was creator-only (`events.host_id = auth.uid()`), so Managers got EVENT_OWNER_REQUIRED. Repair `20260909110000_event_definition_host_authority_v1.sql` (sha256 EACFD870...E694) exists only untracked in worktree e-public-venue-platform-v1; NOT in canonical final-integrated-platform-v1 (334858cc).
- Done: fresh independent exact-diff review (APPROVE_WITH_CONDITIONS), applied byte-for-byte to LOCAL run02 only; matrix before 0/6 Manager cases -> after 24/24; Manager browser 5/7 -> 7/7; platform contract test 9/9; run02 overlay + SCHEMA_APPLY_BINDING.v2.json + RUNBOOK addendum keep it across lifecycles. System-managed runtime denial still pending (no canonical system profile).
- States: canonical source = absent; run02 = applied/verified; production = untouched. Subgate stays VERIFY_PENDING; no status/count/readiness change (evaluate-gates valid). Web/Mobile/Platform sources untouched, nothing staged/committed.
- Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/definition-authority-run02-20260930` (TASK_RECORD.md, PRE_APPLY_RECORD.md, matrix-*.json, browser/). Next: see CHATGPT_BRIDGE.txt.

---

# HANDOFF — Web preview roles/content: LOCAL commit 9c9f975 (2026-09-30)

- Web commit `9c9f975eb6f803dbc92493a3276d03355b8f8453` (parent 80579f1), 7 paths (EventPreviewPage.tsx, en/tr/de/es locales, event-preview-content.test.mjs, test-only run-real-preview-roles.mjs). Mobile 91801eb read-only. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/event-preview-roles-20260930` (EXPECTATIONS_BEFORE_TESTING.md, TASK_RECORD.md, browser/).
- Private preview: Attendance row from explicit Event module flags + existing capabilities; Session end; invalid dates handled; Manager-safe degradation (custom-field section only). Same real-Chrome runner on run02: HEAD 19/27 -> 27/27 (Semi-Pro Owner/Manager, ungranted Pro Staff denial, Pro Owner/Manager, intercepted payloads, en/tr/de/es, 390px).
- CHECKLIST content_gaps: CG-05, CG-06 VALIDATED_LOCAL_COMMIT; new CG-08 (Manager get_event_definition_authority_v1 EVENT_OWNER_REQUIRED, bound to DEFINITION-AUTHORITY-REPAIR) and CG-09 (English-only Event type labels, 027); CG-03 (020) and CG-07 (027) unchanged. No status/count/readiness change (evaluate-gates valid).
- Process: run02 stopped, data restored to its starting state; no task-owned processes. Next: see CHATGPT_BRIDGE.txt.

---

# HANDOFF — Web Event preview content: LOCAL commit 80579f1 (2026-09-30)

- Web commit `80579f13a73c03f9ee7dcc7bddb1249341cf9839` (parent 64a432b), 7 paths: EventPreviewPage.tsx, en/tr/de/es locales (+eventEditor.previewEnds), event-preview-content.test.mjs, test-harness/event-editor-discard/run-real-preview.mjs. Mobile 91801eb untouched. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/event-preview-content-20260930` (TASK_RECORD.md has the source-to-consumer table, pre-change/, before-ledger/, browser/).
- Fixed (class B): private saved preview now shows authored end time and Event type. Real Chrome vs run02 baseline 5/7 -> 7/7 (Pro owner); focused node 12/12; tsc 0; one read-only subagent review, no blocking defects.
- Gaps bound in CHECKLIST.json subgate JF-CLOSE-012-EVENT-EDITOR-CLIENT-NEXT-CANDIDATE `content_gaps`: CG-03 public /e/:eventId fields (020, class D, needs owner decision), CG-05 Semi-Pro/Manager preview + attendance mode (012), CG-06 Session detail parity (013), CG-07 hard-coded Turkish in Sidebar/StaffLayout (027). UX_CONTRACT stale public-page rows annotated. No status/count/readiness change (evaluate-gates valid).
- Process state: run02 stopped (data preserved, task draft deleted); no task-owned Chrome/Vite/shell; temp Chrome profile removed; a stray `python3` heredoc hang of this task was killed. Unrelated 5174/5175/8082/emulator/python 28696 untouched.
- Next: see CHATGPT_BRIDGE.txt.

---

# HANDOFF — Web Event editor Back/Forward guard: LOCAL commit 64a432b (2026-09-30)

- Web commit `64a432b55a9bbed94b11fa3ea693d0f0e0a82bac` (parent a75c696). react-router 7.18.2 data router (module-scope splat route, descendant Routes kept) + useBlocker in EventCreatePage sharing Dialog/dirty state with unsavedChangesGuard; sign-out exempt; RouteErrorFallback keeps ErrorBoundary. No package/lock change.
- Real (run02, real Chrome history): baseline 12/16 -> 16/16; persistence regression 13/13; route parity 12 paths x 2 roles: no diff. Mock harness 28/28. Focused node 44/44; tsc 0/0. Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/event-editor-history-20260930`.
- Open: session-expiry/revocation while dirty untested; address-bar/reload only via browser beforeunload; only Pro owner fixture; 012/027/iOS/public not complete. Vitest default still needs process-local env (not changed).
- Process state: run02 stopped (data preserved); no task-owned browser/server/shell; Notepad opened by this task is the only intentional GUI window; unrelated 5174/5175/8082/emulator/older Notepad untouched.
- Next: see CHATGPT_BRIDGE.txt.

---

# HANDOFF — Web Event editor journey: LOCAL commit a75c696 (2026-09-30)

- Process correction: stalled bash->python3 heredoc chain (20:52) was a previous read-only inspection; only python 47204 stopped. No task-owned shell/browser/server remains except Notepad (bridge copy) and its wrapper bash 21256. run02 started for this task and STOPPED again (data preserved). 5174/5175 Vite, Expo 8082, emulator untouched. Old reviewers bound to 1d18df0 / pre-96de127 diffs.
- Web commit `a75c696e09adb379fa906e946c302076933770a7` (parent 96de127). StrictMode scope-ref defect was production source (re-armed per effect setup). Sidebar/Host boundaries guarded via unsavedChangesGuard.ts (sign-out unguarded; BrowserRouter unchanged).
- Real run02: 13/13 (create/reopen fresh context/edit/failed save with injected 500/scope-change stale read+write/discard prompts/cleanup). Mock harness 26/26 (baseline 6/26). Vitest default needs process-local env (not a CI change).
- Open: Back/Forward guard decision, Semi-Pro/Staff runs, public/media/native/integrated/owner acceptance. 012/012-C2/027 counts unchanged.
- Next: see CHATGPT_BRIDGE.txt. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/event-editor-journey-20260930

---

# HANDOFF — Web Event editor discard prompt: LOCAL commit (2026-09-30)

- Web commit `96de12705fe25b68c3fee3ef53ce2b7e1a4aee38` (parent 1d18df0, tree f721584fe2ad5b0edc8450abadd8a6b5458ee2fb), 17 paths: EventCreatePage.tsx, en/tr/de/es locales, event-editor-discard.test.mjs, test-harness/event-editor-discard/*. Record/evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-012/event-editor-discard-20260930` (TASK_RECORD.md, pre-change/ copies+hashes, browser/ results+screens, test logs). Mobile untouched.
- Requirement: Cancel and Preview-saved used window.confirm; now shared Dialog (Escape/backdrop/Keep editing keep edits; Leave discards; clean and modified-click previews unprompted). Not a rebuild.
- Checks: real Chrome 154 desktop+390px baseline 2/15 -> actual 15/15; node focused 4/4; tsc 0/0; full node 262/263 (known release-root analytics env failure); vitest 146 pass, 1 file env DASHBOARD_RUNTIME_CONFIG_MISSING (unrelated). One read-only subagent review (not owner); modifier-click fixed; scope-change browser scenario not covered.
- Levels: client fixture (mock persistence) only; NO real persistence, integrated build, deployment, native. Sidebar/Host-switch guard still absent (BrowserRouter); dev StrictMode "Loading…" observation recorded only.
- Process state: no task-owned browser/Vite left; run02 not started. 012, 012-C2, 027 counts unchanged.
- Next: see CHATGPT_BRIDGE.txt.

---

# HANDOFF — Web shared Modal dialog: LOCAL commit, check VERIFY_PENDING (2026-09-30)

- Web commit `1d18df040c60883a50faff5e95fa95201669a27e` on `final-integrated-web-v1`, parent `301d458dc4a910ae9537cbb79934eda4b3d9682e`, tree `dd597f9a5215be4ffee149951cbb9268a5e94417`; 8 paths (Modal.tsx, Modal.dialog-contract.test.mjs, test-harness/modal-dialog/*). Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/dialog-20260930/LOCAL_COMMIT_RECORD.json` (sha256 `5a6d8221f637f466f7f37ccb14bfcd1b4879f613c496ff42f875ff33e1184440`). Pre-change copy + hash in `pre-change/`. Mobile commit `91801eb…` untouched.
- Result: `JF-CLOSE-027-UIUX-DIALOG` NOT_RUN -> VERIFY_PENDING only. Real Chrome 154 fresh context, loopback, non-local requests blocked (0): baseline 3/21, actual 21/21; tsc 0/0; focused node 25/25. Synthetic harness imports the real Modal; no real consumer, screen reader, Safari/Firefox, or integrated artifact tested. Full node suite: one pre-existing env failure (JOINFOLK_PLATFORM_RELEASE_ROOT_REQUIRED), unrelated.
- Review: three read-only subagent passes (not owner/human); findings fixed and re-checked; low leftovers listed in the record.
- Not done: fetch/push/merge/deploy; parent 027 and counts unchanged.
- Next (`next_checkpoint`): `JF-CLOSE-012-EVENT-EDITOR-CLIENT-NEXT-CANDIDATE` (ready, IN_PROGRESS; remaining step and write authorization UNCONFIRMED). Fixture blocker stays only with `JF-CLOSE-012-SYSTEM-DEFINITION-RUNTIME`.
- Process state: no task-owned browser/Vite/agent left; temp profile removed; unrelated services and emulator untouched. Pre-edit ledger copies: `before-ledger/`.

---

# HANDOFF — SRC-01 sealed as a LOCAL commit (2026-09-30)

- Owner-authorized local Git only: commit `91801eb88daac42848292fdc93d52ea10d3ec1ba` on `final-integrated-mobile-v1`, parent `d0d6e8c16c2cc443bed70e711f8c53d5534f409c`, tree `e79e22302ffc4984e3a9db02cdd0351f74b2e4b7`, exactly the 13 paths of INTEGRATION_BOUNDARY.json (sha256 `c44d5496147f861d2fc56ff599f5483c7a12fd614174ef30d8bd21330b3cfd68`, unchanged). Pre-checks: branch/HEAD/index empty/13 hashes matched; no hooks, no signing, no .gitattributes; autocrlf=true. Offline 59/59 exit 0 and `tsc --noEmit` exit 0 before and on the committed bytes. Four files (sign-in.tsx, events.tsx, locales/en/events.json, ControlScreen.tsx) are CRLF in the worktree and stored LF; content equal after CR removal; both identities in `LOCAL_COMMIT_RECORD.json` (sha256 `081a81e8f29bc409d5198ae36d08c4be9a9db7dc92979b09314a6b3a1bc732ee`) under `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-r3-owner-acceptance-20260930/`.
- Not done / not claimed: fetch, push, merge, deploy, Build 32 inclusion, fresh remote check, SRC-01 fully VERIFIED, iOS, TalkBack. `JF-CLOSE-007-SRC01-LOCAL` stays VERIFY_PENDING; two R3 scoped subgates unchanged; no count/status/readiness change (evaluate-gates valid).
- Fixture decision: no system-profile fixture work now; it stays the blocker of `JF-CLOSE-012-SYSTEM-DEFINITION-RUNTIME` only. The earlier "004-C3 next" wording is corrected in CHECKLIST history.
- Next (ledger `next_checkpoint`): `JF-CLOSE-027-UIUX-DIALOG` (F-005/UXR-03) — prerequisites UNCONFIRMED: write/run authorization for `final-integrated-web-v1`; backend-free browser fixture.
- Process state: no task-owned jobs; emulator-5554 + adb retained; run02 stopped; no Metro. Pre-edit copies: `before-commit-record/`. Bridge export: `CHATGPT_BRIDGE.txt` (JF-BRIDGE-002); previous export preserved in `bridge-001-20260930/previous-export/`.

---

# STANDING COMMUNICATION SECTION (owner-authorized 2026-09-30; does not expand source, environment, Git or deployment permissions)

- Complete one authorized coherent package (implement, run relevant checks, inspect UI where applicable, resolve in-scope findings, record) before reporting. Batch related permission requests; do not re-request valid permission.
- Keep acceptance criteria stable; reopen a passed check only for a relevant source/dependency change, contradictory evidence or an existing integrated-release check. Never turn a required check into an optional feature.
- Use a separate read-only reviewer when risk or an existing gate requires it, with the final diff and evidence; record reviewed identity and unrun checks; never invent independence, owner acceptance or test execution.
- Full diffs, hashes, logs, screenshots and bindings stay in the evidence tree. No ZIP by default.
- Turkish source reports preserved; instructions/field names English; owner explanations Turkish; exact IDs/paths/hashes kept.
- Never claim direct communication with ChatGPT; a local path is not evidence accessible to the remote reviewer.
- CHECKLIST.json is the only status ledger. `CHATGPT_BRIDGE.txt` (same folder) is a generated export of the latest BEGIN_JF_BRIDGE packet, not a ledger; previous export is preserved under the checkpoint evidence before replacement. Latest packet: JF-BRIDGE-001-20260930-R3-ACCEPTANCE (evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/bridge-001-20260930/`).
- Recommend /clear only after a coherent package, a real decision boundary or a saved interruption handoff, after checking task-owned background jobs.
- Correction (read-only reconciliation, ledger NOT edited): the prior note naming JF-CLOSE-004-C3 as the next task with the system-profile fixture as prerequisite is UNCONFIRMED. The fixture (profile 4593bdf3-a960-4551-806b-915122205f07) is the recorded blocker of JF-CLOSE-012-SYSTEM-DEFINITION-RUNTIME; the next step is an owner decision on fixture ownership (see the bridge). CHECKLIST.json next_checkpoint still carries the earlier wording until a ledger-editing step is authorized.

---

# HANDOFF — SRC-01 R3 scoped owner acceptance RECORDED; integration boundary PREPARED (2026-09-30, RECORD_ONLY, no Git write, no source/runtime change)

Plan `JOINFOLK_V3_MASTER_CLOSURE_DISCOVERY_01` (version unchanged 0.4.0). Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-r3-owner-acceptance-20260930/` (OWNER_ACCEPTANCE.md, INTEGRATION_BOUNDARY.json, SRC-01-tracked-vs-HEAD.diff, before/ + before-hashes.txt, after-ledger-hashes.txt). Earlier entries below are preserved. Pre-edit copies of CHECKLIST/EVIDENCE_INDEX/HANDOFF/DECISIONS are in `before/`.

- **Owner acceptance (limited, recorded):** based on the R3 source, recorded Android evidence and the independent (subagent) review — NOT a statement that the owner ran the device tests. Reviewed ZIP `SRC01_ANDROID_R3_OVERLAY_RUNNER_REVIEW-20260930T195435.zip` sha256 `9046b2917427072b681b033acbbd6e749d7c047a21a66cacf28e1b0b512fa0fa` and Watchdog `e6592ab517e81b959ff0d36eaf4fa864a97f72b210056178dad9b2ad61ac3425` were re-hashed read-only: both match; source had not advanced (Mobile HEAD `d0d6e8c`, all four reviewed app/test hashes identical to `final-hashes.r3.txt`; runner files identical to `runner-hashes.r3.txt`).
- **Closed (exact scope only):** new subgates `JF-CLOSE-007-SRC01-ANDROID-R3-OVERLAY` (stable navigator/task preservation + recovery-overlay subtree exclusion, touch and Back, Android accessibility-tree level) and `JF-CLOSE-004-RUN02-RUNNER-CLASSIFICATION` (tested IPv4 probe and Metro-stop paths), both VERIFIED with owner_acceptance + acceptance_limit + open_limits. `JF-CLOSE-007-SRC01-LOCAL` STAYS VERIFY_PENDING; no required check, task status, count or readiness value changed (counts identical; `evaluate-gates.mjs` valid, 59 gates). DECISIONS.md got a dated Turkish acceptance section; CHECKLIST/EVIDENCE_INDEX got checkpoint, history, revision and two evidence records.
- **NOT accepted / still open (owners):** TalkBack speech/focus + iOS/VoiceOver unverified (007-SRC01-LOCAL; 027/029); native Modal/formSheet and later Back-listener interactions untested (007-SRC01-LOCAL; F-005 -> 027); isolated REPLACE warning, no root cause (007-SRC01-LOCAL); served-bundle hash d88d53d9… is not device-loaded proof; runner isolation IPv4-specific and unknown Metro creation time must never cause a blind kill (004 run02 tooling); unrun auth/app-link cases stay unrun (006-C1/C2, 007-UIUX-SRC01, NATIVE_RESULTS NOT_RUN x2); Retry alone not proven as the recovery cause. Parent tasks 004/006/007 (incl. 004-C3 VERIFY_PENDING, 006-C1..C3 NOT_RUN, 007-C2 VERIFY_PENDING, 007-UIUX-SRC01/ACCOUNT-ERROR NOT_RUN), integration, merge, Build 32, public launch, TECHNICAL_READINESS NOT_READY: all unchanged.
- **Uncommitted integration boundary (Mobile `C:/dev/joinfolk-worktrees/final-integrated-mobile-v1`, branch `final-integrated-mobile-v1`, HEAD `d0d6e8c16c2cc443bed70e711f8c53d5534f409c` = reported Build 32 source; no upstream configured; local `origin/main` cache == HEAD, NOT a fresh remote check; no stash; Web worktree clean @ 301d458).** 13 canonical files, exact sha256 in INTEGRATION_BOUNDARY.json: modified `app/(auth)/sign-in.tsx`, `app/(tabs)/events.tsx`, `lib/BootstrapWatchdog.tsx`, `locales/{de,en,es,tr}/events.json`, `screens/control/ControlScreen.tsx`; untracked `lib/bootstrap-watchdog-overlay.test.cjs`, `lib/events.personal-entry.test.cjs`, `lib/personal-event-auth-intent.ts`, `lib/personal-event-auth-return.test.cjs`, `lib/startup-recovery-context.test.cjs`. Tracked diff: 8 files +255/-419 (untracked files are not in it). Private run02 tooling is NOT part of the product change and lives outside every worktree: `run02-guards(.test).mjs`, `jf004-run02(-fixtures).mjs`, `run02-metro.mjs`, `adbui.mjs`, `rk.mjs`, `dbsnap.mjs`, `compare-tree.mjs`, `kong.yml` under the JF-CLOSE-004 `local-restore-20260930-run02` evidence root, plus the build copy `C:/dev/joinfolk-build-copies/src01-run02-20260930`, synthetic secrets, run02 containers/volumes. Integration destination of record: `SOURCE_AND_CLEANUP_MAP.json#integrated_release_binding`. **Authorization for stage/commit/branch/fetch/merge/push/deploy: NONE** (EXECUTION_CHARTER: separate commit/release checkpoint). Pre-commit cautions: git prints LF->CRLF warnings (autocrlf=true; index and worktree are LF); re-run the offline suite before any commit (59/59 + 16/16 are evidence, not a substitute); Build 32 does not contain these bytes.
- **One next concrete task:** `JF-CLOSE-004` / `JF-CLOSE-004-C3` (the only dependency-ready gate that blocks 006; deps 001/003 VERIFIED). Actual prerequisite: owner authorization to start the STOPPED run02 backend and to provide the synthetic canonical system-profile fixture (recorded blocker: the canonical profile identity is absent, no fake identity was created); ACL/replay fidelity stays JF-CLOSE-030 and owner acceptance of C3 stays pending. Do not restart any passed Android scenario without a relevant change or contradictory evidence. A Git commit of SRC-01 is a separate owner checkpoint, not a plan task.
- **Process state at save:** nothing started by this step. Emulator `JoinFolk_UAT_12G` (emulator-5554; emulator pid 34588 / qemu 30556) and adb server intentionally retained. No Metro (18082 not listening; recorded pid 29312 gone), `adb reverse` empty, run02 containers exited (ingress/storage/auth/db exit 0; rest exit 255, observed only, not restarted), TalkBack setting restored earlier. Unrelated and untouched: Expo dev server on 8082, Vite 5174/5175, the other Docker containers (reconciliation, phase3-device, venue-layout), node/node_repl processes.
- **Session rules (kept):** Turkish source reports preserved; handoffs in English; owner summaries in Turkish. `/clear` may be suggested after this save; it is not a commit, backup or acceptance.

---

# HANDOFF — SRC-01 R3 overlay + runner finish (2026-09-30, LOCAL_UNCOMMITTED, Android only)

Record: `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/local-restore-20260930-run02/r3-overlay-runner-20260930/R3_CLOSURE_RESULTS.md` (pre-change copies in `pre-change/`, diffs, logs, hashes there; screenshots in `../native/r3-*`).

- **Overlay:** `lib/BootstrapWatchdog.tsx` single stable tree (children wrapper always at index 0), underlying subtree hidden from Android/iOS accessibility + touches while recovery shows, Back consumed only during recovery, roles on heading/actions. New test `lib/bootstrap-watchdog-overlay.test.cjs` (5 tests, all fail on the R2 watchdog); startup test re-pinned. Offline 59/59, tsc 0. Native (accessibility tree via compressed uiautomator dump, touch, Back, restore, Auto/Retry/Leave, guest->sign-in, saved Host) PASS at the recorded level. **TalkBack speech NOT obtained; no TalkBack pass claimed; iOS not run.**
- **Runner:** new `run02-guards.mjs` (pure) wired into jf004-run02.mjs / jf004-run02-fixtures.mjs / run02-metro.mjs: unknown/failed probe or process query, failed taskkill can no longer become UNREACHABLE / NOT_RUNNING / stopped; 16 offline tests (run02-guards.test.mjs) incl. real scripts vs tampered binding.
- **Corrections:** R2 overlay did not hide the underlying subtree from Android accessibility; R2 runner fail paths were partial. Retry evidence still does not prove Retry alone caused recovery. One unreproduced dev-only unhandled-REPLACE warning.
- **Review:** Read-only review by a separate subagent (not human/owner): no blocking defects; open limits in INDEPENDENT_REVIEW.md.
- **Package:** `SRC01_ANDROID_R3_OVERLAY_RUNNER_REVIEW-20260930T195435.zip` (98 files, 3510277 bytes, sha256 9046b2917427072b681b033acbbd6e749d7c047a21a66cacf28e1b0b512fa0fa); copy in `C:/Users/yigen/Desktop/JoinFolk_ChatGPT_Paylasim/`, original under `.../JF-CLOSE-004/review-staging/`.
- **Process state:** Metro stopped (guarded stop confirmed), adb reverse empty, airplane/wifi/data restored, TalkBack setting restored, run02 containers stopped with data preserved; emulator left running (owner device). Nothing committed; owner acceptance, iOS, app links, integration, Build 32, public launch unchanged.

---

# HANDOFF NOTE — SRC-01 Android R2 review package (2026-09-30, LOCAL_UNCOMMITTED)

Package reference only: `SRC01_ANDROID_R2_FINAL_REVIEW-20260930T184534.zip` (157 files, 4593733 bytes, sha256 d3e04c2eb6cde0e0d76e3449f91677ff6eaddfe5826ab3c4f34e09831a61fb3e), copy in `C:/Users/yigen/Desktop/JoinFolk_ChatGPT_Paylasim/`, original in `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/review-staging/`. Contents: R2_CLOSURE_RESULTS.md, current/pre-R2 watchdog and Control source with exact diffs, evidence, runner diffs; limitations are in its README_REVIEW_PACKAGE.md. The BootstrapWatchdog R2 change is not independently reviewed. Product changes remain uncommitted; owner acceptance, iOS, app links and integration are unchanged by this note.

---

# HANDOFF NOTE — run02 credentials preserved (2026-09-30)

The synthetic run02 credential bundle (verified to belong only to jf-close-004-run02) is now also stored as a Windows DPAPI CurrentUser-encrypted file at `%LOCALAPPDATA%/JoinFolkPrivate/jf-close-004-run02/run02-secrets.dpapi` (directory restricted to the current user; helper `restore-run02-secrets.ps1` there). The original `%TEMP%/jf-close-004-run02-secrets.json` was preserved, not deleted. No secret values are recorded anywhere. Backend remains STOPPED; no source, account, password, schema, container or emulator change was made. See run02 RUNBOOK.md and ENV_BINDING.json (`credentials`).

---

# HANDOFF — SRC-01 Android scoped acceptance done; disposable env jf-close-004-run02 recreated and STOPPED (2026-09-30, LOCAL_UNCOMMITTED)

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/local-restore-20260930-run02` (RUNBOOK.md, NATIVE_RESULTS.json, RESOURCE_WRITE_MANIFEST(.amendment-01).json, ENV_BINDING.json, schema-replay/, FIXTURE_RESULT.json, BUILD_COPY_MANIFEST.*.json, native/, SRC-01-worktree-vs-HEAD-run02.diff, after-hashes-run02.txt, run-final-tests.txt). Earlier entries below are preserved.

- **Action:** recreated (not restored) an isolated environment: historic run01 containers were gone; its old-chain volume/network still exist untouched. New `jf-close-004-run02`: internal Docker network, Kong ingress on 127.0.0.1:65450, baseline V3 + 44 forward files (+4 documented TEST_ONLY successors), real Auth Admin API fixtures (Personal-only user; multi-Host owner with Pro A, SemiPro A, Pro B-manager; Personal and Host drafts). Start/stop/restart and idempotent fixture rerun were tested. **Backend is STOPPED, data preserved.**
- **Native target:** existing AVD JoinFolk_UAT_12G (emulator-5554; it was not running and was started by this task, left running). Installed com.joinfolk.app is EAS-signed/non-debuggable, so a local debug dev client was built in a manifest-bound copy (C:/dev/joinfolk-build-copies/src01-run02-20260930) and installed side-by-side as com.joinfolk.app.run02dev (sha256 77DEC56F...). Metro served the copy (bundle D2F68F8D... for cases 03+). Emulator was offline (airplane) during the run and restored afterwards; adb reverse mappings removed.
- **Results:** 25 records: 19 PASS, 1 PASS_AFTER_FIX, 1 PASS_WITH_LIMITS, 2 NOT_EXERCISABLE (Leave under delayed startup is preempted by BootstrapWatchdog; switch failure cannot occur with the real provider), 2 NOT_RUN. One native defect found and fixed: guest Sign in action rendered as an empty pill (ControlScreen style override + test assertion). Open observation: after watchdog recovery the deep-link target is not resumed (lands Home).
- **Source state:** hashes in after-hashes-run02.txt (ControlScreen fc6cabd5..., test 6932a066...). Tests 46/46 exit 0, tsc exit 0. The independent subagent review predates the small ControlScreen style change. Nothing committed.
- **Not claimed:** iOS, store, public launch, integration, universal links, registration/reset/MFA behavior, closure of any JF-CLOSE-004 check.
- **Process/runtime state at checkpoint:** no Metro, logcat, gradle or runner process left; run02 containers exited; adb reverse empty; emulator left running (owner device, launched by this task, pid 34588 / qemu 30556). Unrelated resources (17 Docker containers, port 8082 Expo, Vite 5174/5175, historic run01 net/volume) were not touched.

---

# HANDOFF — JF-CLOSE-007-SRC01-LOCAL guest sign-in return implemented; Android runtime BLOCKED (2026-09-30, LOCAL_UNCOMMITTED)

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-auth-return-20260930` (WRITE_MANIFEST.json, after-hashes.txt, SRC-01-combined-vs-d0d6e8c-with-auth-return.diff, auth-return-incremental.diff, locale.diff, current/, run-current.txt, run-baseline-signin.txt, run-mutation-nogate.txt, RUNTIME_PREFLIGHT.md, REVIEW_NOTE.md, SRC01_AUTH_RUNTIME_REVIEW.zip). Earlier entries below are preserved. Mobile root `C:devjoinfolk-worktreesinal-integrated-mobile-v1`, baseline HEAD d0d6e8c, all changes uncommitted.

- **Journey:** `/events` -> Personal Control (guest shows a Control guest card with one explicit Sign in action) -> `/(auth)/sign-in?intent=personal_events` -> after a settled session + persona/Host snapshot, `router.replace("/(tabs)/events")` (the existing Personal entry with its readiness/focus/recovery guards) -> Personal Control. Normal sign-in (no/invalid intent) still replaces to `/(tabs)` immediately.
- **Changed:** new `lib/personal-event-auth-intent.ts` (exact-match validator, hard-coded hrefs, pure settle reducer), `app/(auth)/sign-in.tsx`, `screens/control/ControlScreen.tsx` (guest branch only, `appDataReady && !userId`), `lib/personal-event-auth-return.test.cjs` (new), `lib/events.personal-entry.test.cjs` (locale-key assertion relaxed to first 3 keys), 4 `locales/*/events.json` (+4 keys in `personal_entry`). `events.tsx` unchanged (a97f45d0). No provider/layout/guard change: auth layouts were checked and do not override a successful return.
- **Why a settle gate:** after sign-in the providers briefly still hold the guest snapshot (persona ready/personal, Host ready) in the first commit; Persona/HostAccess reset on later commits. Sign-in only navigates after the snapshot has been seen resetting for the new identity and is ready again (no timeouts, no forced flags). Cancel (Back, else Home) is always visible with the intent.
- **Tests:** 46/46 exit 0 (19 new + 21 events + 6 persona), tsc exit 0. Baseline sign-in fixture fails 7/19; removing the gate fails 1. Classes: PURE_HELPER / OFFLINE_HARNESS (custom hooks, mocked router/providers) / SOURCE_CONTRACT_ONLY. Real Expo Router/PersonaProvider not run.
- **Review:** independent read-only subagent: no blocking findings (did not run tests). Not an owner acceptance.
- **Not covered:** sign-up / forgot-password / MFA / external auth paths drop the intent (land on existing destinations); tabs-layout SIGNED_OUT/sessionExpired ejects open a plain sign-in.
- **Android runtime: BLOCKED.** JF004 disposable stack (containers jf-close-004-*-run01, ingress jf-close-007-owner-ingress-c3, volume, fixture binding json) does not exist; isolation unprovable; nothing launched. Exact prerequisite: owner restores/names an existing disposable synthetic stack + fixture binding (see RUNTIME_PREFLIGHT.md). All native cases NOT_RUN; iOS/support matrix open; subgate stays VERIFY_PENDING.
- **Task-owned runtime state:** none started (no processes, no adb mappings, no containers).
- **Process reconciliation (2026-09-30, after checkpoint):** two stale read-only shells from the earlier recovery turn were still running under the Claude harness (task bdamtxmno: ind / -name CLAUDE_SRC01_RECOVERY* whole-drive scan; task bmynxf87k: hung python3 - <<EOF locale/Button inspection). They were identified by full command line and parent (claude.exe) and stopped by PID tree only; bdamtxmno ended as failed/exit 1 (cancelled, NOT a success), bmynxf87k reported exit 1 with no matches (inspection was hung; its output is not evidence). Neither modified files. NOT touched (not owned by this task): emulator-5554, Docker (17 containers), the Expo dev server on port 8082 and Vite servers 5174/5175 started 2026-09-23, jest workers. No task-created adb mappings or services exist.

---

# HANDOFF — JF-CLOSE-007-SRC01-LOCAL failure recovery checkpoint 2026-09-30 (LOCAL_UNCOMMITTED_PATCH; native + guest return OPEN)

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-recovery-20260930` (results.json, GUEST_AUTH_TRACE.md, NATIVE_ACCEPTANCE_HANDOFF.md, WRITE_MANIFEST.json, SRC-01-combined-vs-d0d6e8c.diff, recovery-incremental.diff, current/ copies, before/after hashes, fixtures). Earlier SRC-01 entry below is preserved.

- **Changed (Mobile, HEAD d0d6e8c, uncommitted):** `app/(tabs)/events.tsx`, `lib/events.personal-entry.test.cjs`, and additive `personal_entry` block in `locales/{en,tr,de,es}/events.json` (reuses `common:btn.retry`). Full hashes: `after-hashes.txt`.
- **Recovery:** `switchPersona` is sync/void (no rejection); a failed switch is observed as unchanged persona state on the next commit. Entry now: one automatic attempt per focused entry → on observed failure a visible error, user Retry (duplicate-guarded) and Leave (`router.replace("/(tabs)")`, no Back assumption). Redirect only when focused && personaReady && isPersonalMode. Focus loss resets attempt state (later deliberate visits work); stale handlers read `focusedRef`. Indefinitely pending readiness = spinner + Leave (no timeout; Leave does not cancel the provider).
- **Tests:** new test + persona-authority: exit 0, 27/27; prior spinner route fails 9/21 recovery cases; focus mutations fail; tsc exit 0. Class OFFLINE_HARNESS/SOURCE_CONTRACT_ONLY only; no real Expo Router/PersonaProvider run.
- **Guest/auth (OPEN GAP):** sign-in success → `router.replace("/(tabs)")` (sign-in.tsx:78) and Control's guest branch has no sign-in action, so the Personal task is not resumed. Needs a separate authorization for sign-in.tsx (validated `next`) and a guest entry/action; see GUEST_AUTH_TRACE.md. Not fixed here.
- **Native:** prepared only (Android emulator JoinFolk_UAT_12G + dev client/`emulatorUat` profile + disposable JF004 stack; no iOS simulator on Windows; no APK found in evidence). Nothing started.
- **Status:** SRC01-LOCAL = VERIFY_PENDING; JF-CLOSE-007 IN_PROGRESS; no VERIFIED/READY claim.
- **Next single step:** owner decision bundling (a) authorization for sign-in.tsx auth-return edit + guest action and (b) the isolated emulator runtime/build request in NATIVE_ACCEPTANCE_HANDOFF.md.

---

# HANDOFF — JF-CLOSE-007-SRC01-LOCAL implementation checkpoint 2026-09-30 (LOCAL_UNCOMMITTED_PATCH, OFFLINE_VERIFIED, RUNTIME_PENDING)

Authorization (task-scoped, charter untouched): `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-local-20260930/AUTHORIZATION.md`. Evidence root: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/src01-local-20260930` (`results.json`, `SRC-01-actual.diff`, before/after hashes, run logs, baseline and mutation fixtures).

- **Changed (Mobile `final-integrated-mobile-v1`, HEAD `d0d6e8c`, uncommitted):** `app/(tabs)/events.tsx` (sha256 `fdfec399…b38f7d` → `c912e992…f35f69`) and new `lib/events.personal-entry.test.cjs` (`cfb7e8d9…eaac`). Nothing else touched; no git write action.
- **Adjustment to proposal:** added a `useIsFocused` gate (tab screens stay mounted; otherwise a later deliberate Host switch would be reverted). Original proposal preserved in `unified-v1-20260930/`.
- **Behavior:** waits for `personaReady`; if Host presentation is saved, calls existing `switchPersona("personal")` once (presentation only; `persona.ts` switch does not touch membership/Host/drafts); then `<Redirect href="/(tabs)/control">` (replace, not in Back stack). Legacy list, direct `events` query and hash-derived participant count are removed; no replacement number.
- **Offline results:** `node --test` new test + `lib/persona-authority.test.mjs`: exit 0, 18/18 (8 OFFLINE_HARNESS + 4 SOURCE_CONTRACT_ONLY new; 6 existing). Baseline fixture: 10/12 fail. No-focus mutation: 1 fails. `tsc --noEmit` exit 0.
- **Not exercised (still pending):** real Expo Router/native Back; guest deep link → sign-in → return (app has no generic returnTo; guest sees Control's own guest state); cold/warm authenticated deep link; real PersonaProvider timing; Control Personal rendering. Switch failure is bounded (one attempt) but leaves a spinner. Build 32 does not contain these bytes.
- **Status:** SRC01-LOCAL = VERIFY_PENDING. JF-CLOSE-007 stays IN_PROGRESS; nothing marked VERIFIED/READY; not merged, deployed or in a build.
- **Next single step:** with authorization for a supported runtime (e.g. new iOS dev build/simulator on isolated backend) run cold/warm deep-link, guest and Back cases against these exact bytes; commit only after separate authorization.

---

# HANDOFF — UNIFIED-V1-01 / continuation checkpoint 2026-09-30 (SAFE_CHECKPOINT_WITH_OPEN_ITEMS)

Bu bölüm v0.4.0 sürümünü değiştirmez; aşağıdaki v0.4.0 metni korunmuştur. Kanıt: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/unified-v1-continuation-20260930/reconciliation.json` (öncesi yedekler `before/`).

**Düzeltilen tarihsel ifade:** aşağıdaki "120027 prepared verifier≠executed result" ifadesi eskidir. Verifier çalıştırılmıştır: `C:/dev/joinfolk-evidence/production-logical-backups/host-transfer-status-120027-independent-verify-v1-20260930T075319Z.VERIFY_RESULT.json` (sha256 `6B13A4770F902EFA9A1F5EBF796E0A8023D0A52B9DB471774EECD22CB0D43221`) → `PASS: HOST_TRANSFER_STATUS_120027_VERIFIED`, head `20260917120027`. Bu katalog/yapı kanıtıdır; kullanıcı-davranışı runtime değildir. Owner apply/ledger eylemi ayrı yerel dosya olarak bulunamadı: REPORTED_IN_HANDOFF.

**REPORTED_IN_HANDOFF (yerelde incelenmedi):** `JF-FREEZE-20260930-W301d458-M3`; iOS Build 32 (Mobile `d0d6e8c16c2cc443bed70e711f8c53d5534f409c`); TestFlight submission `2c0f9525-0249-461d-b34b-9fd6222b9d24` (public review/release tetiklenmedi); dar gerçek-cihaz relic smoke; Web `301d458` bundle/content/smoke; Cloudflare control-plane commit metadata doğrulanmadı. TestFlight `1.0.0(26)` başka/eski artifact'tır (çelişki değil, güncel HEAD kabulü de değil). Freeze teknik/UIUX-giriş kapanışıdır; sonraki UI/UX bulguları veya public launch kabulü değildir.

**Kaynak kimliği:** Platform `334858cc6e6d617162654896567fe1e1b7b5dbca`, Web `301d458dc4a910ae9537cbb79934eda4b3d9682e`, Mobile `d0d6e8c16c2cc443bed70e711f8c53d5534f409c` = raporlanan freeze SHA'ları; üçü temiz (Platform'da `.mcp.json`, `supabase/.temp/` untracked, korundu). origin/main yerel cache'tir; taze remote doğrulaması değil.

**SRC-01 / JF-CLOSE-007-SRC01-LOCAL:** patch yeniden kontrol edildi (`app/(tabs)/events.tsx` pre-hash eşleşti, `git apply --check` temiz, patch yalnız bu dosyayı değiştirir); UYGULANMADI, test/runtime YOK. `EXECUTION_CHARTER` `final-integrated-mobile-v1` için yazma yetkisi içermiyor; onay BEKLİYOR. Açık inceleme noktaları: guest→sign-in→dönüş, geri, `switchPersona("personal")`'ın kayıtlı Host bağlamına etkisi, izole runtime.

**Sıradaki tek iş:** owner dar yazma onayı verirse `app/(tabs)/events.tsx` patch + yeni `app/(tabs)/events.personal-entry.test.cjs` + mevcut `lib/persona-authority.test.mjs` offline; aksi halde uygulanmaz.

**Oturum/dil kuralları (kalıcı):** talimatlar/resume promptları İngilizce, owner özeti Türkçe; Türkçe raporlar kaynak olarak korunur, toplu çeviri yok; ID/enum/RPC/route/hash çevrilmez; özet onaylı sözleşmeyi değiştiremez. Reset yalnız tutarlı konu sonunda ve bu handoff kaydedildikten sonra önerilir (`/clear`); reset commit/yedek/kabul değildir; TASK_COMPLETE ≠ SAFE_CHECKPOINT_WITH_OPEN_ITEMS.

---

# HANDOFF — UNIFIED-V1-01

**Canlı plan:** `JOINFOLK_V3_MASTER_CLOSURE_DISCOVERY_01` · **sürüm:** `0.4.0` · **tarih:** 30 Eylül 2026.

## Bugünkü checkpoint

Tek hedef [MASTER_PLAN.md](MASTER_PLAN.md), tek durum defteri [CHECKLIST.json](CHECKLIST.json), sürüm0.4.0 / UNIFIED-V1-01. Yeni master/audit yok. Eski görev ve kontrol durumları, owner kararları ve byte yedekleri korunmuştur. Stale header sayaçları gerçek41 görevden yeniden hesaplandı; task tamamlanması yaratılmadı.

**Gerçek yapılan:** canlı plan/charter/decision/ledger okuması; v0.2 kayıtlarının tam sahip eşlemesi; üç Git kimliği/build giriş/hash kontrolü; SRC-01 güncel kaynağının hedefli doğrulaması; kesin patch ve network-free test taslağı hazırlığı. Güncel uygulama kodu, runtime, DB, deploy, provider auth veya gerçek kullanıcı verisi bu checkpoint’te değiştirilmedi/kullanılmadı. Plan validator ve referans kontrollerinin sonucu `C:\dev\joinfolk-evidence\joinfolk-v3-closure\JF-CLOSE-007\unified-v1-20260930/validation.json` içindedir. Bağımsız inceleme yapılmadı: REVIEW_PENDING.

## Yeni bulgu bağları

| Kayıt | Mevcut sahibi / açık iş |
|---|---|
| SRC-01 | 007: Web `/events`→Mobile legacy blocked card + fake count; güncelM1/W4 üzerinde sürüyor |
| SRC-02 | 010 +006: transfer login route/safe return; v0.2 kod kanıtı, bu tur runtime yok |
| SRC-03 | 006 +005/025: status-aware başvuru korunur; error≠empty |
| SRC-04 / F-006/007 | 011 +017: Scanner transport/error/denied ayrımı; Staff görev kapsamı korunur |
| SRC-05 / F-008/009 | 007 contact/address,021 like reconcile |
| F-005 | 027 ortak Dialog accessibility |
| SRC-06 | 013/009/010: yeni Sessions/capability/transfer source değişimleri korunur, eski bug otomatik yeniden açılmaz |
| SRC-07 | 020/011/014 mevcut proof/deep-link; WP-01 002/007 yeni Web kapsamı ayrı |
| SRC-08 | 008/027/035 yetkili legal içerik ve doğru dil |
| UXR, F diğerleri | CHECKLIST içinde32/32finding,223/223surface,23/23variant,29/29capability ve21/21record bağı; haritalama uygulama PASS değildir |

**Önemli düzeltme:** v0.2 Staff anlatımı D02/D03’ün queue/arrival/assigned exact-Event işlerini düşüremez. Eski148 journey içindeV3-JNY-007/008 zaten var; yeni özellik sayılmadı. Public Venue W-008 ziyaretçidir; spatial değil. `/p` eski route otoritesi ve güncel deploy consumer’ı hâlâ doğrulanmalı.

## Kaynak ve gerçek yayın ayrımı

- Web `301d458dc4a910ae9537cbb79934eda4b3d9682e`; Mobile `d0d6e8c16c2cc443bed70e711f8c53d5534f409c`; Platform `334858cc6e6d617162654896567fe1e1b7b5dbca`. Üçü `C:/dev/joinfolk-worktrees/final-integrated-*-v1` altında ve ayrı Git store’larına bağlı. Root/remote/branch/dirty/hash manifestte.
- TestFlight1.0.0(26) source `29504ee8e53b9ac68412841600dc31dd7d7e8148`, EAS build `b925784f-ac23-436f-beae-f99a321ae253`; sonraki23Eylül installed owner functional PASS kaydı var. Bu, bugünküMobileHEAD kabulü değil.
- Dashboard eski immutable deploy kaydı mevcut; W4’e bağlanmadı. Public/marketing artifact/domain ve güncel Edge deployment bağı UNKNOWN. Son kullanıcı bildirimi production120026/120025+26PASS; korunur, tekrar migration yok.120027 prepared verifier≠executed result.

## Sıradaki tek somut uygulama işi

007/SRC-01 için `C:\dev\joinfolk-evidence\joinfolk-v3-closure\JF-CLOSE-007\unified-v1-20260930/SRC-01-proposed.patch` hazır. `app/(tabs)/events.tsx` engelli eski liste yerine personaReady bekleyen, gerekirse mevcut switchPersona API’siyle Personal’a geçip `/(tabs)/control` açan alias olur; `/events`URL ve Web handoff manifesti korunur. Yeni `app/(tabs)/events.personal-entry.test.cjs` dört offline senaryoyu kapsar. Mevcut persona authority regression da çalıştırılır; tümü gerçek ağ/DB çağrısız. Önce/sonrahash ve yalnız bu iki dosyaya geri dönüş yazılmıştır.

**Yetki engeli dar:** EXECUTION_CHARTER §2 eskiMobileexactroot’u yetkilendiriyor. Kullanıcının canonicalsource düzeltmesi currentworktree kimliğini çözüyor ama koşullu bu görev geniş yazma yetkisi sayılmadı. Hazır patch için dar onay soruldu; yanıt gelmeden uygulanmaz. Eski worktree’ye düzeltme yapıp entegrasyon tamamlandı denmez. Plan güncellemesi bu bekleyişten bağımsızdır.

Kaynakta mevcut güvenli başlangıç ipuçları: Mobile `package.json` scripts `expo start`, `expo run:android/ios`; `eas.json` emulatorUat loopback65433; eski charter native helper `scripts/jf004-native-runtime.mjs` eski root’ta. Web `dashboard/package.json` vite dev5174 ve productionbuild verifier. Bunlar bugünkü runtime izolasyon kanıtı değildir.004 owner’ı gerçek container/endpoint/config/normal test actor bağını yeniden sabitlemeden login/veri testi başlatılmaz; sıradan `npm start` ile production’a bağlanılmaz. Runtime kabulü: Web Personal CTA→nativealias; cold/warm, guest auth-return, Personal/HostA/HostB, empty/error/populated, gerçek kart açışı ve geri. Kayıt: commit+patchhash+build+cihaz/viewport+rol/hostmask+state+tarih+güvenli screenshot/video; kullanıcı verisi yok.

## Kalan karar ve kabul

Tek kısa owner tablosu [DECISIONS.md](DECISIONS.md): darSRC-01rootizni, v0.2görseladoption, WP-01, SCOPE-02, D07, yetkilimetin/dışonay, destekmatrisi. Eksik adoption notes ayrı eksikgirdidir; gerçek onay yok sayılmaz veya uydurulmaz. Teknik source/rapor düzeltmeleri yeni scope oylaması değildir.

**TECHNICAL_READINESS: NOT_READY. PUBLIC_LAUNCH_READINESS: NOT_ACCEPTED.** Yeni genel audit istemeden aynı007altişten devam edilir. Yalnız etkilenmiş kanıt yeniden doğrulanır; bütünleşik final suite/bağımsızinceleme/gerçekyayınkapıları açık kalır.

---

## Korunan önceki kayıt — v0.3.0 ve tarihsel devam notları

Aşağıdaki içerik önceki sürümden değiştirilmeden korunmuştur. Buradaki “current/next” ve eski kaynak kökü ifadeleri kendi kayıt tarihine aittir; bugünkü durum yukarıdaki UNIFIED-V1-01 bölümü ve CHECKLIST.json alanlarıdır. Tarihsel PASS kapsamı genişletilmez.

# Current execution handoff - v0.3.0 / EXECUTION-UX-01

**MEVCUT AKTİF GÖREV:** JF-CLOSE-006, JF-CLOSE-007 (Single Origin Private Web Entry)
**MEVCUT ENGEL:** The previous real login/Host subset remains valid. The 2026-09-13 local lifecycle run passed email verification, recovery, new-password login, used/missing/corrupt-link and visible API-error checks. Required gaps remain: no Web signup surface; normal signup created no profile; a valid empty workspace could not be accepted; no authenticated password-change surface; real recovery expiry is NOT_RUN; session-revocation acceptance is NOT_PROVEN because the full JF-AUTH-LOCK-001 text was not found. JF-CLOSE-006 remains IN_PROGRESS; owner acceptance, 004/005 gates, JF-CLOSE-007 and LIVE_BINDING_UNVERIFIED are unchanged.

---

## Historical / Superseded Checkpoints (DO NOT DELETE EVIDENCE)

Checkpoint 012-D03-SAME-EVENT-THREE-SURFACE-POSTER-PASS-SEAT-BUYER-PENDING; updated 2026-09-10T12:50:04.1567219Z. Standing [EXECUTION_CHARTER](EXECUTION_CHARTER.md), [DELEGATED_CONTRACTS](DELEGATED_CONTRACTS.md) and [UX_CONTRACT](UX_CONTRACT.md) continue.

JF-CLOSE-012 and JF-CLOSE-012-D03-CANONICAL remain IN_PROGRESS. One marker-bound published Event now renders the exact same real Storage poster object on a non-debuggable release Mobile build after cold restart, the authenticated Dashboard saved preview and the anonymous public buyer page. The public RPC returned that exact Event and URL; browser assertions were 8/8, Dashboard tests 218/218 and Mobile tests 177/177 PASS. The Dashboard still reports ticket sales as requiring configuration and the buyer surface has no seat/product purchase path, so reserved-seat product binding and actual buyer order remain open together with broader gallery/video/module, physical-device, production-data and promotion acceptance.

A dependency-neutral JF-CLOSE-019 source continuation also removed mounted duplicate/empty Dashboard public Person and Host pages: `/u/:handle` and `/organizers/:id` now delegate to the canonical public-web origin, while the private workspace exposes exact public Person and selected-Host links. Canonical public Host and Venue pages now present poster-backed Events and explicit Event/app visitor handoffs. Public-web contracts 44/44, public-web TypeScript/build, Dashboard 221 Node + 55 Vitest and Dashboard TypeScript PASS. Browser visual acceptance, Host-to-Venue aggregation, location discovery, standalone reservation, checkout and seat selection remain NOT_RUN; JF-CLOSE-019 stays OPEN behind016/017/018.

A bounded authority continuation also removed the remaining Mobile presentation grant from personal account tier: Host persona, Host identity, Host tier and team controls now derive from effective first-class Host contexts. Native execution then exposed a wire-shape defect: `get_my_host_contexts_v2` returned role/tier rows without a nested `capabilities` object while Mobile dereferenced that object. Mobile now normalizes the live wire row into the canonical role/tier capability matrix and always settles Host/persona readiness. A newly built non-debuggable release passed Owner bootstrap, Manager `Personal + Organizer` availability and Staff Personal-only denial on the Android emulator; the Owner fixture was restored afterward. A separate Event-video defect was reproduced in source and repaired locally so managed video uses `owning_host_id`, Pro Host tier and active Owner/Manager authority rather than legacy `host_id` plus `user_profiles.tier`. None of these changes has production or persistent-UAT acceptance.

### Historical Implemented behavior

- Additive migration 20260909130000_event_checklist_canonical_v3.sql introduces one V3 state read, one atomic header/items save, and atomic claim/unclaim. Frozen migrations remain byte-identical.
- Saves serialize on the Event row, preserve supplied item IDs and assignments during edit/reorder, mint IDs only for new items, and roll back the entire header/items mutation on invalid, stale, foreign or duplicate input.
- Current selected-Host Owner/Manager and exact-Event Manager authority is used. Ungranted Staff, sibling Event, outsider and anonymous access is denied in the tested matrix.
- Ordinary direct table INSERT/UPDATE/DELETE/TRUNCATE was revoked so it cannot bypass V3 validation or claim rules; authenticated SELECT remains RLS-bound and service maintenance remains available.
- Mounted Dashboard now reads/saves header and items through V3, preserves IDs and no longer maps V2 IDs to legacy moderation.
- Mobile editor now preserves IDs and saves header/items in one V3 call. The buyer-facing checklist module uses V3 read/claim/unclaim and exposes a retryable load error rather than treating failure as empty.
- The separate platform Dashboard now reads the canonical V3 state, validates the response, distinguishes failure from empty, and presents assignment without inventing approval or completion.
- Approval and completion are absent from V3. Staff completion authority remains exclusively under JF-CLOSE-017.
- Mobile persona availability waits for canonical Host access. Personal remains universally available; Owner/Manager requires `mobile_host_controls`; Staff cannot acquire Host persona; a stored persona remains presentation preference only.
- Mobile drawer and Control Host chrome now derive selected Host display identity, Host tier and `team_manage` capability from `HostContextV3`, not personal profile tier.
- Mobile Host access now treats the RPC response as an external wire contract: active rows are validated and normalized, capabilities are derived from the existing Host tier/role authority, malformed rows fail closed, and refresh/storage failures cannot leave readiness permanently false.
- Managed Event video Edge authority now resolves the Event's first-class `owning_host_id`, requires Pro Host tier, and accepts the Host Owner or an active unexpired Manager. Staff, outsiders, Semi-Pro Host video and Personal Events fail closed; `event_video_assets_v1.owner_id` retains the authenticated uploader actor.

### Historical Verification

- Exact migration SHA256: 1CEAF9571105FA20C575998A4F29590C09C336C7845EB7B87230CBBE6FF72D99.
- Migration apply on exact disposable target: PASS.
- Ordinary-user/API V3 runtime: 27/27 PASS; cleanup PASS. It covers RPC/table ACLs, real REST DML denial, atomic create/edit/reorder/readback, stable IDs, assignment retention, invalid/foreign/duplicate rollback, Owner/Host Manager/exact-Event Manager/Ungranted Staff/anonymous boundaries, a single-winner claim race, idempotent retry and unclaim without completion.
- Dashboard focused source contracts: 4/4 PASS; TypeScript PASS.
- Mobile focused source contracts: 3/3 PASS; TypeScript PASS.
- Independent read-only review: APPROVE_DISPOSABLE_RUNTIME_PACKET_KEEP_GATE_IN_PROGRESS.
- Local mounted-Dashboard browser behavior: 9/9 PASS; marker-bound fixture cleanup PASS. Ordinary Owner saved/edited, an ordinary Manager bearer reopened/edited the same stable item identity, and ungranted Staff did not receive checklist content.
- Three browser screenshots were captured at 1440px and 390px. Image inspection was blocked by the Windows sandbox helper (error 1340), so visual QA remains NOT_RUN; the 390px run is a narrow browser viewport, not native evidence.
- Final read-only browser review: BROWSER_BEHAVIOR_PASS_KEEP_D03_IN_PROGRESS.
- Event editor/productization continuation: 217/217 Node tests and 55/55 Vitest tests PASS (272/272 total); TypeScript no-emit PASS; production build and governed artifact validation PASS.
- Local in-app-browser inspection at approximately 850x850: draft private preview PASS with no live link; published private preview PASS with canonical live link; live link rendered the real `/e/:eventId` buyer surface; the observed buyer/workspace state copy and date formatting rendered in Turkish after repair. This is local browser visual evidence only, not 390px, physical native or production evidence.
- The continuation used two marker-bound disposable Events and removed both; cleanup/readback PASS. Production was not contacted and persistent UAT was not mutated.
- Build performance is not closed: the main bundle remains 978.91 kB minified (287.37 kB gzip), and the existing venue validation engine static/dynamic import warning remains.
- Separate-platform caller regression: 3/3 focused contracts PASS; targeted strict TypeScript PASS using an exact-version local dependency mirror. Next/webpack source compilation PASS, but the complete package build remains environment-blocked because this worktree has no local Dashboard dependency installation and the frozen install is blocked by pre-existing `apps/web`/lockfile version drift.
- Mobile `.test.mjs` source-contract suite after live Host-context normalization: 180/180 PASS; TypeScript no-emit PASS. A prior broad `node --test` also selected Deno `.ts` and a non-test helper and is retained as a runner-selection error, not reported as product failure or PASS.
- Mobile Android production export after persona repair: PASS (3036 bundled modules, 545 assets, 9,993,666-byte Hermes bundle). An Android 16 emulator is connected, but its installed `com.joinfolk.app` was a stale February debug build at inspection time and was not accepted.
- EAS development client build `56182ca5-ab77-47aa-870b-9be08863ac16`: COMPLETE, internal/development, expires 2026-12-08. It was installed on the dedicated emulator after the storage blocker was removed. Live source execution reached `auth/profile/persona/appData=true` and the Host Events surface, but later cold retries hit dev-only Metro/ADB bridge transport and lazy-module URL separator errors; those retries are not release acceptance.
- EAS `emulatorUat` release build `3c96a565-8deb-4cb6-be7f-9d181f45f9b9`: FINISHED, fingerprint `9be58142cb34fd26aff6423443981ed8b2752137`. Its 192,038,542-byte x86_64 APK has SHA256 `DDA9A77FDA3858FDD4005AC2E07841BB7A46F028320F0F879E5741560F69294D`, installed as non-debuggable, launched with Metro stopped, restored the authenticated Owner fixture, and remained on `Tickets & Res.` with `Create Event`/Control at 20 and 32 seconds. No bootstrap recovery surface, `mobile_host_controls` TypeError, JavaScript TypeError or app fatal exception was observed.
- The same release then authenticated `jf004-manager@test.local` and exposed `Personal + Organizer`; its process remained alive after 20 seconds with no recovery/fatal signal. `jf004-staff@test.local` survived a cold restart, opened `JF004 Staff` directly as Personal and offered no Organizer persona. The generic Personal `Create Event` entry was observed but is not treated as Host-authority or Event-matrix evidence. The emulator was returned to the verified Owner fixture.
- Event-video Edge Function Deno check: PASS. The focused Deno source contract passed; its original file reported 30 PASS and one environment-only failure because this partial worktree lacks the pre-existing `apps/mobile` fixture path, so no full-file PASS is claimed.
- Event-video migration behavior on a randomly named disposable PostgreSQL database: 11/11 PASS and disposable database cleanup PASS. Owner/Manager positive cases, Staff/outsider/Semi-Pro/Personal/revoked-Manager denials, cross-uploader management and actor provenance were exercised. The main local Supabase database was not mutated.
- Active caller inventory: no V2 checklist/header RPC call remains in platform apps/packages, mounted Dashboard source or mounted Mobile source. `lib/checklist-header.v2.ts` remains as an unmounted Mobile compatibility wrapper only.

The exact disposable target was DB 6544e5746235e98ba3f66220ec14c1348f63335feb6fa130f209c072b787488e, system 7683141153801797666, network jf_close_004_isolation_20260908_run01_net, local API http://127.0.0.1:65433. Production was not contacted and persistent UAT was not mutated.

### Historical Pending cases

- REAL_POPULATED_RECONCILIATION: INPUT_BLOCKED for promotion, not for local source work. The runtime seeded one legacy and three V3 rows and proved they remain separate; it did not read production or persistent-UAT data. An authorized read-only row inventory and explicit retain/migrate decision are required before promotion.
- LEGACY_RPC_RETIREMENT: OPEN. Old V2 SECURITY DEFINER mutation entry points were not retired in this migration to avoid an unsafe mixed-client rollout. Retire/delegate them only after client rollout evidence.
- REMAINING_PLATFORM_CALLER: SOURCE_RECONCILED. The separate platform Dashboard now consumes the canonical V3 assignment-only projection. Complete production package build evidence remains blocked by the pre-existing local dependency/lockfile state and belongs to the reproducible-build gate.
- CROSS_CLIENT_ACCEPTANCE: PARTIAL_BROWSER_ONLY. Ordinary Owner-to-Manager readback passed in the same mounted Dashboard; this is not Dashboard-to-Mobile or Mobile-to-Dashboard acceptance.
- BROWSER_NATIVE_VISUAL_PUBLIC_BUYER: SAME_EVENT_POSTER_PASS on release Android emulator, authenticated Dashboard preview and anonymous buyer. All three visibly rendered Event `87a63454-1c10-4a1a-9c28-598d251a028e` from the same `127.0.0.1:65433` Storage URL/object; browser image natural size was 1080x1727 and the object SHA256 was `5DF0B1F255F4F95B5294FCF0F741C7EF5AFAC8A4AB6EC939BC38FF7D5A6AE261`. Physical-device/final journey, gallery/video/module, seat selection and actual buyer order remain NOT_RUN.
- MOBILE_LEGACY_WRAPPER: OPEN cleanup. checklist-header.v2.ts has no mounted caller but remains for compatibility until retirement is safe.
- PERSONA_NATIVE_ACCEPTANCE: OWNER_MANAGER_STAFF_RELEASE_PASS / EVENT_MATRIX_PENDING. Owner and Manager expose `Personal + Organizer`; Staff cold-starts as Personal-only without an Organizer option on the non-debuggable Android x86_64 release. Mobile Event create/save/reopen remains required; this emulator run is not physical-device or final visual acceptance.
- EVENT_VIDEO_HOST_AUTHORITY: LOCAL_PASS / DEPLOYMENT_PENDING. Migration `20260910001000_event_video_host_authority_v2.sql` and Edge source are locally verified. The persistent local DB currently has `hosts` and video assets but lacks `events.owning_host_id` and exposes no Supabase migration history table, so the first-class Host ownership chain must be reconciled before any persistent apply. Real Cloudflare upload/playback and production deployment remain NOT_RUN.
- SURF-032: NOT_SATISFIED. D03 and parent012 remain IN_PROGRESS.

### Historical Checkpoints

Continue JF-CLOSE-012-D03-CANONICAL from the passed same-Event three-surface poster packet. Bind the existing Pro reserved-seat ticket product and saved venue layout to this Event, then execute real anonymous buyer seat/area selection and order readback without overselling; separately finish Mobile checklist write/readback and the remaining gallery/video/module cases. Reconcile the main local database's missing first-class ownership migration history before persistent Event-video/publish-authority apply. Production or persistent-UAT inventory still requires the existing preflight dependency and separate authorization. Do not start JF-CLOSE-013 while parent012 is incomplete.

Latest evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-012/shared-media-origin-20260910-run05/packet-results.json. Earlier persona, Event-video, platform caller, preview/publish and canonical runtime/browser packets remain authoritative for their stated scopes. No D03/SURF-032/whole-task completion, Mobile checklist write/readback, broader media/module/video, reserved-seat buyer order, physical-device/final-visual/production acceptance, production access or persistent-UAT mutation is claimed.

Public surface source/build continuation: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/public-surface-routing-20260910-run01/packet-results.json. It does not override the current JF-CLOSE-012 execution checkpoint or satisfy JF-CLOSE-019 runtime/owner gates.

---
## Phase A Corrections & First Web Disconnect Fix (2026-09-12)

- **Task Scope Clarification**: Reverted incorrect task assumptions. JF-CLOSE-012-D03-CANONICAL is Event checklist / assignment reconciliation. 014 is Ticket/layout; 013 is Session/capacity; 020 is buyer handoff. 006 is Auth; 007 is private Personal; 009 is Team; 018 is Public Person; 019 is Host/Venue microsite.
- **Migration Verification**: Verified that `20260908160000_first_class_event_venue_host_ownership_v1.sql` and `20260909110000_event_definition_host_authority_v1.sql` are physically present in the repository. The previous assumption of "missing owning_host_id" is retracted as these migrations handle the ownership and definition authority. No new defect is claimed.
- **Framework & Source Binding**: `apps/web` (Next.js) is the verified platform marketing consumer for this task scope. This is not a replacement of D01's forward Public Web authority at `C:/Users/yigen/joinfolk-v3-web/web`. `C:/dev/hostos/apps/web` is the preserved prior four-language marketing source; `C:/dev/joinfolk-web` is a historical/reference Web source with unique dirty Personal work and is not labelled archived or disposable by this observation. `joinfolk-v3-mobile` access remained restricted (`Permission denied`) in that checkpoint; its claims were NOT_OBSERVED there.
- **First Web Disconnect Fix**: Identified the exact broken route in the required flow (`marketing -> giriş -> private Personal -> seçili yetkili Host -> mevcut Dashboard`). The marketing `apps/web/app/personal/page.tsx` was a dead-end with no way to reach the Host Dashboard. A link to `https://app.join-folk.com/workspace` was safely injected into `personal/page.tsx`, bridging the `join-folk.com` (marketing) and `app.join-folk.com` (dashboard) boundary without violating auth separation or passing unsafe tokens in the URL.

---
## Phase A Single-Origin Entry Implementation (2026-09-12)

- **Marketing Redirection**: To preserve single-origin security without expanding cookie domains or passing tokens in URLs, the Next.js `apps/web/app/login/page.tsx` form was removed and replaced with an immediate redirect to the Dashboard origin's login (`process.env.NEXT_PUBLIC_DASHBOARD_URL + "/login?next=..."`).
- **Private Personal Transition**: `apps/web/app/personal/page.tsx` now safely redirects to the Dashboard's `/workspace` route. The tickets placeholder (`/personal/tickets`) was explicitly retained and decoupled from local Auth checks, documenting the missing ticket parity in the Dashboard (JF-CLOSE-007/014 placeholder strategy).
- **Security Check**: Signup, recovery, and verification callbacks (`/auth/forgot-password` etc.) were retained intact on the Next.js side, preventing disruption to external code verification links.
- **Execution Block (ProfilePage)**: A known syntax error in the Dashboard codebase (`C:\Users\yigen\joinfolk-v3-web\dashboard\src\pages\ProfilePage.tsx`) could not be corrected due to rigid system workspace boundaries (`Permission denied for write_file`), blocking the local Next.js-to-Vite end-to-end integration test. Test status remains BLOCKED/NOT_RUN. `CHECKLIST.json` items (006/007) are NOT marked VERIFIED.

---
## JF-CLOSE-006 Single-Origin Entry Local Verification (2026-09-13)

- **Bound source state**: Dashboard `ee494fa7090164fbb26fad7b5d2264b3a9589554` / `owner-experience-v3`; marketing platform `0bc7c1102bd0252f09e221a55902688396358c9f` / `feat/v1-public-venue-authority-v1`; both dirty. The task-scoped marketing binding above is used without changing global D01 public-web authority.
- **Preservation**: 14 existing source/dependency files and all 17 current closure files were copied byte-for-byte with matching SHA256 before project commands. Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-006/single-origin-entry-20260913T093039471Z`.
- **ProfilePage correction**: The current dirty `ProfilePage.tsx` passed `npm.cmd run typecheck`; the historical syntax blocker was not reproduced and that file was not changed.
- **Confirmed and repaired defect**: Both marketing and Dashboard return-path checks accepted backslash/encoded separator forms and Auth token-bearing `next` values. Production-used helpers now fail closed to `/workspace`; ordinary internal paths remain preserved. No cookie/Auth boundary, callback architecture, production config, DB or Mobile source changed.
- **Local verification**: pre-fix focused tests were 2/4 PASS and 2/4 FAIL on both surfaces; post-fix marketing 4/4 PASS, Dashboard return-path plus mocked AuthGuard/HostGuard 6/6 PASS, existing Host business/route regression 18/18 PASS. Final Dashboard and marketing typechecks PASS. One intermediate marketing typecheck exposed and then cleared an intervention-local stale helper call.
- **Acceptance limit**: No bounded local frontend/Auth listeners or source-bound test account/backend target were available, so real Auth/browser acceptance remains `NOT_RUN`. Mock guard results are not Auth/RLS evidence. JF-CLOSE-004/005 dependency gates and all other JF-CLOSE-006 checks remain; JF-CLOSE-006 stays `IN_PROGRESS`, and JF-CLOSE-007 is unchanged.

---
## JF-CLOSE-001 / D01 Source And Route Binding Clarification (2026-09-13)

- D01's 2026-09-08 accepted forward roots remain unchanged. A task-scoped marketing consumer, the selected Public Web, the selected Dashboard, URL ownership and live deployment are separate layers; none is inferred from the others.
- Four-language marketing continues in dirty platform `apps/web` at `0bc7c1102bd0252f09e221a55902688396358c9f`; `hostos/apps/web` remains a preserved prior source. V3 Public Web and Dashboard are separate products under dirty `joinfolk-v3-web` HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554`.
- Deleted `web/src/pages/PersonalWorkspacePage.tsx` is no longer a current 006/007 authority. Current account/workspace binding is dirty `dashboard/src/pages/ProfileWorkspacePage.tsx` SHA256 `2E2FEA640B9AD7E65CF2743AA41F8D87FEC8335FAD2CE48BE290077541A02810`. Historical dirty `C:/dev/joinfolk-web/web/src/pages/PersonalHomePage.tsx` remains the Managed Hosts / Work Access integration input; a redirect is not functional parity.
- Prior Next `apps/dashboard` is not the forward Dashboard. Its Event checklist reader is a historical/compatibility reference for 012, and its unique `/p/:proofToken` public presentation remains an integration obligation for 011/014/020, separate from operational QR/check-in authority.
- Accepted address decisions keep `app.join-folk.com` as the current-RC Dashboard surface and `join-folk.com` as canonical auth-email return host. The current publishing owner for apex/www marketing, Web Companion/public route families and well-known files was not accepted in the inspected records; all are `LIVE_BINDING_UNVERIFIED` in this local documentation pass. The detailed matrix is in D01 in `DECISIONS.md`.
- The next single application step remains JF-CLOSE-006 real local Auth/browser acceptance for the already repaired marketing-login-to-Dashboard-workspace path. It requires an explicitly source-bound loopback Auth/backend target and disposable test account; application writes are authorized only in a later scoped implementation turn if that run reproduces a defect. JF-CLOSE-007 does not start from redirects as parity evidence.

---
## JF-CLOSE-004 Environment Rebind / JF-CLOSE-006 Real Browser Subset (2026-09-13)

- **Environment reuse:** The stopped JF-CLOSE-004 DB/Auth/REST containers, exact image IDs, internal network `ddaa03ca8d7b789f2badf92ff58c5149b8f92ca289b7a5054d9e1422f1259b0b` and volume `jf_close_004_isolation_20260908_run01_db` were reused without reset, replay or fixture write. Current state before the run was 5 Auth users, 5 profiles, 5 Hosts, 9 memberships and 8 active memberships. Protected owner-UAT remained running and untouched.
- **Local binding/isolation:** Dashboard `http://127.0.0.1:41731`, marketing `http://127.0.0.1:41730` and Auth/REST gateway `http://127.0.0.1:65435` were loopback-only. The task gateway used the existing read-only allowlist proxy on the internal network; its default route was removed and an external-IP probe returned `Network unreachable`. Next/Vite inherited a local-only Node egress guard; Chrome used a clean incognito profile, host-resolution restrictions and a loopback deny proxy. No production/remote endpoint was contacted by the test harness.
- **Real browser result:** `node harness/real-auth-browser.mjs` exited 0 with 14 assertions. The 6-case marketing return-path matrix, anonymous workspace guard, wrong-password denial, real owner password session, real profile/Host RPC data, reload persistence, Pro and Semi-Pro Host dashboards, ownerless `scanner` direct-Host denial plus RLS zero-row read, logout guard, cookie boundary, browser egress denial and no unexpected Auth/REST error all passed. Only the intentionally wrong password produced HTTP 400. This is real local Auth/API/browser evidence, not a mock, production or owner-UAT result.
- **Separate Manager limitation:** Active Manager access to Pro Alpha reproduced `get_event_reservations_v1` HTTP 400 / PostgreSQL `P0001 NOT_HOST`; the current RPC still compares `events.host_id` to `auth.uid()`. This is the existing JF-CLOSE-017-C2 pending/error-vs-empty and first-class Host-authority gap. No SQL/RPC/policy or application workaround was made.
- **Changes and limits:** No marketing or Dashboard source/test file changed; HEAD, staged state and source Git status stayed equal to the pre-run record. Only the reusable evidence harness, local egress guard, environment identity/result files and this closure record changed. JF-CLOSE-006 remains `IN_PROGRESS`; signup, recovery/verification email, password change/session revocation, missing-profile/offline, owner acceptance and remaining 004/005 gates are still open. JF-CLOSE-007 and `LIVE_BINDING_UNVERIFIED` are unchanged.
- **Shutdown/restart:** Chrome, Next, Vite and deny proxy stopped. The JF004 DB/Auth/REST and both task ingress containers were stopped without deleting containers, network or volume. Restart DB and wait for `pg_isready`, then start Auth/REST and `jf-close-006-browser-ingress-run01`; after each gateway restart remove its container-local default route before running the harness.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-006/real-auth-browser-20260913T111836124Z/results.json`, `environment-identity.json`, and `manager-reservation-authority.json`.

---
## JF-CLOSE-006 Real Signup / Verification / Recovery Lifecycle (2026-09-13)

- **Bound local environment:** Reused JF004 DB/REST, internal network and persistent disposable volume without reset/replay. Task-only GoTrue v2.196.0 required confirmation and sent SMTP only to cached Mailpit v1.30.2; exact local verification/recovery callbacks were allowlisted. Marketing `127.0.0.1:41730`, Dashboard `127.0.0.1:41731` and Auth/REST/Mailpit ingress `127.0.0.1:65435` were loopback-only; the gateway default route was removed and external egress probes were blocked. Owner-UAT was not used or mutated.
- **Real browser result:** `node harness/auth-lifecycle-browser.mjs` exited 1 with 23 PASS, 4 FAIL and 2 NOT_RUN. Real mail links were opened unmodified through GoTrue `/verify` and the accepted marketing callbacks. Verification visible state, pre-verification denial, recovery form, confirmation mismatch, password update, old-password denial, new-password login, reused/missing/corrupt-link failures, duplicate-email no-access and offline/API error visibility passed. No Auth/backend mock, Admin createUser, manual profile insert, HAR, trace or secret-bearing screenshot was used.
- **Required open cases:** Current Web has no signup form; direct local Auth signup was diagnostic only and is not UI acceptance. Normal signup created an Auth identity but no `user_profiles` row, so workspace could not be accepted as a valid no-Host empty state; the repaired UI now shows the failure explicitly. No authenticated Web password-change surface exists. Genuine recovery expiry was not run. The accepted local/others/global session scope cannot be graded because the full JF-AUTH-LOCK-001 decision text was not found. Observed only: both pre-change refresh chains and the acting recovery refresh returned 400, while a preissued 3600-second access JWT still read the tested REST resource with HTTP 200.
- **Narrow source repair:** Marketing forgot-password uses a task-overridable local reset callback while retaining the production canonical default; `/auth/verified` no longer reports success without a confirmed session. Dashboard Host access now preserves RPC/member-load errors and ProfileWorkspace renders them with `role=alert` instead of an empty summary. Dashboard and marketing typechecks PASS; the focused Host authority regression is 7/7 PASS. The pre-existing `public-surface-routing.test.mjs:11` syntax error remains outside this Auth delta.
- **Fixture/account boundary:** Baseline 5 Auth users, 5 profiles, 5 Hosts and 9 memberships/8 active memberships remain. Iterative real signup runs added five task-labelled Auth users (three confirmed) and no profile/Host/membership; they were retained as disposable test records. Existing fixture credentials were unchanged. JF-CLOSE-017-C2 `NOT_HOST`/empty-summary remains a known separate failure.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-006/real-auth-lifecycle-20260913T123107612Z/results.json`, `environment-start.json`, `verification-summary.json`, and `final-state.json`.


## ACCOUNT-PROFILE-ADDRESS-20260913 Ã¢â‚¬â€ JF-CLOSE-006 / 007 BOUNDED CONTINUATION

Current sources: Dashboard HEAD ee494fa7090164fbb26fad7b5d2264b3a9589554 (dirty), Mobile HEAD 5c2a5ae11af3b164b6319c48f4948f72d81c4196 (dirty), Platform HEAD 0bc7c1102bd0252f09e221a55902688396358c9f (dirty). HEAD does not represent the dirty files. Rollback-only byte copies and SHA256 verification: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-006/account-profile-address-20260913T145931167Z/baseline-manifest.json.

Implemented source foundation: Dashboard /signup, /profile/complete, /settings/contact and /settings/addresses; missing-profile routing; Web username edit; Mobile confirmation-password parity and private contact/address routes; common server RPC clients; support-export source inclusion. The first real run reproduced a stale-null profile query-cache loop after successful 201 writes; the narrow fix reloads the canonical profile and seeds the real query result before /workspace. No migration/schema mutation occurred.

Evidence: results.json SHA256 C65A5CB56042A0D6700083B5DF5241B9F3F486907496BEB2A4118A6B74899489 Ã¢â‚¬â€ 15 PASS, 0 FAIL, 6 NOT_RUN. Real Dashboard signup, local Mailpit link, marketing verification callback, real password login, canonical+legacy profile creation, valid no-Host workspace, optional phone/address, Web username update, duplicate-username no-overwrite and browser egress denial passed. existing-account-regression-results.json SHA256 3D45602FC9085ED327324E68388C4CEF824B51AC90E99216270BFB4A9E576AC1 Ã¢â‚¬â€ 14/14 real login/Pro/Semi-Pro/foreign-Host denial/logout regression PASS. Browser/Auth were not mocked; Admin createUser/manual profile insert were not used.

Static checks: Dashboard typecheck PASS; Mobile tsc --noEmit PASS; platform pnpm run typecheck:web PASS; 13/13 focused source/privacy/export tests PASS. Candidate migration contract tests are not DB behavior tests. Migration 20260913150000_private_account_contact_and_delivery_addresses_v1.sql is additive and NOT_APPLIED; therefore contact/address CRUD, default persistence/relogin, cross-user read/write denial, public nonleak and export runtime remain NOT_RUN. Native remains NOT_RUN because F25 is open and no safe local native runtime was used. Account deletion/export code is source-bound only, not deployed acceptance.

Task states remain IN_PROGRESS. JF-CLOSE-006 recovery expiry, authenticated Web password change, session-revocation contract, owner acceptance and 004/005 gates remain open. JF-CLOSE-007 Managed Hosts / Work Access work remains open. JF-CLOSE-017 get_event_reservations_v1 -> NOT_HOST/empty-summary known failure and all LIVE_BINDING_UNVERIFIED records are unchanged.

Next single action: independently review the additive private-data migration/RPC/GRANT/RLS candidate, thenÃ¢â‚¬â€only with explicit disposable-DB write authorizationÃ¢â‚¬â€apply it to the isolated JF004 environment and run private_account_data_v1_behavior.sql plus real Web CRUD/default/relogin/cross-user/public-nonleak/export acceptance. Do not apply to owner-UAT or production.


## JF-CLOSE-007 PRIVATE CONTACT / DELIVERY ADDRESS DISPOSABLE ACCEPTANCE (2026-09-13)

- **Target identity:** Applied only to local Docker Desktop container `jf-close-004-isolation-20260908-run01-db` (ID `6544e574...`), image `sha256:28f0e16...`, internal JF004 network `ddaa03ca...` and volume `jf_close_004_isolation_20260908_run01_db`. Separate owner-UAT `a5bde9e1...` remained running and unmodified; production was not contacted.
- **Migration and correction:** Initial hash `CCFA571...` applied cleanly. Post-apply catalog showed the no-privileges replay gave `service_role` no SELECT, contradicting the existing support-export reader. The same not-yet-production candidate was minimally corrected to explicit service-role SELECT only and re-applied with final SHA256 `1337211133A06A02BFF80B21616D4E1A818883B96CC66882DBBEFEF8A813A6A2`. Anon/authenticated direct table access remains denied; self RPC EXECUTE remains authenticated-only.
- **Real API/RLS:** `private-data-api-acceptance.mjs` exit 0, 22/22 PASS. Contact empty/create/normalize/change/unverified/remove/relogin; two-address CRUD/default/edit/delete/relogin; Manager/Staff isolation; foreign-ID RPC and direct-table denial; client ownership/verified escalation denial; two-session real concurrency (204/204, API and DB default count 1); public profile/Host/Event/Venue/identity payload nonleak; and task-only Auth deletion cascade all passed. No bearer/private value was recorded.
- **Real Web browser:** `private-data-browser-acceptance.mjs` exit 0, 19/19 PASS with normal owner password login. Contact and address CRUD, backend readback, reload, logout/login persistence, empty-workspace behavior, error visibility and browser egress denial passed. First harness attempt's single timing false-negative is preserved; no application source change resulted.
- **Regression/limits:** Dashboard, Mobile and Platform Web typechecks passed; focused Web/Mobile/migration/export contracts 13/13 passed; pre/post Auth/Host browser regression 14/14 passed. Existing `public-surface-routing.test.mjs:11` syntax error reproduced (exit 1) and remains out of this private-data delta. Native E2E remains NOT_RUN under F25; support-export runtime is NOT_RUN because no Edge deploy occurred. JF-CLOSE-007 stays IN_PROGRESS; JF-CLOSE-006, JF-CLOSE-017-C2 and LIVE_BINDING_UNVERIFIED are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/private-data-db-acceptance-20260913T172459353Z/verification-summary.json`, `api-acceptance-results.json`, `browser-acceptance-results.json`, and `existing-account-regression-post.json`.

Next single action: fix the pre-existing `dashboard/src/lib/public-surface-routing.test.mjs:11` parser error and run its intended route ownership assertions; do not infer production migration, native, owner acceptance or full Personal relationship parity from this disposable sub-scope.

---

## PUBLIC SURFACE ROUTING TEST PARSER REPAIR (2026-09-13)

- **Narrow repair:** At dirty Dashboard HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554`, `src/lib/public-surface-routing.test.mjs:11` reproduced `SyntaxError: Unexpected token ':'` before any intended assertion ran. The current file was preserved at SHA256 `4F71CCB8A3739669FF59EDEE4F96897CF30820AD1FAFCFC9EC9DF5EDA495776F`. Only regex-literal slash/bracket/optional-chain/call escaping was corrected; assertions and production route/helper sources were not removed or changed. Final test-file SHA256 is `351F35D29A5641F7907F6A7A391354F08C8EA9ED66DAB2BA40AC447F8B921BBF`.
- **Executed result:** Focused `node --test src\\lib\\public-surface-routing.test.mjs` is exit 0, 3/3 PASS; the Person/Host delegation, workspace public identity links/avatars, and profile username/public URL assertions all executed. The two-file routing/public-surface group is exit 1, 8/9 PASS: `asset-routing.test.mjs` has a stale `currentRouteLiterals` contract that omits existing `/signup`, `/profile/complete`, `/settings/contact`, and `/settings/addresses` routes. This is a test-contract mismatch, not a newly observed production route implementation defect; neither file nor `App.tsx` was changed for that FAIL.
- **Regression and limits:** Dashboard typecheck exit 0; Web private account/address contracts 4/4 PASS; Mobile private account/address contracts 2/2 PASS; disposable real Auth/Host browser regression 14/14 PASS. JF-CLOSE-006/007 stay IN_PROGRESS. LIVE_BINDING_UNVERIFIED, Native E2E, runtime export, electronic-ticket E2E, owner acceptance, and JF-CLOSE-017-C2 remain unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/public-surface-routing-repair-20260913T180506910Z`.

Next single action: within the existing JF-CLOSE-007 route-contract follow-up, reconcile only `src/lib/asset-routing.test.mjs` route literals and representative SPA coverage with the four already-mounted account routes, then rerun the same two-file 9-assertion group; do not change production routing to satisfy the stale list.

---

## JF-CLOSE-007 ASSET ROUTING CONTRACT ALIGNMENT (2026-09-13)

- **Test-only alignment:** At dirty Dashboard HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554`, `src/lib/asset-routing.test.mjs` was preserved at SHA256 `BEA3CB6599C6F32815DF2917C752333C38838F9707BF4A0ED7F8A87B1B288EE7`. The already-mounted `/signup`, `/profile/complete`, `/settings/contact`, and `/settings/addresses` routes were added to both the exact route inventory and representative SPA coverage without removing or weakening existing assertions. Final test SHA256 is `45C3B0DF8F94F2E00835422C106AD1467060874ABB4C4141A16ABF869CADAC01`.
- **Executed result:** `node --check src/lib/asset-routing.test.mjs` exit 0. The two-file routing group remains exit 1 and 8/9 PASS, but the former exact-route-list failure now passes. A1 now exposes a real static deep-link gap: `public/_redirects` has no `/signup` or `/profile/complete` rule/family. `/settings/contact` and `/settings/addresses` are covered by the existing `/settings/*` proxy. Production `App.tsx` and `_redirects` were not changed.
- **Regressions and limits:** Dashboard typecheck exit 0; Web private account/address contract 4/4 PASS; Mobile private account contract 2/2 PASS. Auth/Host browser was not rerun because only the test file changed and no shared production contract changed. JF-CLOSE-006/007 remain IN_PROGRESS; Native E2E, runtime export, ticket E2E, JF-CLOSE-017-C2 and LIVE_BINDING_UNVERIFIED are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/asset-routing-contract-alignment-20260913T181728112Z`.

Next single action: with separate production-config write authorization, add bounded Dashboard SPA proxy coverage for the already-mounted `/signup` and `/profile/complete` paths in `dashboard/public/_redirects`, then rerun the same two-file 9-assertion group. Do not add a catch-all proxy.

---

## JF-CLOSE-007 DASHBOARD SPA ROUTING COVERAGE REPAIR (2026-09-13)

- **Bounded config repair:** At dirty Dashboard HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554`, `public/_redirects` was preserved at SHA256 `2EB1485B27BF3C571C7EC2533BEBF96456EC183DB83946BB5AFC8B4A9275D37D`. Exact `/signup  /  200` and `/profile/complete  /  200` SPA rewrites were added before all splat rules. No catch-all or redundant settings rules were added; final source SHA256 is `E603C46F134742D7B31E47C59153863073058DECE392F45D05C6728628BBB564`.
- **Static/build proof:** `node --check src/lib/asset-routing.test.mjs` exit 0 and the two-file routing group moved from 8/9 to 9/9 PASS. `npm.cmd run build` exited 0 without disabling the production guard; Vite copied `public/_redirects` to `dist/_redirects` with byte-equivalent SHA256 `E603C46F...`. This proves the local build-copy contract, not live Cloudflare binding.
- **Local browser:** Built output under loopback-only Vite preview passed 9/9 assertions: direct and refreshed `/signup` rendered the registration form; direct and refreshed `/profile/complete` returned the SPA shell and the existing anonymous Auth guard redirected to `/login`; both settings routes retained the same guard; a hashed static asset returned 200; browser egress hit the deny proxy. Two harness-only false negatives were preserved before correcting a CDP DOM-object return assumption; no application source resulted from them.
- **Regression and limits:** Dashboard typecheck exit 0; Web private account/address contract 4/4 PASS; Mobile private account contract 2/2 PASS. No router, page, Auth, navigation, query/fragment handling, public-web source or live deployment was changed. JF-CLOSE-006/007 remain IN_PROGRESS; Native E2E, runtime export, ticket E2E, JF-CLOSE-017-C2 and LIVE_BINDING_UNVERIFIED remain unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/dashboard-spa-routing-coverage-repair-20260913T182302724Z`.

Next single action: continue existing `JF-CLOSE-007-D01-INTEGRATION` by reconciling the preserved historical Managed Hosts / Work Access behavior with the current `ProfileWorkspacePage.tsx`, under a separate source-write/runtime-test authorization; redirects remain non-parity evidence.

---

## JF-CLOSE-007-D01-INTEGRATION — Managed Hosts / Work Access (2026-09-13)

- **Current integration:** The existing `ProfileWorkspacePage` remains the single `/workspace` entry and now separates personal account, owner/manager Host contexts, and Host Staff/exact Event work access. Host tier and membership/assignment role remain independent; all identifiers and capabilities come from `get_my_host_contexts_v2` or `get_my_event_contexts_v1`.
- **Reproduced and repaired defect:** The first complete real run reached the exact assignment from `/workspace`, but the existing `/staff` list used a nested direct-table read whose event relation was hidden by RLS, rendering `—`. `StaffEventsPage` now uses `get_my_event_contexts_v1`; `StaffScannerPage` uses `can_scan_event_v1` plus the exact event context. No RLS, RPC, migration or mobile-first scanner behavior was weakened or changed.
- **Real disposable result:** On the verified JF004 DB, the final workspace harness passed 41/41 assertions across personal-only, Pro owner, Semi-Pro owner, Manager, Host Staff, exact Event Scanner and mixed Manager+Event cases. Foreign Host/event IDs, expired/removed memberships and revoked assignment did not grant access; an injected event-RPC failure produced an error rather than an empty state. Task-only event/assignment rows were removed at the end.
- **Regression:** Workspace/Host unit-contract group 59/59 PASS, Dashboard typecheck PASS, existing Auth/Host browser regression 14/14 PASS, public routing 9/9 PASS, Web private contract 4/4 PASS, Mobile private contract 2/2 PASS. Dashboard HEAD remains `ee494fa7090164fbb26fad7b5d2264b3a9589554` with a dirty tree and zero staged files.
- **Limits:** This closes only the D01 integration sub-check locally. JF-CLOSE-007 remains `IN_PROGRESS`; broader preferences, native/owner acceptance, JF-CLOSE-017-C2, F25, ticket/commerce/payment, production deployment and `LIVE_BINDING_UNVERIFIED` are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/managed-hosts-work-access-20260913T184414622Z/verification-summary.json` and `workspace-access-browser-results.json`.

Next single action: continue `JF-CLOSE-007-C2` with a narrowly authorized unsaved-edit/Host-switch and refresh/deep-link acceptance for the remaining Personal preferences surface; do not reopen D01, 017 or deployment work.

---

## JF-CLOSE-007-C2 — Personal preferences / unsaved edit / Host switch / deep link (2026-09-13)

- **Actual route scope:** Current `App.tsx` mounts `/workspace`, `/settings/profile`, `/settings/contact`, and `/settings/addresses` as authenticated account routes. No Host-scoped preference route is mounted in this C2 scope; none was invented. Personal profile writes the authenticated `user_profiles` row, while contact/address use self-scoped RPCs. Authorized Host selection remains separate and RPC-derived.
- **Reproduced and repaired defect:** The real pre-fix browser run showed that Profile and Contact success feedback remained visible after a new unsaved edit began. `ProfilePage.tsx` now resets the existing mutation state on field change; `ContactSettingsPage.tsx` clears prior success/error and conservatively clears the displayed phone-verification state on edit. No router, Host authority, DB, RPC, RLS or migration changed.
- **Real disposable result:** The final loopback-only JF004 run passed 106/106 assertions for anonymous and authenticated deep links, personal-only/Pro/Semi-Pro/Manager/Staff/mixed fixture coverage, profile/contact/address save-reload, unsaved refresh and Host switch, back/forward context, controlled API failure/retry, and foreign stale Host ID normalization. Two independent real browser sessions observed the current no-version contract as last-write-wins; no conflict architecture was invented. Task data was restored.
- **Regression and limits:** Dashboard typecheck passed; workspace/Host contracts 35/35, D01 browser 41/41, Auth/Host browser 14/14, public routing 9/9, Web private contract 4/4, and Mobile contract 2/2 passed. C2 is `VERIFY_PENDING`, not complete: native deep links and owner acceptance remain NOT_RUN. JF-CLOSE-007 remains `IN_PROGRESS`; F25, LIVE_BINDING_UNVERIFIED, runtime export, ticket/commerce and JF-CLOSE-017-C2 are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/personal-preferences-c2-20260913T191922645Z/verification-summary.json` and `browser-results.json`.

Next single action: execute `JF-CLOSE-007-C3` owner acceptance for the now hash-bound Web Personal/workspace journeys; do not treat that as native acceptance, production/live binding, or permission to remediate F25.

---

## JF-CLOSE-007-C3 — Multi-Host / Multi-Tier Owner presentation (2026-09-14)

- **Fixed product model and current source:** One real Auth user retains one Personal workspace and multiple independent professional contexts in the existing V3 Dashboard; Host tier and membership/assignment role remain separate axes. No Dashboard, route, framework or application source was added or changed. The running local presentation remains bound to dirty Dashboard HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554` / `owner-experience-v3`, 34 effective file hashes and source-binding SHA256 `909192E311E7D10F1AE62496F86B9E89DCB3CEF9F2A89DE9A2953888663278C0`.
- **Disposable fixture preparation:** Existing JF004 identities and Hosts were reused; no Auth user or Host was created. One already-expired Staff membership row on existing Semi-Pro Beta was rebound as the same user's active Manager presentation fixture, and that user received the existing C3 Staff Review Event scanner assignment through the normal owner-authorized API. These fixture writes remain disposable presentation preparation, not onboarding or product behavior acceptance. Owner-UAT and production were not changed.
- **Real acceptance proof:** The final egress-restricted browser/normal-bearer run passed 81/81 assertions. In one login session, Personal plus Pro Alpha Owner, Legacy Seeded Pro Owner, Semi Alpha Owner, Semi Beta Manager, Pro Beta Staff and the exact Staff Review Event appeared in their correct groups. Pro → Semi-Pro → Pro → Semi-Pro and Pro Alpha → second Pro switches retained the same Auth identity, selected the exact Host ID, rendered the exact active Host name/role and issued Host-scoped Event reads for the selected ID. Pro did not expose Semi-Pro Business/Reservation navigation; Semi-Pro did. Staff Host could not open the management Dashboard; Owner → Manager → Staff Event remained one real session.
- **Regression and acceptance boundary:** Dashboard typecheck PASS; workspace/Host contracts 35/35, public routing 9/9, Web private account contract 4/4 and Mobile contract 2/2 PASS. The earlier same-source C3 smoke remains 109/109 PASS. Native E2E is still NOT_RUN under F25. This technical evidence only makes the Owner journey `READY_FOR_REVIEW`; it does not supply an Owner decision. `JF-CLOSE-007-C3` owner acceptance remains pending, `JF-CLOSE-007` remains `IN_PROGRESS`, and production/`LIVE_BINDING_UNVERIFIED` are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/owner-jf004-c3-20260913T220026356Z/multi-host-owner-summary.json`, `multi-host-owner-results.json`, and `owner-acceptance-checklist.json`.

Next single action: the Owner reviews `http://127.0.0.1:41731/workspace` using the prepared same-user multi-Host journey and returns exactly `ACCEPTED`, `ACCEPTED_WITH_FOLLOWUPS`, or `REJECTED` with any component-specific notes. Do not start Native/F25, production or another Dashboard.

---

## JF-CLOSE-007-C3 — Personal Hub + Public Profile Bridges (2026-09-14)

- **Exact source:** Dirty Web HEAD remains `ee494fa7090164fbb26fad7b5d2264b3a9589554` / `owner-experience-v3`; Mobile contract source remains `5c2a5ae11af3b164b6319c48f4948f72d81c4196` / `owner-experience-v3-mobile`. HEAD alone is not the source identity. The 70-file Web/Dashboard/Public/Mobile snapshot SHA256 is `1B9B3569D7557C321E7C0E58CA8B4E94F1E945D715A7C1D57F21B684ABFFC5F7`.
- **Implemented product bridge:** `/workspace` is now Personal identity first, real Personal activity second, managed professional contexts third and Work/Staff access fourth. The Personal card exposes separate canonical public `/u/:handle` view and `/settings/profile` edit actions without presenting Auth email as public identity. Existing `get_my_tickets_v2` and public identity data drive truthful activity state; existing Mobile event/ticket deep links are used instead of inventing Web systems. Managed Pro cards bridge to `/organizers/:id`; Semi-Pro cards bridge only to a real active `/venue/:id`; `Yönet` continues to open the existing Dashboard with exact Host context.
- **Local environment correction:** The preserved JF004 anon JWT had expired (`PGRST303`). No DB/schema/production change was made. The task-local ingress allowlist was narrowed to the two exact loopback origins (`41730`, `41731`), and a four-hour `anon` JWT was derived from the existing disposable JF004 signing key only in process memory for the presentation build; no credential value was recorded. F02 remained enabled and correctly blocked an accidental production-mode preview until the existing development preview mode was used.
- **Technical result:** Personal Hub/persona/public projection/responsive browser acceptance passed `90/90`; the current-source multi-Host Dashboard/stale-context regression passed `81/81`. Dashboard typecheck PASS; focused Dashboard unit/contract tests `44/44`; routing/private Web tests `13/13`; Public Web typecheck and contracts `44/44`; Mobile private-account contract `2/2`. Desktop and 390px full-page QA found the intended order and no horizontal overflow. Public anon Person, Pro Organizer and Semi-Pro Venue payloads excluded private account fields; Venue address remained correctly treated as public business data.
- **Owner boundary:** The hash-bound loopback presentation is running at `http://127.0.0.1:41731/workspace` with a credential-safe visible Owner browser. `OWNER_ACCEPTANCE = PENDING`, C3 stays `NOT_RUN` for Owner decision, and JF-CLOSE-007 stays `IN_PROGRESS`. Native/F25, production/`LIVE_BINDING_UNVERIFIED`, runtime export, ticket E2E and JF-CLOSE-017-C2 are unchanged.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/personal-hub-c3-20260913T233629819Z/source-snapshot.json`, `personal-hub-browser-results.json`, `multi-host-owner-regression-results.json`, `verification-summary.json`, and `owner-acceptance-checklist.json`.

Next single action: the Owner reviews the visible hash-bound Personal Hub journey and returns exactly `ACCEPTED`, `ACCEPTED_WITH_FOLLOWUPS`, or `REJECTED` with component-specific notes. Do not begin Native/F25, production, commerce or a new Dashboard.

---

## JF-CLOSE-007-C3 — Mobile Personal Persona → Web Personal Hub parity (2026-09-14)

- **Capability coverage:** The bounded Mobile Personal navigation/action graph is recorded row-by-row in `capability-matrix.json`. `/workspace` now exposes visible, typed entries for the existing feed/discovery, Personal Event/create/draft/reminder, ticket/reservation, photo/media, profile activity, Personal messaging, friends/requests, professional following, share groups, clubs, notifications and Personal settings capabilities. Existing Web profile/contact/address routes remain full Web surfaces. Other existing capabilities use exact `joinfolk:///...` handoffs and are not presented as Web implementations; no fake count, gallery, wallet, message or placeholder was added.
- **Authority boundaries:** Personal messaging does not reuse the Host-only Dashboard `/messages` client. Friendships and professional Host following remain distinct. Public `/u/:handle` now renders the existing allowlisted Personal public Event projection instead of hiding it behind organizer identity. Current Public Web still has no Personal media/friend/message visitor UI; reels/general video posts, saved/interested, Personal followers, Personal blocked-user settings and profile share/QR were not found as real Personal owner surfaces and remain explicit gaps. Private Auth email, contact/address, tickets and Host/work authority remain excluded from the public Person projection.
- **Exact source and tests:** Dirty Web HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554` / `owner-experience-v3` and Mobile HEAD `5c2a5ae11af3b164b6319c48f4948f72d81c4196` / `owner-experience-v3-mobile` are bound by a 113-file source snapshot with SHA256 `9ADE307F35B4F5580CA4E421FE733C570975875440C231934AE618F8DC899065`; HEAD alone is not treated as the source identity. Dashboard Personal/workspace contracts 8/8, routing 9/9, private account 4/4, Public Web contracts 46/46, Mobile Personal contracts 63/63, Dashboard/Public/Mobile typechecks, Personal Persona browser 114/114, same-user multi-host/multi-tier 81/81 and real Auth/Host browser 14/14 PASS.
- **Owner presentation:** The existing disposable JF004 database and loopback/egress-isolated presentation were reused without schema/fixture/production/owner-UAT changes. Desktop and 390px technical render checks passed. The new source-bound review remains available at `http://127.0.0.1:41731/workspace`; credentials are delivered only by the local `owner-launch.mjs` persona helper and are not recorded. `OWNER_ACCEPTANCE = PENDING`, `JF-CLOSE-007 = IN_PROGRESS`, `NATIVE_E2E = NOT_RUN` under F25, and `LIVE_BINDING_UNVERIFIED` is unchanged. The prior Personal Hub Owner snapshot is superseded for product review, not rewritten.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/personal-persona-parity-20260914T005249783Z/source-snapshot.json`, `capability-matrix.json`, `personal-persona-browser-results.json`, `multi-host-owner-regression-results.json`, `auth-host-regression/results.json`, `verification-summary.json`, and `owner-acceptance-checklist.json`.

Next single action: the Owner reviews the hash-bound local Personal Persona representation and returns exactly `ACCEPTED`, `ACCEPTED_WITH_FOLLOWUPS`, or `REJECTED`, separating any Web public media/social gap or later visual-design request from this technical parity acceptance. Do not start Native/F25, production, JF-CLOSE-017, commerce or another Dashboard.

---

## JF-CLOSE-007-C3 — Owner decision: ACCEPTED_WITH_FOLLOWUPS (2026-09-14)

- **Owner decision:** At `2026-09-14T01:54:44.7832126Z`, the Owner explicitly accepted the Personal Persona capability coverage; the one-Auth-user Personal plus multiple Pro/Semi-Pro professional-profile model; reuse of the existing Dashboard; Managed Hosts / Work Access separation; the Personal/Public identity projection model; and the current technical route/data-authority mapping. The Owner also requires every real Mobile Personal capability to remain represented in the canonical Web Personal capability manifest.
- **Hash-bound acceptance:** The accepted source is the 113-effective-file snapshot in `personal-persona-parity-20260914T005249783Z/source-snapshot.json`, SHA256 `9ADE307F35B4F5580CA4E421FE733C570975875440C231934AE618F8DC899065`, at dirty Web HEAD `ee494fa7090164fbb26fad7b5d2264b3a9589554` / `owner-experience-v3` and Mobile HEAD `5c2a5ae11af3b164b6319c48f4948f72d81c4196` / `owner-experience-v3-mobile`. A decision-time comparison found no changed effective source file. Technical evidence remains Dashboard Personal/workspace 8/8, routing 9/9, private account 4/4, Public Web 46/46, Mobile Personal 63/63, Personal Persona browser 114/114, multi-host/multi-tier 81/81 and Auth/Host browser 14/14 PASS: 339/339 required assertions plus the recorded typechecks.
- **Non-blocking design follow-ups:** The Owner did not accept the current visual presentation as final UI/UX. Final information-architecture presentation, visual hierarchy, navigation/tab design, card/list composition, responsive visual treatment, typography/spacing/color/component styling, full-page versus panel/menu placement and final naming/copy are intentionally deferred to a dedicated design phase. They are non-blocking for this technical closure and do not authorize further visual redesign under JF-CLOSE-007. `capability-matrix.json` is the canonical design input; future UI/Figma work must not silently omit a represented Mobile Personal capability.
- **Status and environment:** `JF-CLOSE-007-C3 = PASS` with `ACCEPTED_WITH_FOLLOWUPS`; the parent `JF-CLOSE-007` remains `IN_PROGRESS`. Native/F25, runtime export, production and `LIVE_BINDING_UNVERIFIED` remain open and unchanged. After the decision, the task-owned Dashboard/Marketing presentation processes, deny proxy and visible Owner Chrome were stopped. The disposable JF004 DB/Auth/REST/ingress resources and their volumes/network were preserved for reuse; owner-UAT and production were not changed.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/personal-persona-parity-20260914T005249783Z/owner-decision.json`, `owner-acceptance-checklist.json`, `verification-summary.json`, `capability-matrix.json`, and `source-snapshot.json`.

Next single action: under separate F25 remediation authorization, remove the tracked Mobile production-environment exposure without reading or copying secret values; then run the hash-bound native Personal Persona acceptance required by JF-CLOSE-007 C1/C2. Do not resume Web visual redesign in this task.

---

## F25 + safe Native runtime preparation (2026-09-14)

- **F25 classification:** At Mobile HEAD `5c2a5ae11af3b164b6319c48f4948f72d81c4196` / `owner-experience-v3-mobile`, `.env` remains tracked in HEAD and index and equals HEAD. Secret-safe metadata inspection classified its four values as public client configuration: one public Supabase URL, one Supabase publishable/legacy-anon credential and two public boolean feature flags. No service-role, database, management, EAS/Sentry, signing, webhook or private-key credential class was observed. Result: `NO_SECRET_INCIDENT`; rotation and history rewrite are not required. `.env` entered history at `901038d886e85fbea6590c19f7a69d8c80b6c4d8` and changed in two commits. Local remote-tracking refs contain the commits, but no network verification occurred, so `REMOTE_EXPOSURE_UNVERIFIED` remains the precise remote classification.
- **Tracking remediation:** `.gitignore` now ignores `.env`/`.env.*` while preserving `.env.example`; the new template contains names only. The original `.env` received a byte-identical private backup outside source/evidence. No index/staged mutation occurred, so the Owner action `git rm --cached -- .env` remains required before F25 tracking remediation is complete.
- **Fail-closed local contract:** Development execution now requires explicit `EXPO_PUBLIC_ENVIRONMENT=local-test`, a local/private Supabase URL and explicit local Web/Auth/Dashboard origins. Missing test configuration, public fallback, privileged Supabase credentials and unknown credential classes fail closed. Auth callbacks and outbound Dashboard/public/share links use the validated origins; production defaults remain confined to the production branch of the validator.
- **JF004/Expo readiness:** The exact disposable JF004 DB/image/network/volume and private-data migration SHA256 `1337211133A06A02BFF80B21616D4E1A818883B96CC66882DBBEFEF8A813A6A2` were revalidated; Auth and REST health returned 200, ingress had no default route, and owner-UAT/production were untouched. The helper runs Expo Go offline with dotenv loading disabled, Metro loopback-only on `127.0.0.1:18081`, and fixed non-open proxies on the selected private device interface (`:8081` Expo, `:65436` API). The iOS bundle scan found one public anon JWT and zero privileged JWT, shaped Supabase secret or private-key material.
- **Checks and boundary:** Mobile TypeScript exit 0; all Mobile `.mjs` contracts 194/194 PASS; safe-runtime/deep-link/authority assertions are included. Seventeen Web Personal handoffs resolve to mounted Mobile routes, and Personal/Pro/Semi-Pro/Manager/Staff authority remains separated. The Expo Go server and task proxies were stopped after smoke; JF004 volumes/network were preserved. No physical iPhone journey ran: `NATIVE_E2E = READY_NOT_RUN`. This does not change `JF-CLOSE-007 = IN_PROGRESS`, JF-CLOSE-026 production-build blocking, runtime export, owner-UAT, production or `LIVE_BINDING_UNVERIFIED`.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/f25-native-runtime-20260914T072643002Z/f25-classification.json`, `source-snapshot.json`, and `native-readiness-results.json`.

Next single action: after the Owner removes `.env` from the Git index with the recorded non-staging-preserving command, run the physical-iPhone Expo Go Personal → Pro → Semi-Pro → Manager → Staff acceptance against this pinned JF004 helper. Do not use production credentials or begin Web redesign.
---

## JF-CLOSE-007 — Private account support-export local Edge acceptance (2026-09-15)

- **Exact local runtime:** Current `support-export` source at platform HEAD `0bc7c1102bd0252f09e221a55902688396358c9f` / `feat/v1-public-venue-authority-v1` has SHA256 `7B5ACA5D5E89F2B0030C6E994600E7FA31A81C0E47E8A57C66B4B912782BA32B`. Supabase Edge Runtime `v1.74.3` ran on the internal JF004 network and was exposed only through `127.0.0.1:65438`; its backend was the disposable DB container `6544e5746235e98ba3f66220ec14c1348f63335feb6fa130f209c072b787488e` plus the existing JF004 Auth/REST/storage resources. Production and owner-UAT were not contacted or mutated.
- **Runtime contract and result:** The existing mechanism is support-operated, not self-service: a normal authenticated `is_ops` user creates an export for an explicit target user, while the server-only service client scopes private contact and delivery-address reads to that target `user_id`. The final real local Edge suite passed 159/159 assertions, including JSON/CSV signed download content, one private contact, two addresses with one default, cross-user isolation, canonical empty state, auth denial and secret-field scanning. Two separate controlled backend failures confirmed contact/address query errors return `500 EXPORT_GENERATION_FAILED` rather than an empty export; a current valid service-role bearer was rejected as a user caller with `401 AUTH_REQUIRED`.
- **Reproduced defect and minimum repair:** Before the repair, a request without `Authorization` was misclassified as `500 SERVER_CONFIGURATION_MISSING`; an invalid bearer already returned 401. `supabase/functions/support-export/index.ts` now separates missing request authorization from missing server configuration and returns `401 AUTH_REQUIRED`. The focused source test records that boundary. Source contracts passed 8/8; exact cached-SDK Edge typecheck passed. Standard Deno lint still reports the pre-existing direct `npm:` import convention (`no-import-prefix`); excluding only that known rule reports no additional lint issue, and no dependency/import migration was made in this task.
- **Disposable fidelity and cleanup:** Canonical service-role ACLs for `privacy_export_requests` and `venue_reservations` and the private `privacy-exports` bucket were restored only in JF004 because the historical `--no-privileges` restore had omitted them. RLS stayed enabled; no source migration or policy changed. The temporary support-operator flag was restored to false, no ops profile remains, and storage migration count stayed unchanged. Private contact/address export categories use the same canonical tables as Web/Mobile, whose Auth-user `ON DELETE CASCADE` contract was already accepted; this is not account-deletion UI/runtime acceptance.
- **Boundary:** This closes only the local disposable support-export runtime gap. It is not production deployment, production export, owner-UAT acceptance or `LIVE_BINDING_VERIFIED`. `JF-CLOSE-007` remains `IN_PROGRESS`; `JF-CLOSE-008` account-deletion runtime and broader privacy/retention acceptance remain open.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-007/private-account-export-local-edge-20260914T213411120Z/verification-summary.json`.

Next single action: execute the existing `JF-CLOSE-008` account-deletion local runtime acceptance against disposable JF004, including authenticated retry/failure handling and private contact/address cascade parity; do not deploy or touch owner-UAT/production.

---

## Production authority migration normalization RC (2026-09-16)

- **Remote-ledger recovery:** All six production-only ledger migrations absent from the canonical directory were recovered exactly: three from Git objects and three from accepted hash-bound evidence/applied-history copies. No file was reconstructed and none was inserted into canonical history. The proven common head remains `20260902220000_public_identity_surface_v1`, with the six pre-head production entries treated as recovered ledger overlays.
- **Narrow successor package:** Five new forward-only, untracked migrations (`20260915193000` through `20260915193400`) replace only the strict first-class Host/Event authority dependency subset of the 27 local-only migrations. They create/backfill first-class Hosts, normalize four memberships and seven invites, map 118 Host-persona Events, preserve three Venue links and twenty Event staff assignments, add the two context RPCs, and harden ACL/RLS/search paths. Standard `supabase db push` is prohibited for this release because it would include unrelated historical gaps.
- **Security contract:** Every introduced SECURITY DEFINER function uses `search_path=pg_catalog` with schema-qualified references. PUBLIC/anon EXECUTE is revoked; authenticated/service_role receive only the reviewed exact signatures. `hosts` grants are explicit: authenticated SELECT and service_role SELECT/INSERT/UPDATE/DELETE; no GRANT ALL remains. Staff assignments do not create Host ownership or Manager authority.
- **Disposable production-shape result:** A fresh isolated PostgreSQL clone used the production schema-only dump and synthetic counts (6/4/7/118/3/20), not production PII. Backup-gate precheck failed closed with exit 3 when evidence was missing, passed with the expected head/counts, all five migrations applied twice with zero duplicate Hosts and zero second-pass Event remaps, and postcheck passed. Normal GoTrue/PostgREST bearer acceptance is 19/19; current RC-C `/workspace` browser smoke is 10/10 with both context RPCs HTTP 200 and no external API origin. Dashboard typecheck and focused contracts passed.
- **Release boundary:** `PRODUCTION_APPLY_AUTHORIZED=false`. The five migrations remain untracked and uncommitted. PITR is disabled, so a fresh verified physical backup/recovery point is required. A reviewed version-scoped runner is also required; no production, provider, DNS, Dashboard deployment or RC-A3 mutation occurred. JF-CLOSE-007 and the Provider Preview Train remain blocked on production authority until these gates close and a separate exact production mutation is authorized.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/provider-preview-train-v1-20260915T101149676Z/production-authority-migration-normalization-v1-20260915T193052098Z/PRODUCTION_AUTHORITY_MIGRATION_RC.json` (SHA256 `6B1008AA839384A6474897AE77DADDD57FF03FE987BFAAA7A4B84DF9F83128BA`) and `EVIDENCE_INDEX.json` (SHA256 `3DE70A260DA0EAF59E7333C2D9DC17D7505B72BDB89FB55BFB23E9A8F7313BF8`).

Next single action: Owner reviews the exact five-file successor package and, if accepted, authorizes Git tracking/commit plus a fresh physical backup and version-scoped production preflight. This is not authorization to apply the migrations.

---

## Production Host/Event authority apply V1 (2026-09-16)

- **Exact authorized release:** Owner authorized one production application only for commit `a50ab47a215d4f3f59437a081470084dfea116be`, reviewed runner SHA256 `F663DC01B044CC2F6C4E9FDA2F286C8501B7B2123344C3692148CC774B2A243C`, production project `nufwrcqjiwbtydgcsukv`, and the five exact successor migrations `20260915193000` through `20260915193400`. Their ledger `statements[1]` SHA256 values match the authorized file hashes 5/5; no sixth or unexpected post-head migration was recorded. The one-use authorization artifact is `CONSUMED — DO NOT RERUN`.
- **Pre-apply and transaction:** Physical backup `1688618671` remained `COMPLETED` at `2026-09-16T02:26:43.403Z`; WAL-G was enabled and PITR disabled. Immediate read-only precheck passed with head `20260902220000`, recovered production-only overlay 6/6, counts `6/4/7/118/3/20`, no successor ledger rows, and zero orphan/duplicate/ambiguous/Venue conflicts. The controlled transaction committed the exact five successors; resulting head is `20260915193400`.
- **Post-apply technical acceptance:** Reviewed postcheck returned `PAMN_POSTCHECK_PASS`: six first-class Hosts, 118 Host-owned Events and twenty preserved staff assignments. RPC signatures, SECURITY DEFINER `search_path=pg_catalog`, exact ACLs, RLS policies, FKs and data parity passed. Masked semantic comparison proves same-UUID Host creation, tier/owner preservation, Event and Venue parity and no duplicate Host. Authenticated-role isolation checks passed for Owner, Manager, Staff and unrelated-user contexts; anon calls to both context RPCs return `401/42501`. Production Auth health and representative public REST read return HTTP 200.
- **Owner/browser acceptance:** `OWNER_POST_APPLY_BROWSER_ACCEPTANCE = PASS`. In the existing authenticated RC-C Preview, `get_my_host_contexts_v2` and `get_my_event_contexts_v1` returned HTTP 200. Managed Hosts and Work Access loaded without their former errors; the expected `Joinfolk` Pro/Owner Host appeared, and selecting it opened the existing Pro Dashboard with the correct Host Workspace and Host-scoped Events surface. Semantic transition: `OWNER_HOST_RELATION_PRESENT_LEGACY_SHAPE → OWNER_HOST_RELATION_PRESENT_FIRST_CLASS_SHAPE`.
- **Boundary and status:** `PRODUCTION_AUTHORITY_APPLY_PASS`. No application/provider/DNS deployment, private-account migration, JF-CLOSE-017/JF-CLOSE-008 work, Git push or production write outside the five authorized migration bodies and their five ledger records occurred. No task-local runner/psql process, production DB connection or listener remains. Unrelated Owner terminals and persistent JF004 resources were preserved.

Evidence: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/provider-preview-train-v1-20260915T101149676Z/production-authority-apply-v1-20260916T073522295Z/PRODUCTION_AUTHORITY_APPLY_RESULT.json` and `EVIDENCE_INDEX.json`.

Next single action: Owner reviews the existing RC-A3 central-account-entry Preview journey through RC-C `/workspace`, now backed by the accepted production Host/Event authority, and returns the RC-A3 decision. Do not cut over Marketing, Dashboard, Router, DNS or domains without a separate authorization.
---

# HANDOFF — CG-07/CG-09 localization: LOCAL commits Web 3e35f2d, Mobile fdbe688 (2026-10-01)

- Full text: CHATGPT_BRIDGE.txt. Evidence: /c/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/i18n-labels-20261001. CG-07/CG-09 VALIDATED_LOCAL_COMMIT; CG-07 remaining English literals need owner terminology decision; native = Android emulator Event Detail only; no status/count/readiness change (evaluate-gates valid, exit 0).

---

# HANDOFF - CG-07 business/membership labels: LOCAL commit Web df210ec (2026-10-01)

- Glossary recorded in UX_CONTRACT "Host-management terminology" + DECISIONS HOST-TERMINOLOGY-01. Web df210ec implements it via dashboard/src/lib/membershipRoleLabel.ts; CG-07 remains VALIDATED_LOCAL_COMMIT with narrowed remaining acceptance (authenticated role acceptance, integrated build, iOS/device, owner acceptance; Mobile/Platform not compared). Full text: CHATGPT_BRIDGE.txt. Evidence: /c/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/business-labels-20261001. evaluate-gates exit 0, valid:true; no status/count/readiness change.

---

# HANDOFF - CG-07 built-app real-session acceptance: validation only, Web df210ec unchanged (2026-10-01)

- Full text: CHATGPT_BRIDGE.txt. Evidence: /c/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/integrated-labels-20261001 (RESULTS.json 125/125, HASHES.txt, before-records/). Non-production vite build of df210ec + run02 real Owner/Manager/Staff sessions; CG-07 stays VALIDATED_LOCAL_COMMIT; no source change/commit; evaluate-gates exit 0 valid:true. run02 stopped (data preserved, 2 additive jf027-labels-staff-* users kept); no task-owned process. Next: Staff/Profile workspace hard-coded copy localization (JF-CLOSE-027).

---

# HANDOFF - CG-07 Personal/Staff workspace copy: LOCAL commit Web a5beda2 (2026-10-01)

- Web commit `a5beda216b7c9e8da9bc64f1ff886053810ee0d7` (parent df210ec), 16 paths: ProfileWorkspacePage, StaffLayout, StaffEventsPage, HostTeamPage, personalHub.ts, professionalApplicationEntry.ts, en/tr/de/es locales (+personalHub, eventAssignmentRole, staffEvents, hostTeam), 5 tests incl. new personal-staff-copy-localization.test.mjs. Backend error text no longer rendered; empty/failure/loading distinct; no permission/router/RPC change.
- Checks: fixture 521/521, node 309/309 (process-local JOINFOLK_PLATFORM_RELEASE_ROOT), vitest 164 passed/11 skipped (process-local fake VITE config), typecheck 0, built-app smoke 123/123 on run02 (retained accounts; 117 Google Fonts requests blocked+recorded). Smoke ran before 5 reviewer wording fixes (not on smoke paths; re-verified by fixture+node). Independent review: no blocking findings.
- Open: StaffScannerPage.tsx Turkish literals (next task), exact-Event Staff built-app case (no assignment in run02), iOS/device, Mobile/Platform, accessibility, Google Fonts release item, CG-03 unapproved. CG-07 stays VALIDATED_LOCAL_COMMIT; evaluate-gates exit 0 valid:true (23 ready/36 not, unchanged), tests 7/7. Full text: CHATGPT_BRIDGE.txt. Evidence: /c/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/personal-staff-copy-20261001. run02 stopped (data preserved), no task-owned process.

---

# HANDOFF - CG-07 StaffScannerPage copy: LOCAL commit Web 6d56b5b (2026-10-01)

- Web commit `6d56b5bc913a1d30472f779fbe04fd072714ed39` (parent a5beda2), 6 paths: StaffScannerPage.tsx, en/tr/de/es locales (+staffScanner block), new staff-scanner-page-contract.test.mjs. Informational mobile-app handoff only: no camera/QR/deep link/check-in action added; access-check failure is now an error state with Try again, denial copy does not name the Event.
- Levels: source diff; fixture 299/299, contract 5/5, tsc 0, read-only review (reported by prior session, not rerun). Built-app denied-state smoke 60/60 (non-production build of the commit, run02 real Auth/RPC, existing staff-host + personal accounts, 4 languages x desktop/390, real Events/Personal-space nav, injected failure -> error + retry). Allowed/assigned-Event state NOT_RUN (no exact-Event assignment in run02; not forced). Not scanner/check-in execution. Google Fonts attempt blocked 26x.
- Glossary check: no concrete mismatch. Event-title observation: page reads events.title directly after access is established (source level); context-RPC title is an unapproved suggestion, nothing changed.
- Orphan worktree export (packet 015) preserved at C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/scanner-page-copy-20261001/WORKTREE_CHATGPT_BRIDGE_EXPORT_015.txt; the plan-root CHATGPT_BRIDGE.txt is the single authority. evaluate-gates exit 0, valid:true; no status/count/readiness change. CG-07 stays VALIDATED_LOCAL_COMMIT. Whole Scanner/027, integrated release, public launch NOT complete.
- Continuation anchors: PLAN_ROOT C:\dev\joinfolk-engineering-handbook\release\joinfolk-v3-closure; WEB_ROOT C:\dev\joinfolk-worktrees\final-integrated-web-v1; RUN02_ROOT C:\dev\joinfolk-evidence\joinfolk-v3-master-closure-audit\JF-CLOSE-004\local-restore-20260930-run02; RUN02_RUNBOOK RUN02_ROOT\RUNBOOK.md; EVIDENCE_ROOT C:\dev\joinfolk-evidence\joinfolk-v3-closure\JF-CLOSE-027 (start run02 only via 'node jf004-run02.mjs verify' then 'start'; stop with 'stop'). Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/scanner-page-copy-20261001. run02 stopped (data preserved), task-owned server and Chrome gone.

---

# HANDOFF - Web Professional Application applicant flow copy/state: LOCAL commit 5067bae (2026-10-01)

- Web commit `5067baee0c8468d3ee0b5ba3ec36fa19515f0a37` (parent 6d56b5bc913a1d30472f779fbe04fd072714ed39), 8 paths: ProfessionalApplicationPage.tsx, professionalTierCopy.ts (i18n keys), en/tr/de/es locales (professionalApplication block), professional-applications-v1.test.mjs, new professional-application-page-contract.test.mjs. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/professional-application-copy-20261001` (TASK_RECORD.md selection written before edits, pre-change/, before-records/, fixture/, fixture-baseline/, smoke/, harness-copy/).
- Selected because CG-07 had no implementation gap left (owner/device/integration items only) and F-026/SRC-03 (D-011/D-012, error != empty) plus hard-coded Turkish were source-demonstrated. Fixed: copy in 4 languages; failed load = error + Try again (never not-found); /:id loading no longer shows the create form; list reloads on route id change (just-created draft no longer lands on not-found - found by the reviewer); labels associated; raw backend text/status codes not rendered. New CHECKLIST content gap CG-10 VALIDATED_LOCAL_COMMIT (under the 012 subgate content_gaps, owner 027); EVIDENCE_INDEX EV-JF027-PROFESSIONAL-APPLICATION-COPY-20261001.
- Checks: fixture 332/332 (stubbed data, presentation evidence; pre-change page fails), node 323/323 (process-local JOINFOLK_PLATFORM_RELEASE_ROOT), vitest 164 passed/11 skipped (process-local fake VITE env), tsc 0, real built-app READ-ONLY smoke on run02 (personal account, 74/74, 0 writes; built before the final route-id fix), one read-only review (1 blocking fixed). NOT run in real consumer: editable/submitted/approved detail and any write path.
- Open: Ops Professional Applications page (D-009, owner 025), window.confirm, owner/device/screen-reader, Mobile/Platform, Google Fonts item, CG-03 unapproved. evaluate-gates exit 0 valid:true (23 ready/36 not, unchanged); tests 7/7; no status/count change. Full text: CHATGPT_BRIDGE.txt.
- Process: run02 stopped (data preserved, 65450 free); task server/Chrome closed; worktree-root CHATGPT_BRIDGE.txt (orphan export) and test-harness/i18n-labels-fixture left untracked.

---

# HANDOFF - Professional Application draft journey + form-state repair: LOCAL commit f4db7fc (2026-10-01)

- Web commit `f4db7fc16398577a0ae9db4e826b2e4c426275e7` (parent 5067baee0c8468d3ee0b5ba3ec36fa19515f0a37), 7 paths: ProfessionalApplicationPage.tsx, new professionalApplicationErrors.ts, en/tr/de/es locales (professionalApplication.errors), professional-application-page-contract.test.mjs. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/professional-application-draft-journey-20261001` (TASK_RECORD.md, pre-change/, before-records/, fixture/, fixture-baseline/, real-journey/, harness-copy/).
- Form-state: confirmed cross-ID defect (unkeyed detail seeded once + stale list) and failed-refresh unmount; same-record refresh/locale keeping unsaved edits = justified non-defect. Fixed with key by id, loadedFor gate, superseded-response guard, keep-record-on-failed-refresh; established validation codes -> localized guidance.
- Real local persistence on run02 (final source, task-owned applicant, drafts only) 38/38 (34 REAL + 4 INTERCEPTED); no submit/cancel RPC. Teardown through Auth Admin on the exact task-owned user (applications cascaded); application snapshots before-setup == after-teardown (0 rows); profile rows 0.
- Ledger: CG-10 stays VALIDATED_LOCAL_COMMIT inside the 012 subgate content_gaps container, owner_task 027, related 006 - ownership link checked, nothing re-pointed. EVIDENCE_INDEX EV-JF027-PAPP-DRAFT-JOURNEY-20261001. evaluate-gates exit 0 valid:true (23/36 unchanged), tests 7/7. Full text: CHATGPT_BRIDGE.txt.
- Open: OPS/submit/approval lifecycle, non-draft real states, Mobile/Platform, device/screen-reader, owner acceptance, window.confirm->Dialog (UIUX-DIALOG), Ops page (025), CG-03, Google Fonts.
- Process: run02 stopped (data preserved, 65450 free); task server/Chrome closed; no background jobs.

---

# HANDOFF - JF-CLOSE-027-UIUX-DIALOG real consumers: validation only, Web f4db7fc unchanged (2026-10-01)

- Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/dialog-consumers-20261001` (CONSUMER_RECORD.md, RESULTS.json 108/108, shots/, probe.mjs, dialog-lib.mjs, dialog-run.mjs, before-records/). No source change, no commit; Web HEAD f4db7fc16398577a0ae9db4e826b2e4c426275e7, tree clean.
- Tested: AttendeesPage, TicketsPage, ReservationsPage, ModulesPage, EventDetailPage dialogs (REAL_CONSUMER 18 / INTERCEPTED_READ 74 / INTERCEPTED_MUTATION 16). run02 has no tickets/reservations so rows were injected into read RPCs; every confirm mutation answered by the browser (0 pre-guard writes). Reused: EventCreatePage discard dialog, shared Modal harness.
- JF-CLOSE-027-UIUX-DIALOG stays VERIFY_PENDING (AT/screen reader, non-Chromium, owner, integrated artifact, persisted confirm acceptance); its pending item for the five consumers is marked DONE in the ledger (consumer_acceptance). evaluate-gates exit 0 valid:true (23/36 unchanged), tests 7/7.
- Next: content family Attendees/Tickets/Reservations hard-coded copy + accessible names (see CHATGPT_BRIDGE.txt). Process: server/Chrome closed, run02 stopped (65450 free, data preserved).

---

# HANDOFF - Participation operations copy + action names: LOCAL commit c9cb162 (2026-10-01)

- Web commit `c9cb162660e2ce0b63f17411267302731403c444` (parent f4db7fc16398577a0ae9db4e826b2e4c426275e7), 10 paths: ReservationsPage/AttendeesPage/TicketsPage, new lib/relativeTime.ts (+test), en/tr/de/es, participation-copy-contract.test.mjs. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/participation-copy-20261001` (TASK_RECORD.md, pre-change/, before-records/, real/RESULTS.json 204/204).
- Fixed (CG-11 VALIDATED_LOCAL_COMMIT, 012 content_gaps container, owner 027): Turkish relative-time defaults in every language (time.* keys never existed), dialog note/party-size literals, Attendees headers + Gift/Purchase, Tickets Check-in, icon-only row actions now named. Dialog policies intentionally not unified. No business operation executed (Cancel only; rows are intercepted READ fixtures; 0 backend writes).
- Checks: vitest 7 + contract 6, node 333/333, vitest 171/11 skipped, tsc 0, one read-only review (no blocking). evaluate-gates exit 0 valid:true (23/36 unchanged), tests 7/7.
- Next: ticket/attendee status labels (valid, gift_reserved, requested) + raw backend error text in Reservations/Attendees mutation feedback. Process: server/Chrome closed, run02 stopped (65450 free, data preserved).

---

# HANDOFF - Participation statuses + operation errors: LOCAL commit 3cda84c (2026-10-01)

- Web commit `3cda84c` (parent c9cb162660e2ce0b63f17411267302731403c444), 10 paths: three pages, new lib/participationStatus.ts (+test), en/tr/de/es, participation-copy-contract.test.mjs. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/participation-status-errors-20261001` (TASK_RECORD.md mapping, pre-change/, real/RESULTS.json 562/562, FINAL_SOURCE_HASHES.txt).
- Fixed (CG-12, 012 content_gaps container, owner 027): labels for valid/gift_reserved/requested(+unknown fallback), raw error text gone, Tickets failures no longer silent, rejected / result-unknown / saved-but-refresh-failed kept distinct, inherited-name status no longer blanks the page, unrecognised Source shows 'Other'.
- Open contract questions: tickets 'requested' meaning; reservation 'active' meaning; undo failure unclassifiable (api.ts). Open defect (unchanged by design): Tickets chip counts vs strict filters; same inherited-key pattern in SemiPro/Venue reservations pages. Not done: real transactions, screen-reader, owner acceptance.
- Process: run02 stopped (data preserved), task server closed. A broad 'taskkill chrome.exe' once also closed the user's own Chrome windows (my mistake; task Chrome used a private profile).

- FINALIZE (2026-10-01): full commit 3cda84ce4ffd70c5d9384f450f8af5a7b3fad92f. Monitors: all earlier task-owned monitors ended/expired; no matching task-owned process or listener found; run02 containers exited (rest reported Exited 255 at stop - not investigated); no watcher re-armed.
- INCIDENTS (kept): (a) a broad 'taskkill chrome.exe' also closed the owner's own Chrome windows; (b) the untracked worktree CHATGPT_BRIDGE.txt was overwritten (cp of the plan-root packet-020 bridge) without a before-copy - its prior content is UNVERIFIED (last preserved reference: scanner-page-copy-20261001/WORKTREE_CHATGPT_BRIDGE_EXPORT_015.txt, the packet-015 orphan export); plan-root CHATGPT_BRIDGE.txt remains the single authority, the worktree file is untracked and in no commit. Not overwritten again.
- Bridge duplicate check: the saved plan-root bridge has one BEGIN/END block; the duplicated old/new fields existed only in the pasted terminal output. Before-copies: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/participation-status-errors-20261001/before-records-finalize.
- Open questions reclassified by source read (see CG-12): requested + reservation active = EXISTING_RULE_RESOLVED; undo error loss = TECHNICAL_INFORMATION_LOSS; no genuine product decision outstanding.

---

# HANDOFF - Undo check-in error classification: LOCAL commit 044e08b (2026-10-01)

- Web commit `044e08bf46e8dffa298ab58a71ff554783a59e36` (parent 3cda84ce4ffd70c5d9384f450f8af5a7b3fad92f), 8 paths: api.ts, hooks.ts, participationStatus.ts (+test), TicketsPage.tsx, new undo-checkin-error-chain.test.ts, undo-checkin-web-parity.test.mjs and participation-copy-contract.test.mjs (two assertions updated to the new Tickets error state). No locale, RPC, Platform or Mobile change. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/undo-error-classification-20261001` (pre-change-hashes, baseline-vitest 10 failing, final vitest/node/tsc, browser-final 151/151, harness/, FINAL_SOURCE_HASHES, before-records).
- Mapping (undo_checkin_ticket_v3, 20260917120011:212-228): exact message + SQLSTATE P0001 -> adapter code -> hook Error(code) -> participation kind: AUTH_REQUIRED=session; UNAUTHORIZED=permission; EVENT_NOT_FOUND/EVENT_DELETED/TICKET_NOT_FOUND=notFound; NOT_SCANNED and INVALID_TICKET_STATUS_<lowercase status>=stateChanged. Thrown or code-less fetch failure = UNDO_CHECKIN_TRANSPORT_FAILED = uncertain; anything else = UNDO_CHECKIN_FAILED = generic.
- Browser check is STUBBED-backend (loopback synthetic queue, Auth/HostAccess stubs, Undo RPC outcomes scripted via CDP Fetch interception installed before activation; 0 Undo requests reached the backend). run02 was not needed or started. Not done: real undo/check-in, screen-reader, owner acceptance. Untracked harness dashboard/test-harness/undo-feedback-chain is not in the commit.
- Process: task Chrome closed via its handle, task vite/loopback server stopped; worktree CHATGPT_BRIDGE.txt untouched.

---

# HANDOFF - Tickets filter count/membership: LOCAL commit 65327ea (2026-10-01)

- Web commit `65327eaf535113c8ea3da6bc71822853a6729f97` (parent 044e08b), 3 paths: dashboard/src/pages/TicketsPage.tsx, dashboard/src/lib/ticketStatus.ts (ticketMatchesFilter), dashboard/src/lib/ticketStatus.test.ts (new). Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/ticket-filter-membership-20261001` (TASK_RECORD.md, before/, browser-final/ 140/140, final-hashes.txt).
- Contract: counts = loaded queue (one RPC call, limit 200, no server total, before search); chip count and rows use one predicate; approved = approved|valid|active, checked_in = checked_in|used, pending/rejected raw; requested/unknown/null only under All; actions unchanged.
- Boundary (unchanged): >200 tickets are not all loaded; no exact event total exists in the data contract.
- Fixture rows were SYNTHETIC loopback READ responses; no real ticket data or mutation. Untracked ticket-filter-membership harness is not committed.
- Open: inherited-key pattern in SemiProReservationsPage/VenueReservationsPage. Whole 027 and release stay open.
- Process: task Chrome/vite/loopback closed via retained handles; an accidental interactive `python -` hang was stopped via its task handle. No Monitor.

---

# HANDOFF - Reservation status lookups: LOCAL commit 6c613fe (2026-10-01)

- Web commit `6c613fee54bf3786aca56f379bffca6d3cc4e61d` (parent 65327ea), 4 paths: SemiProReservationsPage.tsx, VenueReservationsPage.tsx, new lib/reservationStatusPresentation.ts (+test). Both recorded pages CONFIRMED and fixed (inherited-key variant lookup -> unstyled badge); labels/action gate were already safe. Semi-Pro rejected now localized; venue pending/rejected read as neutral unknown (not venue states).
- Evidence C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/reservation-status-lookup-20261001 (FIXTURE-BASED: baseline 43/64 -> final 64/64; vitest 222, tsc 0; one review, 1 finding fixed). Untracked fixture test-harness/reservation-status-lookup not committed.
- Open (next content family): reservations.* keys exist in no locale -> both pages render Turkish defaults and a raw guestCount placeholder header in en/de/es. Whole 027, release stay open.
- Unrelated: node test analytics-r4-cross-surface-contract needs JOINFOLK_PLATFORM_RELEASE_ROOT (not set here).
- Process: task Chrome/vite/loopback closed via retained handles by the runner; none left.

---

# HANDOFF - Reservation pages system copy: LOCAL commit f838af9 (2026-10-01)

- Web commit `f838af98285b0b9ddec5b70b0f93f15174b9770d` (parent 6c613fee54bf3786aca56f379bffca6d3cc4e61d), 9 paths: SemiProReservationsPage, VenueReservationsPage, lib/reservationStatusPresentation.ts (+test), new reservation-pages-copy-contract.test.mjs, en/tr/de/es. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/reservation-copy-20261001` (TASK_RECORD.md, pre-change/ + hashes, final-hashes.txt, real/RESULTS.json 577/577, run-copy.mjs, before-records/). Fixture under dashboard/test-harness/reservation-status-lookup stays untracked.
- Fixed (existing CG-12 record, 012 content_gaps container, owner 027): the two pages' reservations.*/semi_pro_reservations.* keys existed in no locale (Turkish/English inline defaults everywhere); now en/tr/de/es, shared status/actions keys reused, per-family label tables (venue = approved/checked_in/canceled, unknown stays neutral), plural count, no raw backend text, icon actions named. Behavior unchanged.
- Checks: tsc 0, node 343/343, vitest 224/11 skipped, contract 6 + helper 7, real-page fixture 577/577 + status-lookup 64/64, one review no blocking.
- Open (observed): api.ts Turkish "Etkinlik" fallback for untitled events + SemiProOverviewPage hard-coded "İşletme"/"Etkinlik" badges. Whole 027, reservation operations, accessibility and release stay open.
- Process: fixture servers/Chrome closed (private profile), run02 not touched. CHATGPT_BRIDGE (plan root) is the single authority; worktree CHATGPT_BRIDGE.txt untouched.

---

# HANDOFF - SemiPro Overview entity labels + untitled Event: LOCAL commit 4a55c14 (2026-10-01)

- Web commit `4a55c14e83f1858a885b41d75500c157433cf871` (parent f838af98285b0b9ddec5b70b0f93f15174b9770d), 8 paths: api.ts, SemiProOverviewPage, SemiProReservationsPage, new semipro-overview-entity-labels.test.tsx, en/tr/de/es (events.untitledEvent). Record: CG-12 (027). Evidence `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-027/semipro-overview-labels-20261001`.
- Boundary: api.ts no longer embeds display copy; `ReservationSummaryItem.source_name: string | null` (authored title exact; blank/null = null). Only readers: SemiProOverviewPage + SemiProReservationsPage legacy Event card -> `t("events.untitledEvent")`. Badges reuse nav.business / events.event. Routes/counts/sorting/authority unchanged.
- Checks: tsc 0; focused vitest 9; full vitest 233/11 skipped; node 331 + 1 env-dependent (analytics-r4 needs JOINFOLK_PLATFORM_RELEASE_ROOT, unset); loopback real-page fixture final 99/99, preserved-baseline 71/99 (28 reproduce); one review no findings. SYNTHETIC READ rows; fixture harness untracked.
- Next (not started): CG-03 / JF-CLOSE-020 public Event projection owner decision (OPEN, class D). Whole 027, reservation operations, accessibility, release stay open. Reservation pages' single generic mutation-error message remains an observed item.
- Process: task Chrome/vite/loopback closed by runner; no Monitor; run02 untouched.

---

# HANDOFF - CG-03 / JF-CLOSE-020 approved public Event fields: LOCAL commits (2026-10-01)

- Owner decision (exact): APPROVED PUBLIC FIELDS ends_at, event_type; BOUNDARY (original wording; superseded 2026-10-01 by the approved audience contract recorded in the section below) existing public + published gate only; NOT APPROVED Sessions, attendance/participant data, custom fields, authenticated modules, private/unpublished data. DECISIONS.md CG-03-PUBLIC-EVENT-FIELDS-01.
- Platform `e01077dd66e47a5cbb418ec5deb09c6527f4d281` (parent edb783e47806a2b18828c9b8108ff0ab41314a8f): migration 20261001120000_public_event_share_metadata_v1.sql (get_event_share accessible branch +ends_at,+event_type; rest byte-identical to Baseline V3) + contract test. Web `6232272bf626faac65b1bb1c022216038b0fde8c` (parent 4a55c14e83f1858a885b41d75500c157433cf871): EventSharePage, eventShareContract (+tests), eventShare.endsAt en/tr/de/es.
- Evidence `C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/public-event-fields-20261001` (SYNTHETIC): run02 RPC before/after, built-app browser final 129/129 vs baseline 105/105, 4 languages x 1280/390; tsc 0, node 11, platform 5, vitest 233/11 skipped.
- Open: Sessions/custom fields/tier-safe handoff and rest of JF-CLOSE-020; production apply NOT done (migration applied only to disposable run02, rollback file in evidence); authorized non-public viewer also receives the two keys (owner note); migration-root convention (supabase/migrations vs forward root named in replay manifest); live language switch not browser-tested.
- Process: run02 verified, started and stopped per RUNBOOK (data preserved); task fixtures deleted by exact ID; runner Chrome/preview closed by handle; no Monitor; worktree CHATGPT_BRIDGE.txt untouched.

# HANDOFF - CG-03 audience wording + migration governance reconciliation: Platform LOCAL commit (2026-10-01)

- AUDIENCE (owner-approved wording 2026-10-01): get_event_share may expose ends_at and event_type to the SAME audience already authorized by the existing get_event_share visibility contract: (1) any viewer for a public + published Event (anonymous included); or (2) an authenticated viewer already authorized for that Event by can_view_event_for_user_v1. This does NOT widen who may see Event data (authorized authenticated non-public viewing is pre-existing: 20260429_access_integration_phase4.sql). Private/unpublished/unauthorized callers keep the generic 'Private Event' answer with no new key. Not exposed or broadened: Sessions; attendance/participant data; custom fields; authenticated modules; Event data to viewers who fail the existing visibility contract.
- Migration authority (owner decision 2 2026-10-01, Platform local commit da631f7de6bbfdc07922dda305b1763889c357c5, parent e01077dd66e47a5cbb418ec5deb09c6527f4d281): PLATFORM_ROOT/supabase/migrations is the active executable migration history (strictly post-cutover files; 46 incl. 20260917120028 -> 20261001120000); migrations-forward/post-r2 is INACTIVE_RESERVED_EMPTY; bound by tools/database-baseline/post-r2-platform-migration-authority-v1.json + Test-PostR2PlatformMigrationAuthorityV1.ps1 (static PASS 404). No migration moved/copied/edited.
- Changed (Platform, 7 paths): supabase/migrations/README.md, supabase/migrations-forward/post-r2/README.md, supabase/baseline/post-r2/README.md, supabase/applied-history/README.md, tools/database-baseline/POST_R2_DATABASE_REPLAY_GOVERNANCE.md, + new post-r2-platform-migration-authority-v1.json and Test-PostR2PlatformMigrationAuthorityV1.ps1. Frozen hash-bound manifest/closure/handoff/closure-validator and all migration SQL untouched.
- Pre-existing, not introduced: Test-PostR2DatabaseReplayClosureGovernanceV1.ps1 fails in this worktree at 'source validator SHA256' (CRLF working copy of Test-PostR2CanonicalReplaySource.ps1 vs LF-pinned hash; git blob hash matches); frozen source validator PASS 979. Observation: docs/PRODUCTION_MIGRATION_AUTHORITY.json (unmodified) lists a superseded local-only range that literally spans 20260905090000, a deliberately committed file kept in the active root.
- CG-03 state: INTEGRATION_READY_LOCAL (not production-applied, not production-accepted). SEPARATE REAL_GUARD_GAP (preserved, not fixed here): subgate 020-PUBLIC-DEFINITION-PROJECTION, owner JF-CLOSE-020, findings F-010/F-020, UX_CONTRACT.md:134 - get_public_event_custom_fields_v1 (20260902210000_event_definition_system_v1.sql:236-244; Mobile caller) has field-level filtering (active, public_display, visibility='public', e.status IN published/live) but no Event-audience guard. Next implementation task after governance closure.
- Process: static validators only; no run02, DB, production, browser or Monitor.

# HANDOFF - JF-CLOSE-020 public custom-fields Event-audience guard: Platform LOCAL commit (2026-10-02)

- GUARD CLOSED LOCALLY (VALIDATED_LOCAL_COMMIT, not production-deployed): owner-approved Event-audience guard for get_public_event_custom_fields_v1 (subgate 020-PUBLIC-DEFINITION-PROJECTION, findings F-010/F-020, UX_CONTRACT.md:134). Platform local commit 126dbc4473d80c915f18c339f6fb3bf2e238a159 (parent da631f7de6bbfdc07922dda305b1763889c357c5), forward migration supabase/migrations/20261002120000_public_custom_fields_event_audience_guard_v1.sql adds only (e.visibility='public' AND e.event_state IN ('published','live','ended')) OR can_view_event_for_user_v1(e.id, auth.uid()) ahead of the unchanged field-level filters; same audience as get_event_share; failing callers get the existing neutral '[]'. Signature/owner/ACL/shape/order unchanged; Mobile unchanged (empty array hides the card). Separate contract from CG-03 field disclosure.
- Baseline defect (LOCAL_RPC_RUNTIME run02, SYNTHETIC fixtures 5d0e0000-...): before the migration anon on a private (invite_only, published) Event and an unauthorized authenticated user each received the public-flagged field definition (1 row); anon/unauthorized on a draft Event already got 0 rows (field filter e.status). After: 0 rows for both; legitimate cases unchanged byte-for-byte (anon/auth public published 2 rows ordered by sort_order; authorized owner via host_id and outsider via accepted share group on the private Event 1 row; other Event isolated; host-only/public_display=false/inactive/no-value fields excluded). Function owner/ACL/secdef/search_path unchanged; table grants, RLS, policies, helper, get_event_share hashes identical before/after.
- Tests: Platform contract 6 new + related 20 = 26/26; authority validator PASS 410; frozen source validator PASS 979. One independent read-only review: no blocking (notes: soft-deleted public events keep parity with get_event_share; ordering assertion strengthened). Mobile read-only (empty array hides PublicCustomFieldsCard).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/custom-fields-audience-guard-20261002 (runner.mjs, runtime-baseline.json, runtime-final.json, rollback SQL, pre-change-hashes.txt, TASK_RECORD.md). Migration applied only to disposable run02 (no ledger row, same as 20261001120000; ledger stays 46|20260917120028); fixtures deleted by exact ID (events back to 3); run02 stopped, data preserved. Production NOT touched.
- Open residuals (separate, production-integration/governance, not changed here): CRLF-sensitive Test-PostR2DatabaseReplayClosureGovernanceV1.ps1 hash mismatch; docs/PRODUCTION_MIGRATION_AUTHORITY.json superseded-range wording vs 20260905090000; soft-deleted public Event parity note (get_event_share and this guard share the public branch; deleted_at checked only in helper); production apply of 20261001120000 and 20261002120000.

# HANDOFF - trashed-Event public projection repair: Platform LOCAL commit (2026-10-03)

- TRASHED-EVENT PUBLIC PROJECTION REPAIR (VALIDATED_LOCAL_COMMIT, not production-deployed): Platform local commit 222938cc58650d43c486fe4c230fff1538417a00 (parent 126dbc4473d80c915f18c339f6fb3bf2e238a159), forward migration supabase/migrations/20261003120000_hide_trashed_events_from_public_projections_v1.sql. Lifecycle rule (source-backed, NO new owner decision): events.deleted_at IS NOT NULL = trashed draft (trash_draft_event/restore_draft_event/cleanup_trashed_drafts_v1), not archive and not user-visible content; can_view_event_for_user_v1 already rejects it. get_event_share now returns neutral EVENT_NOT_FOUND and get_public_event_custom_fields_v1 returns '[]' for deleted Events; everything else (signatures, owners, ACLs, shapes, ends_at/event_type, authorized helper branch, field filters) unchanged. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/trashed-event-public-projections-20261003/TASK_RECORD.md (SYNTHETIC_LOCAL_RUN02).
- Baseline defect (SYNTHETIC_LOCAL_RUN02, fixtures 5d0f0000-...): trashed public published and public live Events returned full get_event_share data and the eligible custom field (anon, unrelated auth, Host-authorized owner); trashed private Events returned the generic 'Private Event' (id/starts_at exposure). After: all trashed cases get_event_share -> {error:EVENT_NOT_FOUND}, custom fields -> []; controls byte-identical to baseline (public published payload incl. ends_at/event_type, eligible field, authorized owner/share-group private Event, unauthorized private -> 'Private Event'); host-only field still excluded. Function owner/ACL/secdef/search_path, table grants, RLS, policies, helper, trash/restore/cleanup definitions and ledger unchanged (hash-compared).
- Checks: contract 7 new + related = 33/33; authority validator PASS 416 (48 executable); frozen source validator PASS 979; one independent review no blocking. Migration applied to run02 only (no ledger row; ledger 46|20260917120028); fixtures deleted by exact ID (events 3); run02 stopped, data preserved. Production NOT touched.
- RELATED_WRITER_GAP (SOURCE_CONFIRMED / IMPLEMENTATION_PENDING, not fixed here): publish_event_with_groups_and_snapshot_v2 (20260917120015:68-150) checks only status='draft' + can_manage_event_row_v1 and never inspects/clears deleted_at, so a trashed draft can be published; cleanup_trashed_drafts_v1 deletes only status='draft', so such an Event is never purged. trash_draft_event/restore_draft_event are EXECUTE-granted to authenticated (baseline :28848-28850, :28967-28969); no Mobile/Web caller found, so the path is reachable by direct RPC by the Event's own Host/Manager (draft they control). Public projections now hide the result, but the writer path remains.
- RLS_OBSERVATION (SOURCE_CONFIRMED, UNRESOLVED_SCOPE, not changed): events_select_policy_v5 (baseline :27042; 20260917120013 ALTER POLICY) TO authenticated has no deleted_at predicate: public published rows (and host/manager rows) are selectable by authenticated clients even if trashed. No supported-surface disclosure shown (Mobile entry guard reads the row then denies on deleted_at, event-lifecycle.ts:172-195; Web list filters !deleted_at); independent exposure not proven.
- Other residuals unchanged: CRLF closure-validator hash mismatch; PRODUCTION_MIGRATION_AUTHORITY.json wording; production apply of 20261001120000, 20261002120000, 20261003120000.

# HANDOFF - trashed-draft publish-writer lifecycle repair: Platform LOCAL commit (2026-10-04)

- PUBLISH-WRITER LIFECYCLE REPAIR (VALIDATED_LOCAL_COMMIT, not production-deployed): Platform local commit 34e75be414292a151ef8d8b295c6b56299729155 (parent 222938cc58650d43c486fe4c230fff1538417a00), forward migration supabase/migrations/20261004120000_reject_publishing_trashed_draft_events_v1.sql (sha256 prefix 46C18B56). AFFECTED_WRITER x3 (all client-reachable, none checked deleted_at; each now raises EVENT_DELETED after the authority check and before any transition/side effect; never clears deleted_at, not an implicit restore): publish_event_with_groups_and_snapshot_v2 (Mobile/Web path), publish_event_with_groups_and_snapshot (legacy v1, anon/authenticated EXECUTE), publish_event(uuid,text) (legacy, PUBLIC EXECUTE). ALREADY_SAFE: transition_event_status_v2 (all actions need a published/live/ended source; trashed draft gets INVALID_TRANSITION, no change; a guard would trap pre-existing trashed non-draft rows). NOT_RELEVANT: publish_event_with_groups (raises DEPRECATED), service_role-only *_unsafe variants, control_*/revert_live_to_published/set_event_visibility/save_event_definition_v1 (reviewer-verified they cannot move a trashed draft out of draft). Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/trashed-draft-publish-writers-20261004/TASK_RECORD.md (SYNTHETIC_LOCAL_RUN02).
- Baseline defect (SYNTHETIC_LOCAL_RUN02, fixtures 5d100000-..., owner JWT via PostgREST, trashed through the real trash_draft_event RPC): trashed drafts were PUBLISHED by v2 (status+event_state published, deleted_at kept, event_share_groups row created), v1 snapshot and legacy publish_event (status published). transition_event_status_v2 on a trashed draft: INVALID_TRANSITION for unpublish/start/end/archive, no change. After: all three publish writers -> EVENT_DELETED, status/deleted_at unchanged, zero child rows/notifications created. Normal draft publish (v2/v1/legacy), invalid transition on a normal draft, published->live, restore, restored draft -> publish: results and states identical to baseline. Owner/ACL/secdef/search_path unchanged for all 12 related functions, table grants/RLS/policies/ledger identical (hash-compared).
- Checks: new contract 7 + related 33 = 40; authority validator PASS 422 (49 executable); frozen source validator PASS 979; one independent review no blocking. Migration applied to run02 only (no ledger row); fixtures deleted by exact ID (events 3); run02 stopped. Production NOT touched.
- RLS_OBSERVATION (SOURCE_CONFIRMED; classification SUPPORTED_SURFACES_ALREADY_CONTAIN_IT_BUT_PLATFORM_POLICY_GAP; not changed): events_select_policy_v5 (baseline :27042; last ALTER POLICY in 20260917120013, no later redefinition) TO authenticated has no deleted_at predicate. With the writers closed, new trashed rows cannot become published/live/ended through supported RPCs, so non-host direct reads of trashed rows can only hit pre-existing/legacy data (production existence unknown, not queried); host/manager read of their own trashed drafts is intentional. Sibling pre-existing observation (reviewer, not fixed): authenticated has table UPDATE on events with RLS host_id = auth.uid() (events_host_update, baseline :27038/:27464), so an owner can bypass RPC lifecycle guards by direct UPDATE (status/deleted_at); a BEFORE UPDATE trigger would be the complete invariant. Residual race (not fixed): trash_draft_event and v1/legacy publishers take no advisory lock and final UPDATEs do not filter deleted_at.
- Other residuals unchanged: CRLF closure-validator hash mismatch; PRODUCTION_MIGRATION_AUTHORITY.json wording; production apply of 20261001120000, 20261002120000, 20261003120000, 20261004120000.
- EVENT LIFECYCLE TABLE-BOUNDARY REPAIR (VALIDATED_LOCAL_COMMIT, not production-deployed): Platform local commit 16e738a8dda367e8568b6029bd7600a6b50a9403 (parent 7c83e0995d15bae1454cc61a611cb0791cf01933), migration 20261006120000_enforce_event_lifecycle_writes_at_table_boundary_v1.sql. run02 PostgREST matrix baseline (status/event_state/deleted_at set+clear/ended_at/archived_at/live_started_at direct PATCH all 200) -> after (all 403 EVENT_LIFECYCLE_WRITE_FORBIDDEN); content/poster/seat_selection_mode/max_tickets_per_buyer edits unchanged; trash/restore/publish/EVENT_DELETED/transition flows identical; catalog diff = new trigger only. Checks: contract 7 + SQL behavior test, supabase/tests 94/97 (2 pre-existing unrelated), authority validator PASS 434/51 exec. One read-only review no blocking. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/EVENT-LIFECYCLE-WRITE-BOUNDARY-20261001.
- Production-pending local migration train (NOT applied anywhere but run02): 20261001120000, 20261002120000, 20261003120000, 20261004120000, 20261005120000, 20261006120000. Production scheduling is a later explicit task.
- Process state: run02 stopped (data preserved, fixtures deleted by exact ID, 0 remaining, temp policies none); no task-owned processes; Web/Mobile untouched.

# HANDOFF — EVENT LIFECYCLE INSERT-BOUNDARY REPAIR (2026-10-01, VALIDATED_LOCAL_COMMIT, not production-deployed)

- Platform local commit 55d282fbcf4db51c6de785ba99f8876d5e5bc87c (parent 16e738a8dda367e8568b6029bd7600a6b50a9403), migration 20261007120000_enforce_event_lifecycle_initial_state_on_direct_inserts_v1.sql. Canonical direct-insert state: status 'draft', event_state NULL or 'draft', deleted_at/ended_at/archived_at/live_started_at NULL; clients insert directly (no creation RPC). run02 baseline 14 bypass rows -> after 0 (all 403); lifecycle RPC/content flows identical; UPDATE guard intact; catalog diff = new trigger+function. Checks: contract 9, SQL behavior test, supabase/tests 104/106 (2 pre-existing unrelated), authority validator PASS 440/52. One read-only review: no blocking (a draft-limit concern is moot: enforce_draft_limit is not in the canonical chain). Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/EVENT-LIFECYCLE-INSERT-BOUNDARY-20261001.
- Production-pending local migration train (NOT applied anywhere but run02): 20261001120000, 20261002120000, 20261003120000, 20261004120000, 20261005120000, 20261006120000, 20261007120000. Production scheduling is a later explicit task.
- Separately recorded, not pulled in: anon grant hardening, checkin_* direct-write questions, CRLF validator issue, PRODUCTION_MIGRATION_AUTHORITY historical wording. Next: public /e/:eventId custom-field presentation and ticket-routing decision package.
- Process state: run02 stopped (data preserved, fixtures deleted by exact ID); no task-owned processes; Web/Mobile untouched.

# HANDOFF - PUBLIC EVENT INFORMATION SURFACE: Web LOCAL commit (2026-10-01)

- Web local commit 3ffe320 (parent 6232272bf626faac65b1bb1c022216038b0fde8c): D1-A Details, D2-A CTA placement, D3 Function reduced to OG metadata injection over the SPA shell. Live probe: old Function HTML owned /e/:id. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/public-event-details-20261001 (TASK_RECORD.md, result.json 122/122, screenshots, run.mjs).
- Checks: details+contract tests 21/21, test:node 347/348 (env-only analytics-r4), vitest 215 pass (1 env-only file), tsc clean, SYNTHETIC browser 122/122; one independent review, 2 findings fixed.
- Open: Pages preview check of context.next()+_redirects before release; ENDED_CUSTOM_FIELDS_NOT_RETURNED (existing Platform contract gap); Mobile boolean/date localization parity; viewer-local time zone label policy; s-maxage window. Untracked task harness dir dashboard/test-harness/public-event-details left uncommitted (like sibling harness dirs).
- Production-pending local migration train (NOT applied): 20261001120000 .. 20261007120000; the Web change depends on 20261001 (ends_at/event_type), 20261002 (custom-field audience guard), 20261003 (trashed hide) before public release.
- Process state: task-owned Chrome/preview/mock closed by the harness; no task processes remain.

# HANDOFF - D3 PAGES PREVIEW VERIFICATION (2026-10-01, no source change, no commit)

- Web HEAD 3ffe320b052281543106638c304975fc230a2325 verified in real Cloudflare Pages runtime (wrangler 4.143.0 from npx cache, workerd). 31/31 PASS: SPA owns /e/:id; Function only injects escaped OG/Twitter/canonical/title for accessible Events; restricted/not_found/RPC error/timeout/malformed/invalid-id/missing-env return the byte-identical SPA shell. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-020/pages-preview-d3-20261001.
- D3 = READY_FOR_PRODUCTION_DEPLOYMENT, NOT deployed; live still old Function until deploy. Platform migrations 20261001120000..20261007120000 still unapplied. Ended custom-field gap and Mobile localization parity remain separate. Not-found 200 vs old 404 and noindex,nofollow recorded, not changed.
- Untracked harness dashboard/test-harness/pages-preview left uncommitted. Process state: wrangler/workerd/Chrome closed by exact PID; dashboard/.wrangler removed.

# HANDOFF — JF-CLOSE-018 Personal/Host projection separation (2026-10-01)
- VALIDATED_LOCAL_COMMIT: Platform 887e7efca704d987fb765285ce3f0329114f7a15 (parent 55d282fb), migration 20261008120000; applied to run02 only (no ledger row); production untouched, nothing pushed. Contract tests 8/8 (incl. live SQL on run02), authority validator PASS (446 tests, 53 executable), plan evaluator valid. One read-only review: APPROVE, non-blocking notes only (postcondition does not assert system_managed/host_id clauses; legacy 'personal'-default Host rows depend on earlier backfill; ordering checked with 2 events).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-018/personal-event-separation-20261001 (matrix-baseline/after, matrix.diff, catalog hashes, behavior-test.out). All fixtures rolled back.
- Process: run02 db started for this task and STOPPED again (data preserved); no other process. Web/Mobile untouched. Next: JF-CLOSE-018 WEB PERSONAL PUBLIC SURFACE POLISH (incl. is_organizer-gated SSR fallback events).

# HANDOFF — JF-CLOSE-018 Web Personal public surface (2026-10-01)
- Web local commit fd8785f926e5ffb9b09882c60be23970e1d12683 (parent 3ffe320). Platform 887e7ef = VALIDATED_LOCAL_COMMIT; Web = local synthetic acceptance; production NOT deployed. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-018/web-personal-surface-20261001/summary.txt
- Checks: npm test 58/58, tsc, build, browser matrix 390/desktop. CHECKLIST.json/EVIDENCE_INDEX.json not edited (status JF-CLOSE-018 left for owner gate evaluation).
- Process: task-owned node server + Chrome tab + dist-accept removed by exact PID/path; none remain. Untracked test-harness dirs untouched.

# HANDOFF — JF-CLOSE-018 LOCAL_SURFACE_ACCEPTED (2026-10-01)
- Platform 887e7efca704d987fb765285ce3f0329114f7a15 = VALIDATED_LOCAL_COMMIT; Web fd8785f926e5ffb9b09882c60be23970e1d12683 = LOCAL_IMPLEMENTED_AND_VERIFIED. D2 APPROVED_B, D3 APPROVED_A, D4 APPROVED_B. Source unchanged in this task; no commit.
- Real Pages runtime (wrangler 4.143.0/workerd, synthetic RPC): context.params.handle = RAW percent-encoded segment; route decodes exactly once. /u/alice 200 (RPC "alice"); /u/Alice, /u/@alice, /u/%40alice, /u/%20alice%20 -> 301 /u/alice, no RPC; /u/%2540alice, /u/@@alice, /u/%40%40alice, %2F, %5C, %00, malformed %, %252F -> 404 noindex,nofollow, no RPC. RPC never receives a leading "@". No double-decoding defect.
- Smoke: Personal robots noindex,follow; unavailable neutral 404 noindex,nofollow; Personal Event rendered without is_organizer; Host/tier/role absent; deep link joinfolk://social/user-profile?userId=<uuid>&routingMode=personal. Native handoff SOURCE_VERIFIED / DEVICE_NOT_RUN.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-018/pages-preview-20261001 (result.json, requests.jsonl, run.mjs, instrumented-u-handle.js, before-records). CHECKLIST: JF-CLOSE-018 OPEN->IN_PROGRESS (counts open 22, in_progress 8, required_open 21), local_surface_classification LOCAL_SURFACE_ACCEPTED; evaluator valid, tests 7/7.
- STILL OPEN (not claimed): real-device deep link, AT/screen-reader, production deployment, Platform migration train, Host CTA/localization, DB handle format/case residual, deeper Mobile social-profile parity, future Host-affiliation opt-in, stale dashboard PersonalPublicProfilePage cleanup. NOT production-deployed/accessibility-accepted/Mobile-device-accepted/release-complete.
- Process: wrangler/workerd/mock closed by exact PID; web/ worktree untouched. Next: JF-CLOSE-019 (deps JF-CLOSE-016/017/018).

# HANDOFF — JF-CLOSE-019A LOCAL_WEB_PRESENTATION_ACCEPTED (2026-10-02)
- Web local commit 7c573caeaa860e7d84a9349ed292db9c8ac4fa3c (parent fd8785f). No Platform/Mobile change. 019 = IN_PROGRESS (counts open 21, in_progress 9, required_open 20). Not deployed.
- Done: Business/Venue visitor copy en/tr/de/es (web/src/lib/publicBusinessCopy.ts shared by SSR+SPA); removed dead joinfolk://organizers CTA, public workspace CTA, Venue Dashboard, reservation/availability claims; offerings informational; Venue CSS (single column <=560px, wrap, focus-visible); malformed Venue payload = error; stale canonical/og/description cleared; Business no owner @handle; html lang follows locale; Host/Venue responses private+Vary.
- Discovery: Pages 308s ASSETS /index.html -> SSR functions served script-less shell (also affected /u). Fixed by requesting "/".
- Checks: npm test 81/81, tsc, build; real Pages + Chrome 36/36 (evidence C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-019/pages-acceptance-019a-20261002/); one independent review, findings fixed.
- OPEN: 019B Platform (Semi-Pro public Host; Host->Venue list; Venue->Host identity); Event-less reservation (016); AT/device; production deploy + migration train; Mobile organizers route does not exist (CTA removed rather than invented); EventSharePage has no Host/Venue back-links (no cross-link behavior touched).
- Next: JF-CLOSE-019B bounded Platform projection.

# HANDOFF — JF-CLOSE-019B Platform public Host/Venue projections (2026-10-02)
- VALIDATED_LOCAL_COMMIT: Platform 6da4d760ee8258d86c26c010460e34f8baa36de6 (parent 887e7efca704d987fb765285ce3f0329114f7a15); migration 20261009120000 applied to run02 only (no ledger row); production untouched, nothing pushed. Web 7c573caeaa860e7d84a9349ed292db9c8ac4fa3c / Mobile unchanged.
- Proven canonical key venues.host_id -> hosts.id. Baseline gaps proven first (Semi-Pro Host unavailable; Pro Host without venues key; Venue without host key). After: run02 matrix 33/33 (A-P incl. same-owner multi-Host isolation), SQL behavior test PASS, contract tests 27/27, authority validator PASS (452 tests, 54 executable), plan evaluator valid; one independent review: no blocking findings.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-019/platform-projection-019b-20261002 (matrix-baseline/after, verify.mjs/result, behavior-test.out, cat_before/after, before-records). Fixtures rolled back; 0 residue; run02 db started for this task and STOPPED (data preserved).
- Production-pending Platform train (local, NOT applied): 20261001120000 public_event_share_metadata, 20261002120000 public_custom_fields_event_audience_guard, 20261003120000 hide_trashed_events_from_public_projections, 20261004120000 reject_publishing_trashed_draft_events, 20261005120000 hide_trashed_events_from_direct_public_reads, 20261006120000 enforce_event_lifecycle_writes_at_table_boundary, 20261007120000 enforce_event_lifecycle_initial_state_on_direct_inserts, 20261008120000 separate_personal_public_events_from_host_identity (JF-CLOSE-018), 20261009120000 expose_public_host_venue_relationships (019B). Earlier production state per docs/PRODUCTION_MIGRATION_AUTHORITY.json was not re-verified here.
- Open: 019C Web Host<->Venue rendering; Event-less reservation (016); Host venue cards unbounded; AT/device; production apply+deploy.

# HANDOFF — JF-CLOSE-019C LOCAL_WEB_BINDING_ACCEPTED (2026-10-02)
- Web local commit a2ca97b22320b14d87fe69104e87b1bffd1b527c (parent 7c573caeaa860e7d84a9349ed292db9c8ac4fa3c). Platform 6da4d760 / Mobile fdbe6885 unchanged. Not deployed/pushed.
- Done: Business page Venues section (cards -> /venue/<id>, before Events, omitted when none); Venue page Business block (-> /organizers/<hosts.id>, only for canonical host object); shared normalizers used by SPA+SSR; en/tr/de/es copy; old payloads (no venues/host keys) render as 019A; no Personal link/handle/tier/booking claims; SEO unchanged.
- Checks: npm test 97/97, tsc, build; real Pages+Chrome 66/66 (evidence C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-019/pages-acceptance-019c-20261002/); screenshots inspected; one independent review: no blocking findings.
- Public read-only Host/Venue surface = LOCAL_PUBLIC_READ_ONLY_SURFACE_ACCEPTED (019A+019B+019C). JF-CLOSE-019 stays IN_PROGRESS: Event-less reservation depends on 016 (016 needs 002 owner decisions + 013).
- Production pending: Platform train 20261001..20261009120000 not applied; Web not deployed; new relationships appear only after 20261009120000.
- Open: AT/device; Host venue card list unbounded (Platform has no LIMIT).
- Next: JF-CLOSE-013.

# HANDOFF - JF-CLOSE-013-C1 SESSION_REQUIRED order authority: LOCAL commits (2026-10-02)
- VALIDATED_LOCAL_COMMIT: Platform a189d2c4026fe0773618ee1da45394c0bf65ade4 (parent 6da4d760ee8258d86c26c010460e34f8baa36de6), migration 20261010120000_require_session_and_native_ticket_commerce_for_orders_v1.sql applied to run02 only (no ledger row); Mobile fea31a37270e8f9c58fbe7541ff05dfd025d7e8c (parent fdbe6885814f07b7ebcbdd1c3116ec30f8483bf8); Web a2ca97b2 unchanged. Not merged/pushed/deployed; production untouched.
- G1 CONFIRMED+FIXED: Event with >=1 Session + NULL session -> SESSION_REQUIRED before any order write (0 side effects); zero-Session Events unchanged; foreign Session -> existing SESSION_NOT_AVAILABLE; SALES_CLOSED/SOLD_OUT unchanged (still owned by _assert_event_session_purchase_v2). G2 CONFIRMED+FIXED: the whole order chain had no commerce-mode/native-commerce check (baseline accepted reservation_only, none-mode, downgraded semi_pro Host); now COMMERCE_MODE_MISMATCH / EVENT_NATIVE_COMMERCE_REQUIRES_PRO_HOST via _event_native_commerce_allowed_v1. Mode is read inline (absent keys = false) because _event_commerce_mode_v1 returns 'none' for {"ticketSales":true} alone (OG-1, helper NOT changed).
- Runtime: baseline 11 cases (G1/G2 reproduced) -> final as specified; last-slot concurrency: exactly one success, loser waited 3.02s on the event lock then SESSION_SOLD_OUT; SQL behavior test PASS (fails on the old wrapper); Platform contract 25/25 incl. neighbour, authority validator PASS (55 executable); Mobile contract 15/15 + tsc 0; one independent review, no P0/P1. Two pre-existing unrelated Platform test failures (missing historical file; missing env var) unchanged.
- Mobile: SESSION_REQUIRED -> localized alert (en/tr/de/es) -> router.replace to the EXISTING session-picker (id + defaultMode); no auto-select, no retry, not sold-out. Entry points without sessionId: my-gifts, gift-ticket shim, deep links; Event Detail already routes via hasSessions.
- Production-pending Platform train (local, NOT applied): 20261001120000 .. 20261009120000 (see earlier entries) + 20261010120000 require_session_and_native_ticket_commerce_for_orders. Production scheduling is a later explicit task.
- Open: OG-1 mode helper NULL propagation (shared by request_ticket_v2/create_reservation_v2); OG-2 no Mobile mapping for the two G2 codes; OG-3 seat-picker deep link without SESSION_REQUIRED handling; OG-4 pending_payment orders do not reserve Session capacity (source-read, untested, payment disabled); G3/G4 reservation P1 (D-013-RES-SESSION = RECOMMENDED_A, not adopted). JF-CLOSE-013 stays OPEN (C2/C3/D02-WINDOW NOT_RUN); C1 = VERIFY_PENDING / VALIDATED_LOCAL_COMMIT.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-013/c1-session-required-20261002 (TASK_RECORD.md, scripts/, outputs/). run02 STOPPED, data preserved.
- Next: JF-CLOSE-013-D02-WINDOW (exact 013 dependency for Event-less Venue reservations in 016). Not G3/G4.

# HANDOFF - D-013-WINDOW-TIMEZONE APPROVED_A (2026-10-02)
- Owner approved Option A: Venue-owned IANA timezone; Venue-local wall-clock windows; server-derived instants; TIMEZONE_REQUIRED fail-closed for existing tz-less Venues; cross-midnight closes<opens = next local day, equal = invalid; DST gap not offered/rejected, overlap = distinct instants retained; past slots rejected by server instant; no inference, no auto data migration. Recorded in DECISIONS.md and CHECKLIST (013-D02-WINDOW.owner_decision).
- No source/DB change; D02-WINDOW still NOT_RUN. Known defects to fix inside the D02 packet: time+interval wrap (infinite availability loop / invalid slot_ends_at), no past/horizon check, arrival without window validation, replace_venue_service_windows_v1 drops offering_id; client UTC-date helpers (Mobile index.tsx:113, host-panel.tsx:113,125-129, my-reservations.unified.ts:183; Web hooks.ts:651-657, api.ts:1772,1912-1915, reservation pages) follow later.
- Next: one bounded D02 Platform packet. JF-CLOSE-016 stays blocked.

# HANDOFF - JF-CLOSE-013-D02A VALIDATED_LOCAL_COMMIT (2026-10-02)
- Platform f72e146be3dad238237664ce703e8d1d292db67c: venues.timezone (nullable, CHECK-validated IANA), cross-midnight windows (equal invalid), bounded DST-aware generator, reservation slot_start/end_instant + slot_timezone, get_venue_availability_v3 / create_venue_reservation_v3 (v1/v2 legacy wrappers, additive), set_host_venue_timezone_v1 (TIMEZONE_IN_USE guard), TIMEZONE_REQUIRED, SLOT_IN_PAST, per-physical-slot advisory lock. Run02 173/173, concurrency one winner.
- Open D02: Host Web tz config; Web/Mobile client UTC/device date removal + v3 consumption; arrival early/late rule (delegated text says only "validated service window"); legacy rows cannot be checked in; get_host_reservation_inbox_v1 / get_host_pending_count_v1 still session-timezone; checked_in frees capacity; discovery lists tz-less venues; replace_venue_service_windows_v1 drops offering_id and uses host_id=auth.uid() (016).
- Next: smallest client/config packet (D02-CLIENT). JF-CLOSE-016 stays blocked until usable.

# HANDOFF - JF-CLOSE-013-D02-CLIENT Web verified, Mobile blocked (2026-10-02)
- Web bb276d9c83f1402f42a5891914a786c3ccc2f1d4: Host Venue timezone setting (set_host_venue_timezone_v1; null = required state; localized TIMEZONE_REQUIRED/INVALID_TIMEZONE/TIMEZONE_IN_USE), overnight service windows (opens>closes = ends next day, equal invalid), reservation rows render slot_start_instant/slot_end_instant in slot_timezone, legacy rows show stored labels (no browser tz shift; old new Date(date).toLocaleDateString shifted a day for negative-offset browsers). Fixture browser 47/47 with browser tz America/Los_Angeles.
- Mobile: NO change. D02_CLIENT_PLATFORM_CONTRACT_GAP: get_venue_availability_v3 needs explicit Venue-local date range; timezone only returned inside a successful v3 response; get_public_venue_detail_v2 omits timezone. Smallest Platform addition: expose venues.timezone (nullable) in get_public_venue_detail_v2 (and venue discovery reads used by the booking entry) OR a v3 mode that resolves the Venue-local horizon server-side (e.g. p_days_ahead from Venue-local today). Mobile also still has device-local occurs_at (my-reservations.unified.ts:183), host-panel date chips (host-panel.tsx:113,125-139), index.tsx:109-119 date chips.
- Release: BACKEND_MIGRATION_REQUIRED_BEFORE_CLIENT_RELEASE (Web UI calls set_host_venue_timezone_v1 and reads timezone/instant fields). No fallback implemented. Platform first, then Web.
- Open: D02B (arrival window, legacy approved rows LEGACY_INSTANT_MISSING); Platform gap above; Mobile D02 packet; Web hooks.ts:651-657 / api.ts:1807 summary still device/UTC listing ranges (listing only).

# HANDOFF - JF-CLOSE-013-D02-PLATFORM-BRIDGE VALIDATED_LOCAL_COMMIT (2026-10-02)
- Platform ab4fb8b09bfcea6350e5b7528fd38955a881c10e: migration 20261012120000 adds trailing nullable timezone to get_public_venue_detail_v2 only (Mobile's guest Venue read). Run02 11/11, ACL identical, validator PASS. D02A f72e146b unchanged; Web bb276d9c unchanged; Mobile fea31a37 unchanged.
- MOBILE_D02_UNBLOCKED = true. Mobile packet must: add timezone to VenueDetailFull (venue-detail.v2.ts maps fields explicitly); derive Venue-local dates via Intl.DateTimeFormat formatToParts with timeZone + pure calendar arithmetic (index.tsx:104-113 getNext7Days uses toISOString); null timezone or V1 fallback -> booking unavailable (no device fallback); availability_v3 with slot_start_instant identity; create_v3; host-panel.tsx:189 still calls availability_v1 (Host read already has timezone); verify Hermes Intl.timeZone on native.
- Release: Platform migrations 20261011120000 + 20261012120000 before Web/Mobile. Not deployed.
- Next: JF-CLOSE-013-D02-MOBILE. Still open: D02B, inbox/pending-count dates, checked_in capacity, discovery readiness, offering_id repair; 016 waits.

# HANDOFF - JF-CLOSE-013-D02-MOBILE LOCAL_CLIENT_CONTRACT_VERIFIED (2026-10-02)
- Mobile cfa913684af5783b2a65d701a680988da88f8a91: guest Venue screen, Host panel, wallet/my-reservations consume canonical Venue timezone + instants. New pure modules lib/venue-time.ts, venue-booking.v3.ts, venue-reservation-time.ts; tests/venue-booking-d02.test.ts (Deno, run with --unstable-sloppy-imports --allow-read, also under varied TZ).
- Fail-closed: fallback v1 read / null or invalid timezone / v3 missing / malformed response => no actionable booking (Venue content still shown). Runtime self-probe treats a runtime that ignores explicit timeZone as unusable (no device fallback).
- NOT done: Hermes/native verification (HERMES_RUNTIME_NOT_VERIFIED, NATIVE_NOT_RUN). Open: D02B arrival/legacy rows; Host event-origin soft-signal query (host-panel starts_at range is UTC-interpreted); hardcoded TR strings (request-mode alert, "kisi"); device clock is "now" for Venue-local today.
- Release: Mobile D02 MUST NOT ship before Platform 20261011120000 + 20261012120000 (+ predecessor local train) are applied; no legacy fallback exists.
- Next: D02B owner decision + bounded arrival/legacy-reservation packet. Not 016, not G3/G4.

# HANDOFF - JF-CLOSE-013-D02B LOCAL (2026-10-02) => D02-WINDOW LOCAL_CONTRACT_COMPLETE
- Platform c66b0e9dfe77d3aa97fa756eb8a1a47173e17ca3: update_venue_reservation_status_v1 enforces slot_start_instant-15m <= now() < slot_end_instant on instants only; legacy => SERVICE_INSTANT_REQUIRED (TIMEZONE_REQUIRED branch removed); auth/status/cancel/repeat unchanged; ACL identical. Run02 49/49 (baseline 12 defects), D02A 174/174. Web c1b3e28dcc632161a00868b251dd678a3681522d and Mobile cfad2065af52053cc91a5f2c44b1b143534b14b3: arrival error copy en/tr/de/es, no raw text, no client-clock gating.
- Release: Platform train 20261011120000 + 20261012120000 + 20261013120000 before clients. BEFORE enforcing arrival in production run the read-only legacy preflight (PRODUCTION_LEGACY_PREFLIGHT.md): 0 rows => nothing; >0 => separate LEGACY_RESERVATION_REMEDIATION packet. Not executed here.
- Open (not D02 components): host inbox/pending-count Venue-local dates, checked_in capacity policy, offering_id repair in replace_venue_service_windows_v1 (016), discovery of tz-less venues, Hermes/native acceptance, production apply/deploy. JF-CLOSE-013 stays OPEN (C1 VERIFY_PENDING, C2/C3 NOT_RUN).
- 016: NOT startable by the live graph (deps 002 BLOCKED on D07 financial-only, 005 IN_PROGRESS, 013 OPEN). Next: JF-CLOSE-013-D02C residual Venue-time consumers, then 013 C1-C3, plus a narrow owner checkpoint on carving D07 out of 016. Not G3/G4.

# HANDOFF - JF-CLOSE-013-C2 LOCAL (2026-10-02): D-013-RES-SESSION APPROVED_A implemented; G3/G4 closed; C1 + C2 LOCAL_CONTRACT_COMPLETE
- Platform c86211430b60675ba0ee364b9134d3f25f1172a8: create_reservation_v2 rejects non-NULL p_session_id (RESERVATION_SESSION_NOT_SUPPORTED, right after AUTH_REQUIRED, before any table read), Event-wide duplicate/capacity, capacity check+INSERT serialized on _lock_event_mutation_v1 (state/max re-read under lock). Run02: reservation 33/33, current-chain Session 48/48, baseline oversell reproduced, final single winner; regressions C1/D02A/D02B pass; ACL identical. Reviewer: no blocking defect. Web/Mobile unchanged (no supported client sends p_session_id).
- Open (NOT C2 blockers, record only): Mobile ReservationModule shows success for {ok:false} domain results (createReservationV2 only inspects RPC error; RESERVATION_FULL/ALREADY_RESERVED never surface) - now more visible because the lock makes RESERVATION_FULL real; reservations.guest_count has no CHECK and the RPC does not validate p_guest_count (<=0 lowers SUM; party-size semantics deliberately untouched); update_reservation_status_v1 can move rejected/canceled -> approved/checked_in without a capacity check (016 SURF-039); pre-lock reads of commerce mode/native commerce are not re-read under the lock (same as before); W3c: open-ended Session may start exactly at Event end (current semantics recorded); OG-1..OG-4 from C1.
- Next: JF-CLOSE-013-C3 evidence/closure packet (bind source/env/fixture hashes, C1/C2/D02 evidence, one read-only reviewer, reconcile status). No new functional fixes there.

# HANDOFF - JF-CLOSE-013-C2-RESERVATION-INTEGRITY LOCAL (2026-10-02)
- Finding A (party size) CONFIRMED+FIXED: Platform 8eb77cde905f60500bdb7bbc553dfaacae735e2b (20261015120000): INVALID_GUEST_COUNT for explicit p_guest_count < 1 (NULL=1, no new maximum), pre-lock/pre-table-read; bigint capacity arithmetic. Run02 49/49, concurrency single winner, ACL identical. Finding B (Mobile {ok:false} shown as success) CONFIRMED+FIXED: Mobile 3cf89d78a8d5f466452516f6ee78284f145365c0; ok:true+id only; localized rejection states; form kept; no retry; double-tap guard; deno 9/9. Web unchanged.
- NEW FINDING (not fixed, by instruction): DIRECT_INSERT_BYPASS_RESERVATIONS - authenticated has INSERT on public.reservations (policy users_insert_own only); direct PostgREST insert bypasses create_reservation_v2 entirely (approved, negative guest_count, no capacity/lock). Evidence direct-insert-probe.out.txt; reviewer confirmed in canonical baseline (post_r2 v3 lines ~27149, ~27578) and no later migration changes it; no supported client inserts directly; venue_reservations is protected (vr_insert_deny). UPDATE/DELETE grants likely equally broad (RLS had no UPDATE/DELETE policies on run02 -> denied) - confirm in the packet.
- Next: bounded Platform write-authority packet for public.reservations (revoke direct anon/authenticated DML + drop users_insert_own, or equivalent), with writer inventory (all SECURITY DEFINER writers keep working) BEFORE C3. C3 stays no-new-functionality otherwise.
- Other open (non-C2): handleCancel shows raw cancel error; update_reservation_status_v1 capacity recheck + checked_in capacity (016); OG-1..OG-4.

# HANDOFF - JF-CLOSE-013-C3 LOCAL FUNCTIONAL CLOSURE ACCEPTED (2026-10-02, record-only)
- Records only; no product source, DB, run02, browser/device or production. Sources: Platform 2d8423f1ac986f47a4da875111788bf93a124f4d, Web c1b3e28dcc632161a00868b251dd678a3681522d, Mobile 3cf89d78a8d5f466452516f6ee78284f145365c0. Evidence map: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-013/c3-closure-20261002/C3_EVIDENCE_MAP.md (+ EVIDENCE_FILE_HASHES.csv, PLATFORM_TEST_HARNESS_HASHES.csv, before-records/). Index id EV-JF013-C3-LOCAL-CLOSURE-20261002.
- C1/C2/D02-WINDOW LOCAL_CONTRACT_COMPLETE (unchanged); C3 = LOCAL_EVIDENCE_BOUND_OWNER_ACCEPTANCE_PENDING. Parent JF-CLOSE-013 OPEN->IN_PROGRESS with local_closure_classification = LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (precedent JF-CLOSE-018); NOT VERIFIED (012 dependency not VERIFIED, owner evidence absent, no authenticated browser/native acceptance). Counts: open 20, in_progress 10, required_open 19.
- Reviewer (one, read-only): RECORD_CORRECTION_ONLY -> corrections applied (open-ended Session E_END wording, OG-1 unowned, Host inbox scope). Known accepted edges: open-ended Session may start at Event end; OG-1 fail-closed unowned; Host inbox/pending-count remain session-timezone.
- August evidence (local PG 18.4, Platform 4a16d09e) bound as historical supporting only; each assertion paired with a current-chain replacement. Write-authority baseline = BASELINE_TRANSCRIBED_NONREPRODUCIBLE_AFTER_FIX.
- Production-pending: PRODUCTION_MIGRATION_AUTHORITY.json is stale (head 20260917090000, verified 2026-09-17T17:15Z); 47 local migrations 20260917100000..20261016120000 are LOCAL_VALIDATED / PRODUCTION_NOT_APPLIED; 013 train = 20261010120000..20261016120000.
- Dependency graph unchanged (013 not VERIFIED): 016 still blocked by 002 (D07 financial only), 005, 013. Next: owner checkpoint (013 closure statement + 016 narrowing). OWNER_ACCEPTANCE_REQUIRED, not fabricated.
# HANDOFF - OWNER DECISIONS RECORDED (2026-10-02, record-only)
- D-013-LOCAL-FUNCTIONAL-CLOSURE OWNER_APPROVED: 013 CHECKLIST.owner_acceptance populated (local functional scope only); C3 = LOCAL_CONTRACT_COMPLETE; parent stays IN_PROGRESS / not VERIFIED (012 dependency, browser/native acceptance).
- D-002-D07-DEPENDENCY-SCOPE OWNER_APPROVED: D07 is financial-only; non-financial Event-less Venue reservation core is not D07-blocked. Recorded on 002 blocker + 016 note; NO dependency edge, status or count changed. 016 deps still [002, 005, 013] in the graph; 002 BLOCKED, 005 IN_PROGRESS (005-C3 VERIFY_PENDING), 013 not VERIFIED, so 016 remains not-ready by the evaluator.
- Before-copies: C:/dev/joinfolk-evidence/joinfolk-v3-closure/JF-CLOSE-013/c3-closure-20261002/before-owner-decisions. 016 not started.
# HANDOFF - JF-CLOSE-005-C3 LOCAL FUNCTIONAL CLOSURE RECORDED (2026-10-02, record-only)
- Records only. Sources: Platform 2d8423f1ac986f47a4da875111788bf93a124f4d, Web c1b3e28dcc632161a00868b251dd678a3681522d, Mobile 3cf89d78a8d5f466452516f6ee78284f145365c0. Evidence map: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-005/c3-closure-20261002/C3_EVIDENCE_MAP.md (before-records/ beside it). Index id EV-JF005-C3-LOCAL-CLOSURE-20261002.
- C3 pending cause: Sept-8 hash binding stale by supersession; re-bound to current-chain 120007/8/9/11/13-19 packages. Reviewer APPROVE_LOCAL_CLOSURE. 005 stays IN_PROGRESS, not VERIFIED; C3 = LOCAL_EVIDENCE_BOUND_OWNER_ACCEPTANCE_PENDING. Owner acceptance of 005 NOT fabricated.
- 013 owner acceptance and D07 scope were already recorded (08:08Z) - reconciled, unchanged. 016 deps [002,005,013] unchanged in graph; 016.dependency_scope and subgate JF-CLOSE-016-NF-01-SERVICE-WINDOWS (NOT_RUN, non-financial) added. Next: owner one-line acceptance of 005 statement, then that subgate.

# HANDOFF - 005 OWNER ACCEPTANCE RECORDED (record-only)
- D-005-LOCAL-FUNCTIONAL-CLOSURE OWNER_APPROVED. 005: C3 = LOCAL_CONTRACT_COMPLETE, local_closure_classification = LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, status IN_PROGRESS, not VERIFIED. 016 subgate JF-CLOSE-016-NF-01-SERVICE-WINDOWS prerequisite satisfied; implementation NOT started and needs a separate authorized packet. Graph edges unchanged. Before-copies: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-005/c3-closure-20261002/before-owner-acceptance

# HANDOFF - JF-CLOSE-016-NF-01 SERVICE-WINDOW AUTHORITY VALIDATED_LOCAL_COMMIT (2026-10-02)
- Platform b9c2c117d0f20e98eded7a6e79baf0bc8c058c0f (parent 2d8423f1ac986f47a4da875111788bf93a124f4d): migration 20261017120000_host_scoped_venue_service_windows_v1 adds replace_host_venue_service_windows_v1(p_host_id,p_venue_id,p_windows) + get_host_venue_service_windows_v1(p_host_id,p_venue_id). Web/Mobile untouched (c1b3e28d.../3cf89d78...).
- Contract: can_manage_host_content(p_host_id) (Owner/active Manager; Staff, foreign, anon denied), Venue must belong to p_host_id (same-owner other-Host Venue => VENUE_NOT_FOUND), TIMEZONE_REQUIRED, offering must belong to the Venue and be active or already held (OFFERING_NOT_FOUND otherwise), offering_id persisted, D02A shape/overlap kept, atomic under Venue row lock. Legacy replace keeps authority/ACL, refuses offering scope (OFFERING_SCOPE_UNSUPPORTED_USE_HOST_RPC).
- Open owner decision D-016-OFFERING-OVERLAP (overlap is Venue-wide across offering scopes). Observation: service_windows.offering_id FK is ON DELETE SET NULL; legacy get_venue_service_windows_v1 ACL still has PUBLIC/anon EXECUTE (body requires auth); table grants are Supabase defaults guarded by RLS deny policies - not changed.
- Clients still call legacy RPCs (Web api.ts replaceVenueServiceWindows/fetchVenueServiceWindows; Mobile lib/venues.v1.ts): migration is a later client subgate. Next: JF-CLOSE-016-NF-02-SLOT-CAPACITY (needs authorized packet). Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/local-restore-20260930-run02/nf01/. Before-copies: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf01-20261002/before-records/

# HANDOFF - JF-CLOSE-016-NF-02 SLOT CAPACITY VALIDATED_LOCAL_COMMIT (2026-10-02)
- Platform 03e208e9c696cffa0d5033e979b788b892f65ff7 (parent b9c2c117d0f20e98eded7a6e79baf0bc8c058c0f): migration 20261018120000_keep_checked_in_venue_reservations_in_capacity_v1 adds internal _venue_reservation_consumes_capacity_v1(text) (pending, approved, checked_in) and rebinds get_venue_availability_v3 + _venue_reservation_create_v1 (duplicate check and capacity count) to it. Lock/count key (venue_id, slot_start_instant), legacy OR branch, signatures, JSON field names, ACL/owner/search_path, update/decide status RPCs unchanged. Web c1b3e28dcc632161a00868b251dd678a3681522d / Mobile 3cf89d78a8d5f466452516f6ee78284f145365c0 untouched and need no source change (read-only compatibility confirmed).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf02-20261002/. Baseline reproduced the regression (20 FAIL), final behavior 75/75, two-session concurrency all PASS (last-unit, approved->checked_in race, pending->approved race, DST pools via pg_locks). Before-copies of the records: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf02-20261002/before-records/.
- D-016-CAPACITY-SCOPE and D-016-CHECKED-IN-CAPACITY SOURCE_RESOLVED; D-016-OFFERING-OVERLAP OPEN/NONBLOCKING. 016 stays OPEN.
- Observations not changed: set_host_venue_timezone_v1 TIMEZONE_IN_USE lists approved+pending only; every venue_reservations INSERT takes the per-Host item10 lock (serializes same-Host creates regardless of capacity key). Approve/reject (decide_venue_reservation_v2) and update_venue_reservation_status_v1 still use legacy host_id=auth.uid() authority (Manager/selected-Host gap) - belongs to the approve/reject subgate.
- Next: NF-03 (see CHECKLIST next_checkpoint), read-first, separate authorization.

# HANDOFF - JF-CLOSE-016-NF-03 VENUE RESERVATION CREATE LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform fad44e7799d52f4806da6819523646159ecaa7d2 (parent 03e208e9c696cffa0d5033e979b788b892f65ff7): migration 20261019120000_enforce_venue_offering_party_size_v1 redefines only _venue_reservation_create_v1 (range check after offering eligibility, before timezone/lock/duplicate/capacity/INSERT). Wrapper create_venue_reservation_v3 signature/ACL, booking_mode logic, NF-02 counted set, lock key, owner/search_path unchanged. Manifest updated.
- Mobile 25baab9a695b16a94bb6ccf994547b4eb3674c6c (parent 3cf89d78a8d5f466452516f6ee78284f145365c0): venue screen + venue-booking.v3 + venue locales (en/tr/de/es) + tests/venue-create-nf03.test.ts. Web c1b3e28dcc632161a00868b251dd678a3681522d untouched.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf03-20261002/. Production NOT applied; native NATIVE_NOT_RUN. Before-copies of records: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf03-20261002/before-records/.
- D-NF03-OFFERING-PEOPLE-LIMITS APPROVED_B. Notes: default offerings (min 1/max 1) now accept exactly 1 guest; Venue sign-in return intent not implemented (existing intent is Personal-event only); VenueOfferingCard still hard-coded Turkish "kişi". 016 stays OPEN.
- Next: listing / Host inbox pending-count Venue-local dates (live later_nonfinancial_order item 3), then approve/reject + status transitions; read first, separate authorization. No financial work.

# HANDOFF - JF-CLOSE-016-NF-04 VENUE RESERVATION LISTING LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 32bd703f92d6b520bfbe1522d0c3916bb3835143 (parent fad44e7799d52f4806da6819523646159ecaa7d2): migration 20261020120000_host_scoped_venue_reservation_reads_v1 adds get_host_venue_reservations_v1(p_host_id,p_venue_id,p_date_from,p_date_to,p_status), get_host_venue_reservation_summary_v1(p_host_id) and internal _host_venue_reservation_summary_v1(p_host_id,p_now) (no API grant). Legacy get_venue_reservations_v1 / get_host_reservation_inbox_v1 / get_host_pending_count_v1 unchanged (COMMENT-marked LEGACY). Manifest updated.
- Web 85b605f5c96d1d22c154a7649cd43acf123fe986 (parent c1b3e28dcc632161a00868b251dd678a3681522d): api.ts fetchVenueReservations / fetchHostVenueReservationSummary / fetchHostReservationSummary / fetchAllVenueReservations / fetchVenueReservationsAroundToday, hooks useVenueReservations, pending+rejected labels/filters on both reservation pages, HOST_FORBIDDEN classified as denied. UTC "today" removed. Mutation calls untouched.
- Mobile 25baab9a695b16a94bb6ccf994547b4eb3674c6c untouched: host-panel keeps the legacy read path (selected service date already Venue-timezone based; Manager/new-Host read parity limited until selected-Host client migration).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf04-20261002/. Production NOT applied; browser NOT_RUN. Before-copies: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf04-20261002/before-records/. 016 stays OPEN.
- Limitations: Web action buttons still use legacy status RPC (NF-05/NF-06); default Venue list window 30/90 days; timezone-less Venues listed over an explicit wide range; run02 DB container jf-close-004-run02-db was started (it had exited) and is left running.
- Next: NF-05 approve/reject + status-transition authority (confirm against live later_nonfinancial_order). Do not implement in NF-04.

# HANDOFF - JF-CLOSE-016-NF-05 VENUE RESERVATION DECIDE LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 5b5b8b9e631515a1058b46c872e6984d3803651e (parent 32bd703f92d6b520bfbe1522d0c3916bb3835143): migration 20261021120000_atomic_host_venue_reservation_decision_v1 adds decide_host_venue_reservation_v1(p_host_id,p_reservation_id,p_decision,p_host_note). Legacy decide_venue_reservation_v2 comment-marked LEGACY only. Manifest updated.
- Web 41b0ef79c2b21cfcb76d5cff2e8229ec44a3a3ff (parent 85b605f5c96d1d22c154a7649cd43acf123fe986): decideHostVenueReservation, fetchPendingVenueReservations, hooks, Venue page approve/reject + pending view, summary link ?status=pending, 4-locale errors.
- Mobile 4449147e1bd4df458140fadb0bb29f45b58937a7 (parent 25baab9a695b16a94bb6ccf994547b4eb3674c6c): lib/venue-host-decision.v1.ts, host-panel pending read + decision via activeHost.host_id, 4-locale hostDecisionErrors.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf05-20261002/. Production NOT applied; browser/native NOT_RUN. Process note: this packet used short python heredocs for some file edits and materialized the checklist record after implementation. run02 DB container was started and has been stopped. 016 stays OPEN.
- Next: NF-06 non-financial cancel (do not begin in NF-05).

# HANDOFF - JF-CLOSE-016-NF-06 VENUE RESERVATION CANCEL LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 4c1e77f063b205f0c38d3421aa552f757afef332 (parent 5b5b8b9e631515a1058b46c872e6984d3803651e): migration 20261022120000_atomic_venue_reservation_cancellation_v1: cancel_venue_reservation_v2, cancel_host_venue_reservation_v1, actor-aware trg_notify_venue_reservation_status. Legacy cancel RPCs comment-marked LEGACY only. Manifest updated.
- Web 9ce520ed3327212c326bbe601aa68e7a37e92276 (parent 41b0ef79c2b21cfcb76d5cff2e8229ec44a3a3ff): cancelHostVenueReservation, useCancelHostVenueReservation, Venue + Semi-Pro pages (approved only), 4-locale reservations.cancel.*.
- Mobile 6398e3fb2a7a45db10138200d87f423dd831fb6b (parent 4449147e1bd4df458140fadb0bb29f45b58937a7; two commits 02dd0ea + anchor follow-up): lib/venue-cancel.v1.ts, tickets Venue card via v2 (pending = Withdraw request), host-panel cancel via activeHost.host_id (approved only), dead legacy cancel removed from venue index, 4-locale errors/copy.
- cancel_side_atomic=true; cancel_vs_checkin_global_race=OPEN_OWNED_BY_NF07 (run02 reproduced canceled -> checked_in overwrite by the unguarded legacy check-in).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf06-20261002/. Production NOT applied; browser/native NOT_RUN. run02 DB container jf-close-004-run02-db started and stopped. 016 stays OPEN.
- Next: NF-07 arrival / check-in (do not begin in NF-06).

# HANDOFF - JF-CLOSE-016-NF-07 VENUE RESERVATION CHECK-IN LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 2f55350ea471da86b26de10329573f426369aae4 (parent 4c1e77f063b205f0c38d3421aa552f757afef332): migration 20261023120000_atomic_venue_reservation_checkin_v1: check_in_host_venue_reservation_v1 (selected-Host Owner/Manager, row lock, approved only, instants required, one clock_timestamp() after the lock, state-qualified update) + EXECUTE revoked from PUBLIC/anon/authenticated on update_venue_reservation_status_v1, cancel_venue_reservation_v1, decide_venue_reservation_v2. Manifest updated; four older ACL snapshot assertions flipped.
- Web d7d5ee6b0582fa7f4d556508ad00fb8b09c9246e (parent 9ce520ed3327212c326bbe601aa68e7a37e92276): checkInHostVenueReservation, useCheckInHostVenueReservation, venueReservationCheckIn.ts, Venue + Semi-Pro pages, 4-locale reservations.checkIn.*; legacy status helper/hook removed.
- Mobile a23d4dc1d22f220ca00d600756f6e5d4f62ff8d4 (parent 6398e3fb2a7a45db10138200d87f423dd831fb6b): lib/venue-checkin.v1.ts, host-panel via activeHost.host_id (approved only, no device-time gate), hostCheckInErrors in 4 locales; legacy status RPC call removed.
- Canonical Venue reservation mutations: create, decide, cancel, check-in. cancel_vs_checkin one-winner proven in run02 (two sessions, both directions); lock-wait lower edge succeeds, upper edge ARRIVAL_WINDOW_CLOSED.
- Deploy order: ship Web + Mobile before applying the migration in production (installed Mobile builds and platform apps/dashboard that call the legacy RPCs lose them).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/nf07-20261002/. Production NOT applied; browser/native NOT_RUN. run02 DB container jf-close-004-run02-db started and stopped. 016 stays OPEN.
- Next: JF-CLOSE-016-NF-08-VENUE-HOST-CLIENT-PARITY (service-window client migration + Mobile Host day-list read), then Event-less public/customer booking. Staff Venue arrival remains JF-CLOSE-017.
- NF-07 process note (2026-10-02): one unintended task-owned shell (python3 heredoc/stdin, task bpdtf4t51) hung and was stopped by the user from the UI. No useful output; no code, DB or evidence result depends on it (the file edits it carried were redone with the Edit tool and verified by later runs).

# HANDOFF - JF-CLOSE-016-NF-08 VENUE HOST CLIENT PARITY LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 2f55350ea471da86b26de10329573f426369aae4 (NO CHANGE). Web 96dd2378372a72254c22ad00d07aad0ae24c4f2c (commits 2abf630dac724821458112a80f8e433534fbdcd7 + 96dd2378372a72254c22ad00d07aad0ae24c4f2c; parent d7d5ee6b0582fa7f4d556508ad00fb8b09c9246e). Mobile 911afc2a3045944316d02d3ff74eba8221fdb069 (parent a23d4dc1d22f220ca00d600756f6e5d4f62ff8d4).
- Web service-window read/write -> get_host_venue_service_windows_v1 / replace_host_venue_service_windows_v1 with the selected active Host; offering_id preserved; failed load blocks add/save.
- Mobile lib/venue-service-windows.v1.ts (explicit Host id, offering_id preserved; no UI screen exists); Mobile Host day-list -> get_host_venue_reservations_v1 (activeHost.host_id, one Venue-local day, from = to).
- Manager / new-model Owner authority inherited from accepted Platform RPCs; Staff not expanded. Evidence: Web/Mobile SOURCE/UNIT only; browser/native NOT_RUN; production NOT_APPLIED; no archived output artifact.
- Process deviations: second Web commit (exceeds the one authorized; final Web HEAD authoritative, no amend) and one Python heredoc (process violation; no result depends on it).
- STALE_HARNESS_NONBLOCKING: dashboard/test-harness/venue-booking-time/run.mjs (mocks legacy RPCs; equal-times assertion can pass vacuously). RULE: do not cite it as current evidence until updated or retired. reservation-status-lookup and semipro-overview-labels (+baseline/api.ts) are HISTORICAL_TEST_ONLY.
- 016 stays OPEN. Next (derived from live later_nonfinancial_order): Event-less public/customer booking surface; not materialized, separate authorization required.

# HANDOFF - JF-CLOSE-016-NF-09 EVENTLESS PUBLIC/CUSTOMER BOOKING SURFACE LOCAL_CONTRACT_COMPLETE (2026-10-02)
- Platform 2f55350ea471da86b26de10329573f426369aae4 (NO CHANGE). Web 96dd2378372a72254c22ad00d07aad0ae24c4f2c (NO CHANGE). Mobile 02c1ec136957534536a37e19a3107aa0f9da76d2 (parent 911afc2a3045944316d02d3ff74eba8221fdb069).
- D-NF09-WEB-BOOKING-MODEL = SOURCE_RESOLVED_NO_DIRECT_WEB_BOOKING. Reservation QR/Hotel/PMS/external check-in = OUT_OF_SCOPE_FUTURE_CAPABILITY.
- Mobile: anonymous public Venue; typed venue_booking intent -> same Venue after sign-in; strict UUID route; not-found vs transport; strict guest count; Venue-local time label; i18n en/tr/de/es; reservations focus refresh + manage lands on reservations section.
- Limitations: profile-complete does not carry the intent; native/browser NOT_RUN; production NOT_APPLIED; RELEASE_CONFIG_PENDING (AASA, assetlinks, Android /venue/ intent, store ids).
- Evidence: SOURCE/UNIT only (terminal output, no archive). Process deviation: one Python heredoc.
- 016 stays OPEN. Next: JF-CLOSE-016 LOCAL EVIDENCE / OWNER CLOSURE (not materialized, separate authorization).

# HANDOFF - JF-CLOSE-016 LOCAL FUNCTIONAL CLOSURE RECORDED (2026-10-02T12:54:02.155Z)
- Platform 2f55350ea471da86b26de10329573f426369aae4 / Web 96dd2378372a72254c22ad00d07aad0ae24c4f2c / Mobile 02c1ec136957534536a37e19a3107aa0f9da76d2 (all unchanged by this records-only packet).
- NF-01..NF-09 LOCAL_CONTRACT_COMPLETE; 016 migration range 20261017120000..20261023120000 (LOCAL_VALIDATED, PRODUCTION_NOT_APPLIED). Evidence map: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-016/closure-20261002/C016_EVIDENCE_MAP.md (+EVIDENCE_FILE_HASHES.csv, before-records/).
- Reviewer APPROVE_LOCAL_CLOSURE. local_closure_classification = LOCAL_FUNCTIONAL_CLOSURE_RECORDED; owner_acceptance_status = PENDING; parent status IN_PROGRESS, not VERIFIED; parent required_checks set LOCAL_CONTRACT_COMPLETE (limit: browser/native/production not claimed).
- Profile-complete limitation = B (JF-CLOSE-006). Release config = RELEASE_CONFIG/PRODUCTION_CONFIG/NATIVE (020/026/031/034). Overlap decision deferred. D07 unresolved. JF-017 separate.
- 019: Event-less reservation dependency on 016 satisfied at local level only after owner acceptance; 017/018 edges unchanged; no edge removed.
- Next: OWNER CHECKPOINT JF-CLOSE-016 (record-only).

# HANDOFF - JF-CLOSE-016 OWNER ACCEPTANCE RECORDED (2026-10-02T12:59:36.014Z)
- D-016-LOCAL-FUNCTIONAL-CLOSURE OWNER_APPROVED (non-financial local only). local_closure_classification=LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED; owner_acceptance_status=OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY; status IN_PROGRESS; NOT VERIFIED.
- Not accepted: browser/native (031), production/deploy, release config, financial/D07, Staff (017), QR/Hotel/PMS. Residuals and dependency edges unchanged. Records only; product trees untouched.
- Next: none authorized; JF-CLOSE-019 not started (needs 017/018 + runtime acceptance); owner must select the next task.

# HANDOFF - JF-CLOSE-017 LOCAL FUNCTIONAL CLOSURE RECORDED (2026-10-02T13:34:43.497Z)
- Platform 0ba1b4143f509ace9fe2e7ffcd0ad11ef22b8e1a (feature 7742dd62, migration 20261024120000), Web 1835096a51be800c6d90d13289aa518f517178e7, Mobile bcf101f7bad3d9b958011da4724c2741a8286a75 (parents 2f55350e/96dd2378/02c1ec13).
- Staff keys + staff-only RPCs; PII-minimized now..+24h queue; separately granted idempotent arrival; Event ops + additive completion; redacted audit; Web /staff/work; Mobile /staff-work. run02 behavior 125/125, concurrency 25/25, matrix 140 cells (20/20), contract 13/13; Web vitest 391, Mobile node 437/437 + deno new 10/10.
- C2: Manager NOT_HOST already repaired by 20260917100000 (stale record). Reviewer RECORD_CORRECTION_ONLY (corrections applied). local_closure_classification=LOCAL_FUNCTIONAL_CLOSURE_RECORDED; owner_acceptance_status=PENDING; status IN_PROGRESS; NOT VERIFIED.
- Residuals: Team toggles (009); checklist assignment to Staff + Manager completion visibility (012, owner decision); per-Venue grants/shift/rate limit (028/029); browser/native (031); production apply (034/035). 019: 017 edge satisfied locally only after owner acceptance; 018 remains; no edge removed.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-017/closure-20261002/C017_EVIDENCE_MAP.md. Next: OWNER CHECKPOINT JF-CLOSE-017 (record-only).
- 017 reviewer corrections applied (RECORD_CORRECTION_ONLY): assignment gap = OPEN OWNER DECISION (012); rate limit + idempotency token/expected version = UNIMPLEMENTED contract items needing owner acceptance; queue lacks Venue active/archived filter (accepted); Staff not grantable from the product UI until 009; participant self-claim is the only assignment source today. Owner statement: CHECKLIST task JF-CLOSE-017 owner_acceptance_statement.

# HANDOFF - JF-CLOSE-017 OWNER ACCEPTANCE RECORDED (2026-10-02T13:45:17.713Z)
- D-017-LOCAL-FUNCTIONAL-CLOSURE OWNER_APPROVED (non-financial local only). local_closure_classification=LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED; owner_acceptance_status=OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY; status IN_PROGRESS; NOT VERIFIED. Heads Platform 0ba1b4143f509ace9fe2e7ffcd0ad11ef22b8e1a / Web 1835096a51be800c6d90d13289aa518f517178e7 / Mobile bcf101f7bad3d9b958011da4724c2741a8286a75 unchanged.
- Owner decisions: state-qualified idempotency (017 only); rate limiting -> 028 hardening; now..+24h window and Host-wide grants accepted as current model; archived-Venue filter = 017-owned non-blocking residual; checklist assignment gap -> 012; matrix preserved; C2 stale.
- 019: 016 and 017 locally satisfied, 018 not satisfied, edges retained. Next dependency-correct (not authorized): JF-CLOSE-009. Records only; no product change, DB, browser, native or Git commit.

# HANDOFF — JF-CLOSE-009 local functional closure recorded (2026-10-02)

- Heads: Platform d18e0c37fccd9ead3babc7fb2fcf0a709bb029ba (migration 20261025120000_governed_host_team_invitation_v1.sql, local commits 7e28983d, 4cc6fd1b, d18e0c37 on 0ba1b414); Web 864402a70646f82fdb521930c9a5bc8cc9478470 (45062d61, 864402a7 on 1835096a); Mobile 608b2c1028b491df2e82103e1704ae28ca85138d (on bcf101f7). Nothing pushed; production NOT applied; migration applied only to disposable local run02.
- Done: invitation acceptance carries capabilities, re-checks the issuer (FOR SHARE), idempotent replay, generic wrong-recipient denial, explicit expiry; v3 invite notifies with inviteId; Manager cannot overwrite an Owner's Manager invite; Host-scoped pending list/revoke; invitee list works for Hosts whose id is not a user id; Web Team page governs all Staff capability keys with explicit load errors and pending-invite management; Mobile pending/revoke Host-scoped and acceptance errors shown.
- Verified (LOCAL only): run02 behavior 56/56, two-session concurrency pass, 017 matrix 20/20 + behavior 125/125 unchanged, platform contract 20/20, Web 12/12 new (396/397 full, 1 unrelated env-root), Mobile 387/387, tsc 0/0, vitest 373, one independent reviewer APPROVE_WITH_CONDITIONS (applied).
- NOT run/proven: browser, native, production, release, push/email delivery, 009-C3.
- Records: CHECKLIST.json (task 009 IN_PROGRESS, local_closure_classification LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner_acceptance_status PENDING, parent_verified false, dependency_scope, three subgates, residuals), DECISIONS.md, EVIDENCE_INDEX.json (EV-JF009-*), evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/closure-20261002/.
- Next dependency-correct (not authorized): JF-CLOSE-012. 010 waits for Owner acceptance of 009. 017's STAFF-017-CAPABILITY-GRANT-UI residual is RESOLVED_LOCAL_PENDING_OWNER_ACCEPTANCE.

# HANDOFF — JF-CLOSE-009 non-financial local functional closure ACCEPTED (2026-10-02T14:50:02.584Z)
- Mode: RECORDS_ONLY. No product source change, no product commit, no DB/browser/native/product test in this packet.
- Owner decision D-009-LOCAL-FUNCTIONAL-CLOSURE = OWNER_APPROVED (OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY). 009: status IN_PROGRESS; parent_verified=false; local_closure_classification=LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED; owner_acceptance_status=OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY.
- Accepted heads: Platform c67880b089b7917583eb748a8375266d934b5a8e; Web 4915a64f369c1f6a0ca474a149a6bbdb051eef89; Mobile 1872de690008eda3d8406e0aec323f5e7903977c.
- NOT claimed: real verification e-mail, Supabase redirect execution, production Auth redirect allow-list, cross-device verification return, browser/native/real-session journey, deployment, migration application, production behavior.
- Dependency effect: 010 and 017 dependency_scope = 009 LOCAL satisfaction only; edges retained; counts unchanged.
- Residuals (owners): CHECKLIST-ASSIGNMENT-TO-HOST-STAFF-PRESERVED (012); INVITE-NOTIFICATION-DELIVERY (024); CAPABILITY-LOST-UPDATE (028); LEGACY-INVITE-RPCS-AND-USERNAME-LOOKUP (028/030); INVITE-HISTORY-STATES, MOBILE-ROLE-CHANGE-PARITY, MOBILE-PENDING-INVITE-CAPABILITY-DISPLAY (027); INVITE-VERIFICATION-EMAIL-REDIRECT-NOT-PROVEN, CROSS-DEVICE-VERIFICATION-RETURN-NOT-PROVEN, EXTERNAL-AUTH-VERIFIED-PAGE (006/031); SUPABASE-AUTH-REDIRECT-ALLOWLIST-NOT-PROVEN (production/release owner); MIGRATION-MANIFEST-ENTRY-20261026 (release/migration, 030); REWORK-RAW-LOGS-NOT-ARCHIVED.
- Process: disposable jf-close-004-run02-db stopped; orphaned bash chain stopped by exact PID; no wildcard cleanup; before-copies in C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/closure-20261002/owner-acceptance-20261002/before.
- Next dependency-correct (not authorized): JF-CLOSE-012 (re-derived from the live graph; 010 is locally unblocked on 009 but has no remaining functional gap).

# HANDOFF - JF-CLOSE-012 local functional closure ACCEPTED (2026-10-02T16:55:44.287Z)
- Mode: RECORDS_ONLY. No product source change, no product commit, no DB/browser/native/product test in this packet.
- Owner decision D-012-LOCAL-FUNCTIONAL-CLOSURE = OWNER_APPROVED (OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY). 012: status IN_PROGRESS; parent_verified=false; local_closure_classification=LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED; owner_acceptance_status=OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY.
- Accepted heads: Platform 952d893441389c5e422163b88fc143adfdaade24; Web ff91f56a8eab5fee8d88d00ab75152dea731da4a; Mobile 2c008e083431e041087f423844614aff97e72b6f (git rev-parse verified).
- Accepted scope: Event Access (Manager/Staff/Scanner; Event Staff bounded operational role; server-side role administration), Event-scoped checklist (consent, assignment generation), Personal planning_ready + participant Upcoming Home projection, reminder ELIGIBILITY only, Host publish_ready + enforcement + Event Manager bounded publish, Web /staff/event/:id and Mobile Event Control reachability.
- NOT claimed: browser, native device/simulator, real PostgREST/JWT sessions where not run, production/deployment, notification delivery, final UI/UX polish, CONFIG_FIXTURE_BLOCKED system-definition runtime, parent VERIFIED.
- Dependency effect: 013, 020, 022, 027 dependency_scope = 012 LOCAL satisfaction only; edges retained; counts unchanged (VERIFIED stays 2). Rule: LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED satisfies a downstream LOCAL-functional dependency, never parent VERIFIED (precedent 005->009, 009->010/017, 016/017->019, 013 accepted with 012 unverified). 013 is already locally accepted.
- Residuals (owners): JF-CLOSE-027 raw PUBLISH_BLOCKED copy + Home card share/open + polish; 024 reminder/ready-to-publish delivery; 028 audit rows + search_users_v2 rate limit; future optional/required checklist flag; 020 Web Event Manager buyer-layout snapshot; Event Staff read-only by design. 009 residual CHECKLIST-ASSIGNMENT-TO-HOST-STAFF-PRESERVED resolved locally.
- Process: disposable jf-close-004-run02-db stopped in the preceding packet; none started here; before-copies in C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-012/closure-20261002/owner-acceptance-20261002/before. Bridge formatting defect (two END markers) recorded as process-only.
- Next dependency-correct (not authorized): JF-CLOSE-004 (frontier also contains 010; 013 not next because already locally accepted).


# HANDOFF - JF-CLOSE-004 clean replay run03 (2026-10-02)

- Clean create + services + schema on Platform 952d8934: 75 manifest files, ledger 76, PASS. 4 TEST_ONLY substitutions (production-fingerprint guards) are pre-existing runner behaviour.
- run02 (ledger 63, max 20261018, later files applied outside ledger) matches clean head catalog (988 rows, 1 CRLF-only difference); use run03 recipe for rebuilds.
- Still owner-pending for 004: C3 acceptance, synthetic system-profile fixture authorization, decision on a LOCAL classification. Fixtures/re-apply NOT_RUN on run03.
- Process: run03 and run02 stopped, data preserved; no task-owned process. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/clean-replay-20261002-run03/TASK_RECORD.md.


# HANDOFF - JF-CLOSE-004 LOCAL environment closure (2026-10-02)

- Owner: C3 not VERIFIED; LOCAL environment closure approved and now recorded (LOCAL_ENVIRONMENT_CLOSURE_ACCEPTED / OWNER_APPROVED_LOCAL_ENVIRONMENT_CLOSURE_ONLY). 004 stays IN_PROGRESS, parent_verified=false, counts unchanged.
- run03 (stopped, data kept; now has ingress at 127.0.0.1:65450 when running): system profile 4593bdf3 present (idempotent), 3 fixture users/3 Hosts/3 draft events, system-definition runtime PASS 23. To reuse: docker start db, auth, rest, storage, ingress by exact name; the secrets file was deleted and can be rebuilt from container env.
- Still NOT proven: 030 ACL/populated replay, production replay fidelity (TEST_ONLY successors), browser/native/image, persistent Owner-UAT running state, C3.
- Next dependency-correct (not authorized): JF-CLOSE-006. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-004/clean-replay-20261002-run03/FIXTURE_CLOSURE_RECORD.md.


# HANDOFF - JF-CLOSE-006 surface-first local pass (2026-10-02)

- Sources: Platform 952d8934 (unchanged), Web 2bec87b2e514753c432e907b173c3f86dfcf7f55, Mobile 07527af9665441138fb3b038c9709333064f2bae (d76d107d + 07527af9). Status IN_PROGRESS, parent_verified=false, local closure NOT recorded.
- Done: Web /settings/password; shared completeness rule + Web repair read-failure state and safe next; Mobile profile-read-failure no longer blank/destructive; typed sign-in intent survives profile-complete; persona/Host selection + push token cleared on logout; LOCAL_AUTH_RUNTIME recovery/expiry/password-change/session observations (task-only GoTrue + Mailpit, stopped and removed; secrets deleted).
- Open: Owner decision on session policy (DECISIONS 2026-10-02 JF-AUTH-LOCK-001 questions 1-5); external provider config (require-current-password, password minimum length, redirect allow-list, OTP TTL) -> 034/026; auth.users trigger binding not in repo migrations -> 030/Owner; browser/native/production/real mail NOT_RUN.
- Pre-existing, not caused here: Web semipro-staff-business.test.tsx (DASHBOARD_RUNTIME_CONFIG_MISSING) and analytics-r4 cross-surface test (JOINFOLK_PLATFORM_RELEASE_ROOT_REQUIRED); Mobile whole-directory deno type-check on lib/supabase.ts typings.
- Process: no task-owned process remains (jf006-db/auth/mail containers and network removed). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-006/local-auth-profile-20261002/TASK_RECORD.md.


# HANDOFF - JF-CLOSE-006 owner session policy + signup trigger (2026-10-02)

- Sources: Platform bd728afdd9c04f772f514c2cd44d971572cc6ee4, Web cfb7ad08e8a99d9411fb123e9ba86578246c0b06, Mobile 71a6ea51f128e18e65fdb7cd2700aceb6770b3f5. 006 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING.
- Done: session matrix on both clients (local logout/stale cleanup, others-scope 'log out all other devices'), idempotent trigger migration 20261030120000 (registered in the migration authority, 76 executable, test PASS), recovery page local scope, strict local runtime 26 PASS.
- Still not proven: browser/native/production; production Auth config (034/026); already-issued access tokens stay valid at REST until exp (current architecture); full-baseline replay/ACL (030); push delivery (024).
- Process: disposable db/auth/rest/mail containers and network removed, secrets deleted. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-006/owner-session-policy-20261002/TASK_RECORD.md.


# HANDOFF - JF-CLOSE-006 final signup reconciliation (2026-10-02)

- Sources: Platform ae40afb2476c707297deb8e240eb3062df15024f, Web 88cdb2c64666d31cf7c1ebc42eb2b428bb12023d, Mobile 081bdaf4c210c18833ce21a0135d6d7fac76b0f4. 006 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING.
- Done: server username contract + conflict signal (migration 20261030130000, registered, 77 executable, test PASS), shared mapper + signup-only fetch wrapper on Web and Mobile, signup/profile surfaces keep values and show explicit username errors, Mobile profile-edit aligned; local runtime 15 PASS + 27 PASS regression.
- Still external/not proven: production Auth structured-error passthrough and other production config (034/026); full-baseline replay/ACL for the two 006 migrations (030); browser/native.
- Process: disposable db/auth/rest/mail containers and network removed, secrets deleted. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-006/final-signup-reconciliation-20261002/TASK_RECORD.md.


# HANDOFF - JF-CLOSE-006 Owner acceptance of local functional closure (2026-10-02)

- Sources: Platform ae40afb2476c707297deb8e240eb3062df15024f, Web 88cdb2c64666d31cf7c1ebc42eb2b428bb12023d, Mobile 081bdaf4c210c18833ce21a0135d6d7fac76b0f4. 006 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, owner acceptance OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY (D-006-LOCAL-FUNCTIONAL-CLOSURE). Records only; no product change, no tests, no runtime.
- Downstream: direct consumers 007, 008, 009, 027 carry the 006 LOCAL satisfaction in dependency_scope; edges retained; none VERIFIED. Indirect tasks not declared dependency-ready.
- Preserved: 034/026 production Auth config + structured passthrough; 030 ACL/replay; 024 delivery; 027 copy/polish; 028/030 username-search rate limiting; native foreground refresh; JWT-until-expiry architectural limit; browser/native/production NOT_RUN.
- Next (not authorized): JF-CLOSE-007 surface-first (see next_checkpoint). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-006/owner-acceptance-20261002/TASK_RECORD.md.


# HANDOFF - JF-CLOSE-007 surface-first Personal workspace (2026-10-02)

- Sources: Platform 4734da3d5122c658693281456b084e430bcfa3ae, Web bb41ba597f5cd34abe919961295598f9c3810e41, Mobile 1d87fdc14c8551d4b399986cc279099ef2309d4a. 007 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING. C1/C3/D01 PASS; C2 VERIFY_PENDING; UIUX-SRC01 and UIUX-ACCOUNT-ERROR NOT_RUN (need browser/native).
- Repaired: Marketing /login open redirect (P0), failed-read-to-empty-editable contact/address (Web+Mobile), Mobile Personal Event control load failure and participant-count failure, Mobile unknown visibility, Web professional-entry/profile-failure states, Marketing /personal -> central workspace, stale SRC01 harness.
- Deferred with owners: 021 (social lists), 023 (inbox), 014/020 (tickets), 024 (notification counts), 027 (copy/IA/handoff fallback), 034/026 (redirect allow-list), 005/031 (Host fallback review).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-007/surface-first-20261002/TASK_RECORD.md. Class SOURCE_CONTRACT+UNIT only. No runtime/containers started.


# HANDOFF - JF-CLOSE-007 Owner acceptance of local functional closure (2026-10-02)

- Sources: Platform 4734da3d5122c658693281456b084e430bcfa3ae, Web bb41ba597f5cd34abe919961295598f9c3810e41, Mobile 1d87fdc14c8551d4b399986cc279099ef2309d4a. 007 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, owner acceptance OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY (D-007-LOCAL-FUNCTIONAL-CLOSURE). Records only; no product change, no tests, no runtime. C2, UIUX-SRC01, UIUX-ACCOUNT-ERROR unchanged.
- Downstream: live direct consumers 018, 021, 024, 027 carry the 007 LOCAL satisfaction in dependency_scope; edges retained; none VERIFIED. Indirect tasks not declared ready (024 still waits on 010/023).
- Preserved: 021 social list errors as empty; 023 inbox failure -> []; 014/020 ticket-list failure -> empty; 024 notification counts; 027 copy/IA/handoff fallback; 034/026 redirect allow-list; 005/031 first-Host fallback; browser/native/production NOT_RUN.
- Next (selection only, not authorized): JF-CLOSE-021 surface-first (see next_checkpoint); 018 remains ready as alternative. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-007/owner-acceptance-20261002/TASK_RECORD.md.

# HANDOFF - JF-CLOSE-021 surface-first local pass (2026-10-03)

- Sources: Platform 4734da3d5122c658693281456b084e430bcfa3ae (unchanged), Web bb41ba597f5cd34abe919961295598f9c3810e41 (unchanged), Mobile 29b7781b806fe5543115f221fb656cd948c95620 (ab667d83 + 29b7781b over 1d87fdc1). 021 IN_PROGRESS, parent_verified=false, NO local closure classification (Owner decisions pending). C1/C2/C3 and UIUX-LIKE-RECOVERY NOT_RUN.
- Repaired: social list/read failure shown as empty (Mobile friends, requests, search, following, host followers, blocked, share groups/members/picker/counts); public-profile visibility fail-open (P0), unknown friendship/follow state; Discover follow read and next-page failure; feed like recovery on Home/Discover/Photos; account-change state reset.
- Open: F021-01 GRANT migration (Owner), F021-09 block semantics (Owner), F021-12 friends_only vs search (Owner). Routed: 008/028/030 (table RLS exposure, account_tier self-update, ACL), 022 (like/media authorization, media like status), 023 (block journeys, messaging), 024 (notification counts), 014/020/012/005 (friend-list consumers), 027 (copy).
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-021/surface-first-20261002/TASK_RECORD.md. SOURCE_CONTRACT + UNIT only (21 new tests, 438 node tests, tsc clean). No runtime/container started.

# HANDOFF - JF-CLOSE-021 Owner decisions applied (2026-10-03)

- Sources: Platform 01247451ad76b854137f2940dec8d0fafea7d1df, Web bb41ba597f5cd34abe919961295598f9c3810e41, Mobile d0503763cd24a5e1057d6e3c8b862df0ac7f23df. 021 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING. C1-C3, UIUX-LIKE-RECOVERY NOT_RUN.
- Platform migrations 20261031120000 and 20261031130000: authority-registered (79 executable PASS), disposable-local applied, 52 real-actor checks PASS (pre-state 18 FAIL), concurrency 6 races + 24 stress, 0 violations. PRODUCTION NOT_APPLIED.
- Carried: F021-10 URGENT (008/028/030); 022 like/media authorization; 023 block journeys/messaging; share-group event audience ignores blocks; production ledger head 20260917120027 reconciliation (separate preflight).
- Next (selection only, not authorized): JF-CLOSE-008. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-021/owner-decisions-20261003/TASK_RECORD.md.

# HANDOFF - JF-CLOSE-021 Owner acceptance of local functional closure (2026-10-03)

- Sources: Platform 01247451ad76b854137f2940dec8d0fafea7d1df, Web bb41ba597f5cd34abe919961295598f9c3810e41, Mobile d0503763cd24a5e1057d6e3c8b862df0ac7f23df (verified against live worktree HEADs). 021 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, owner acceptance OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY (D-021-LOCAL-FUNCTIONAL-CLOSURE). Records only; no product change, no tests, no runtime. C1, C2, C3, UIUX-LIKE-RECOVERY unchanged NOT_RUN.
- Migrations 20261031120000 and 20261031130000: registered, local apply + idempotent reapply PASS, 130000 LOCAL_DB_RUNTIME + CONCURRENCY PASS. PRODUCTION NOT_APPLIED. Production ledger head 20260917120027 = historical/preflight only.
- Downstream: live direct consumers 022, 023, 027 carry the 021 LOCAL satisfaction in dependency_scope; edges retained; none VERIFIED; indirect readiness not declared.
- URGENT carried: F021-10 (008/028/030). Preserved: 022 like/media authorization; 023 block journeys/messaging; 024 notification counts; 014/020/012/005 friend-list consumers; 027 polish; 030 full-chain replay. Share-group Event audience via valid group membership is no longer a 021 blocker (Owner).
- Next (selection only, not authorized): JF-CLOSE-008 (F021-10). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-021/owner-acceptance-20261003/TASK_RECORD.md.

# HANDOFF - JF-CLOSE-008 surface-first privacy pass (2026-10-03)

- Sources: Platform 35f9a245a42c9b6e6046311e999b833b17e8bc71 (from 01247451ad76b854137f2940dec8d0fafea7d1df), Web 0099800eb1c26ada89fc9eb367e8f7dab3440c19 (from bb41ba597f5cd34abe919961295598f9c3810e41), Mobile 16dbee5e7ecea99c0d76c13f725e47915d87f9fd (from d0503763cd24a5e1057d6e3c8b862df0ac7f23df). 008 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_PARTIAL_OWNER_DECISION_PENDING, owner acceptance PENDING. C1-C3, UIUX-AUTHORIZED-LEGAL NOT_RUN.
- F021-10 CLOSED locally (reproduced PRE: cross-user email/bio/tier read, self-write of account_tier/ticket_credits/role/is_ops/email). Migrations 20261101120000 and 20261101130000: authority-registered (81 executable PASS), disposable apply + reapply PASS, real-role 68+13+37+12 assertions PASS, PostgREST 31 PASS, 3 concurrency races invariant held. PRODUCTION NOT_APPLIED.
- Open: D-008-Q1..Q7 (authored-content deletion disposition is the material one: likes/comments/reviews survive a completed deletion). Release inputs: ship Web/Mobile with or before the migration; configure TRANSACTIONAL_EMAIL_WEBHOOK_SECRET; production-state replay of the 17 guarded migrations is 030/034 preflight.
- Carried elsewhere: F021-13 projection breadth/limits/get_profile_visibility_v1 anon signal (028/030, 020 public-field contract); 022/023/024; 027 polish; DiscoverScreen country_code dead read (P3).
- Next (selection only, not authorized): see bridge. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-008/surface-first-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-008 Owner decisions applied (2026-10-02)

- Sources: Platform bd685cf16fa00612efdded52fbc6978d0cf3aca2 (from 35f9a245a42c9b6e6046311e999b833b17e8bc71), Web 0099800eb1c26ada89fc9eb367e8f7dab3440c19 and Mobile 16dbee5e7ecea99c0d76c13f725e47915d87f9fd unchanged. 008 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING. C1-C3, UIUX-AUTHORIZED-LEGAL NOT_RUN.
- Migrations 20261102120000 and 20261102130000 registered (83 executable PASS); disposable apply + reapply PASS; populated-deletion dispositions, pending visibility, resumable/idempotent/concurrent state machine, Host-owner blocked/resume, legacy email: all PASS; prior 68/13/37 + PostgREST 31 unchanged. PRODUCTION NOT_APPLIED.
- Retention periods POLICY_NOT_DEFINED (legal/governance owner; blocks legal retention completeness and UIUX-AUTHORIZED-LEGAL). Release preflight: Mobile compatibility gate A|B|C before 20261101120000; TRANSACTIONAL_EMAIL_WEBHOOK_SECRET + header; order Web, Mobile, gate, secret, migrations, postchecks.
- CARRIED TO JF-CLOSE-010 (real gap): canonical transfer chain reaches accepted but the executor fails with EVENT_OWNERSHIP_IMMUTABLE and nothing writes hosts.owner_user_id, so awaiting_host_ownership_transfer cannot be resolved. Also carried: retained Host-owned media object key embeds the former account id (022/Storage), support-export file lifetime (025), Mobile deletion screen has no link to the transfer surface (010/027), 028/030 anon get_profile_visibility_v1 signal.
- Next (selection only, not authorized): JF-CLOSE-010. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-008/owner-decisions-20261002/TASK_RECORD.md

# HANDOFF - JF-CLOSE-008 Owner acceptance of local functional closure (2026-10-03)

- Sources: Platform bd685cf16fa00612efdded52fbc6978d0cf3aca2, Web 0099800eb1c26ada89fc9eb367e8f7dab3440c19, Mobile 16dbee5e7ecea99c0d76c13f725e47915d87f9fd (verified against live worktree HEADs). 008 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, owner acceptance OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY (D-008-LOCAL-FUNCTIONAL-CLOSURE). Records only; no product change, no tests, no runtime. C1, C2, C3, UIUX-AUTHORIZED-LEGAL, Browser, Native, Production unchanged NOT_RUN.
- Migrations 20261101120000, 20261101130000, 20261102120000, 20261102130000: registered, disposable apply + reapply PASS where recorded, PRODUCTION NOT_APPLIED. Production ledger head 20260917120027 = historical/preflight only.
- HARD release gate: 20261101120000 must not be applied in production until old-client compatibility is proven by A (older Mobile enforced out) OR B (bounded backward-compatible server path, no broad table reads) OR C (every supported build proven on bounded RPCs); a new Mobile build alone is insufficient. Also TRANSACTIONAL_EMAIL_WEBHOOK_SECRET + webhook config.
- Retention periods POLICY_NOT_DEFINED (legal/governance owner); not a local blocker; blocks legal retention completeness and UIUX-AUTHORIZED-LEGAL.
- Downstream: live direct consumers 027, 028, 030 carry the 008 LOCAL satisfaction in dependency_scope; edges retained; none VERIFIED; indirect readiness not declared.
- Residuals: 010 Host transfer execution gap + Mobile deletion blocker without transfer link; 022 retained Host-owned media object-key cleanup; 025 support-export lifetime; 028/030 anon projection breadth/limits/get_profile_visibility_v1 signal/ACL/full-chain replay; 030/034 production-state replay; legacy email column removal (optional).
- Next (selection only, not authorized): JF-CLOSE-010 (JF-CLOSE-010-HOST-TRANSFER-EXECUTION). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-008/owner-acceptance-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-010 surface-first Host transfer pass (2026-10-03)

- Sources: Platform 76f8ff61a312ae2ffff2c69758d3660faab96d49 (from bd685cf16fa00612efdded52fbc6978d0cf3aca2), Web 70b20f25714933ddceb3e8a93acc1745e327530c (from 0099800eb1c26ada89fc9eb367e8f7dab3440c19), Mobile f9ac00931fdfe763e8bd0b619f711a4785fa6d0f (from 16dbee5e7ecea99c0d76c13f725e47915d87f9fd). 010 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING. C3 VERIFY_PENDING, UIUX-TRANSFER-RETURN NOT_RUN.
- Execution defect reproduced PRE and closed: accepted -> completed now moves only that Host owner (one canonical function), idempotent, atomic, audited. Migrations 20261103120000 (event attribution realignment), 20261103130000 (canonical execution), 20261103140000 (bounded reads): authority-registered (86 executable), disposable apply + reapply PASS, 130 real-role + 22 real deletion-chain + 31 PostgREST checks PASS, 10 races, accepted 008 suites unchanged. PRODUCTION NOT_APPLIED; production ledger head 20260917120027 = release/preflight input only (42 manifest migrations are above it).
- Open: D-010-Q1..Q5 (defaults implemented). Residuals: legacy Ops gates IF NOT auth_is_ops() are NULL-unsafe where auth.role() can be NULL (028/025); person-keyed follows/ratings/reviews do not move with Host ownership (018/019/020 public Host identity); ops_action_audit_v1.actor_id is an unclassified non-FK user reference for the 008 classification test (008/025); notification delivery for transfer events (024); an invite created by the old owner at the instant of execution lands as if created just before (accepted semantics, pending invites continue); 008 migration 20261102120000 pre-image guard does not accept a re-apply after 20261103120000 (replay order is unaffected).
- Downstream (edges unchanged, no 010 satisfaction recorded in dependency_scope until Owner acceptance): 024, 025, 027, 028, 030 are the direct consumers.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/surface-first-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-010 Owner decisions applied / Q3 reconciliation (2026-10-03)

- Sources: Platform ca0576ce1ff0a3bdd5caf8c5af5ee2b89abc45d7 (from 76f8ff61a312ae2ffff2c69758d3660faab96d49), Web 70b20f25714933ddceb3e8a93acc1745e327530c (unchanged), Mobile f9ac00931fdfe763e8bd0b619f711a4785fa6d0f (unchanged). 010 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING.
- D-010-Q1/Q2/Q4/Q5 approved and implemented; D-010-Q3 rejected: the transfer changes hosts.owner_user_id ONLY. Host-persona Event authority = EVENT -> owning Host -> current Owner via public._event_owner_user_v1 (internal, no client EXECUTE); events.host_id is historical attribution only and is detached (NULL) only when its deleted account is removed. Migration 20261103150000 (17 policies, 107 functions, guard, core, helper); 20261103120000 SUPERSEDED_FOR_CANONICAL_AUTHORITY.
- RELEASE/PREFLIGHT: 20261103120000, 130000, 140000, 150000 are ONE atomic release unit; no traffic window with 120000 live and 150000 not live; production NOT_APPLIED.
- Open: D-010-Q6 venue_layouts person-key authority (former Owner keeps ALL layout access, new Owner cannot use layouts) - Owner decision (a) in 010 or (b) carry to 014. Residuals: person-keyed follows/ratings/reviews/trust/publish follower audience/event_member_shares (018/019/020/021); support-export Edge Function attribution + Ops audit actor pseudonymization (025); Mobile venue host-panel attribution filter (016); legacy NULL-unsafe Ops gates (025/028); explicit-user oracles is_event_host_for_rls/_is_event_participant_or_host reveal the current Owner to a prober (028); 005-era contract SQL suites need a replay-compatible fixture (004/030).
- Downstream (edges unchanged; no 010 satisfaction recorded in dependency_scope until Owner acceptance): 024, 025, 027, 028, 030.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/owner-decisions-20261003/TASK_RECORD.md

# HANDOFF - next-task selection after JF-CLOSE-010 Q3 reconciliation (2026-10-03)

- Live graph re-read; selection only, nothing started or authorized: JF-CLOSE-023 (see CHECKLIST.json next_checkpoint for the five-criterion comparison against 022, 011, 018). 010 stays IN_PROGRESS pending Owner acceptance and D-010-Q6.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/owner-decisions-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-010 independent review follow-up (2026-10-03)

- Platform head 13b5e18d7e8647403330ef33960863e1176c922e (migration unchanged since ca0576ce1ff0a3bdd5caf8c5af5ee2b89abc45d7). Independent read-only review: APPROVE_WITH_FINDINGS (0 blockers in scope). Release preflight additions: run the md5 pre-image check of the 109 replaced definitions and 17 policies against production catalogs (read-only) before the release window; count Host-persona Events whose host_id differs from hosts.owner_user_id (their authority changes on apply, correct direction); expect ALTER POLICY locks on events/event_tickets/reservations (lock_timeout 10s fail-safe); 120000..150000 apply together.
- Carried: explicit-user oracles (028), non-sargable per-row gates (029), legacy control_start/cancel/unpublish and the memory-comment write gate defects (pre-existing, 022/legacy), member-share mechanism keyed to person/legacy Host id (012/021), D-010-Q6 layouts (Owner decision).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/owner-decisions-20261003/TASK_RECORD.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/owner-decisions-20261003/INDEPENDENT_REVIEW.md

# HANDOFF - JF-CLOSE-010 D-010-Q6 layout authority (2026-10-03)

- Sources: Platform 41135db9ab7d49d3d85b560c4188fb4ab4b347e0 (from 13b5e18d7e8647403330ef33960863e1176c922e via 0fcd61fbbc258b5298e345a0363c4d81aefc4006), Web 71c89f17c30356f7186473fbcd289a2bd0c8a2a3, Mobile f9ac00931fdfe763e8bd0b619f711a4785fa6d0f (unchanged). 010 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING.
- Layout authority = LAYOUT -> owning_host_id -> current Host Owner/Manager via public._layout_authority_v1 (internal) and one canonical policy per layout table; binding + attribution guard trigger; 12 layout functions reconciled; link adopts only the current Owner unbound layout not carried by other owners. Migration 20261103160000 joins the atomic release unit 120000..160000 (production NOT_APPLIED).
- Release preflight additions: capture JF010Q6_LAYOUT_BINDING_REPORT; layout counts by class; layouts bound to a missing Host; whether layout stage 2 of 20260917110000 is applied; layout policy allow-list; Owner decides unbound classes.
- Residuals (not authority): get_venue_layout_v1 unrestricted read + creator id, service-only layout RPCs, Manager link/clone gap (014/009); anon EXECUTE on three layout RPCs; per-row lookups (029); orphaned Personal layouts of deleted accounts (025/008); 11 older contract SQL suites cannot run on the replay.
- Next-task selection only (nothing started): JF-CLOSE-023 recommended over 022/011/018 (014 not dependency-ready: needs 011 local closure); see CHECKLIST.json next_checkpoint.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/q6-20261003/TASK_RECORD.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/q6-20261003/INDEPENDENT_REVIEW.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/q6-20261003/LAYOUT_AUTHORITY_INVENTORY.md

# HANDOFF - JF-CLOSE-010 Owner acceptance of LOCAL functional closure (2026-10-03)

- Decision D-010-LOCAL-FUNCTIONAL-CLOSURE = OWNER_APPROVED (OWNER_APPROVED_LOCAL_FUNCTIONAL_CLOSURE_ONLY). Sources: Platform 41135db9ab7d49d3d85b560c4188fb4ab4b347e0, Web 71c89f17c30356f7186473fbcd289a2bd0c8a2a3, Mobile f9ac00931fdfe763e8bd0b619f711a4785fa6d0f. 010 IN_PROGRESS, parent_verified=false; C1/C2 historical VERIFIED, C3 VERIFY_PENDING, UIUX-TRANSFER-RETURN NOT_RUN; browser/native/production separate.
- Accepted: owner-only hosts.owner_user_id move; Event authority via EVENT -> Host -> current Owner (events.host_id historical); layout authority via LAYOUT -> owning_host_id -> Host Owner/Manager; former Owner no automatic role; Ops-bounded execution; no cancel after accept; real deletion chain; unbound layout policy A-E (C/D ambiguous and E orphan are production preflight blockers).
- Release: 20261103120000 (SUPERSEDED_FOR_CANONICAL_AUTHORITY), 130000, 140000, 150000, 160000 = ONE atomic unit, PRODUCTION NOT_APPLIED; preflight must also require classes C/D/E zero or remediated, dangling Host references zero, JF010Q6_LAYOUT_BINDING_REPORT captured.
- Downstream (edges kept, LOCAL satisfaction only recorded in dependency_scope): 024, 025, 027, 028, 030. None VERIFIED.
- Residuals preserved: 014, 025/008, 025, 028, 029, 004/030, 012/018/019/020/021.
- Next-task selection only (nothing started): JF-CLOSE-023 recommended over 022 (see CHECKLIST.json next_checkpoint).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-010/owner-acceptance-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-023 messaging/reporting/blocking/moderation (2026-10-03)

- Sources: Platform e640c3d7957856ed6a04d4a182625e71cd291344 (from 41135db9ab7d49d3d85b560c4188fb4ab4b347e0), Web 997e7f35caeefe8aa9ca4e9d2fb18ee0f5371728 (from 71c89f17c30356f7186473fbcd289a2bd0c8a2a3), Mobile 6cbef5b45323153695d8281ef233ebda6b5496c1 (from f9ac00931fdfe763e8bd0b619f711a4785fa6d0f). 023 IN_PROGRESS, parent_verified=false, LOCAL_PARTIAL_REPAIRS_RECORDED_OWNER_DECISIONS_PENDING.
- DM model: host persona = organizer persona of a PERSON (no host_id in DM); Personal DMs keyed by two persons; a Host transfer never moves history; reachability follows the CURRENT Host owner. Block = one canonical relationship; pair lock serialises block/unblock/send/create; Host edges severed through hosts.owner_user_id.
- Release preflight additions (not executed): this migration follows the 010 release unit (20261103120000..160000); capture host_members/host_member_invites rows whose Host owner differs from host_id, legacy Hosts (hosts.id = owner id) vs not, anon/authenticated privileges on blocks and dm_*, any production client using direct DML on those tables.
- Open owner decisions: D-023-Q1..Q5 (see TASK_RECORD). Next-task selection only (nothing started): JF-CLOSE-022 (only dependency-ready OPEN task, proven gallery-moderation ACL dead end); alternative: answer the 023 decisions first (unblocks 024/025).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/surface-first-20261003/TASK_RECORD.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/surface-first-20261003/INDEPENDENT_REVIEW.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/surface-first-20261003/SURFACE_INVENTORY.md

# HANDOFF - JF-CLOSE-023 owner-decision packet (2026-10-03)

- Sources: Platform b1ed5122ae2f7f40bbaa3f74ff95fb277d84b30a, Web 615e37abe89ed7bd12aa69728bd2e2240dbbabbf, Mobile 22f2a76c9a2328867cac52de7755dc9573b77ca9. 023 IN_PROGRESS, parent_verified=false, LOCAL_FUNCTIONAL_CLOSURE_RECORDED, owner acceptance PENDING.
- Release preflight (not executed): legacy Host-conversation class counts; ambiguous/orphan = blocker until reviewed remediation; migration hashes; dm_messages column grant; supabase_realtime publication must not include dm_messages; new clients require the stable-Host RPC signatures (no partially migrated traffic window); order after the 010 unit.
- Open owner decision: D-023-MGR. Next-task selection only (nothing started): JF-CLOSE-022.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-decisions-20261003/TASK_RECORD.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-decisions-20261003/AUTHORITY_SWEEP_023.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-decisions-20261003/LEGACY_HOST_CONVERSATION_RECONCILIATION.md ; C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-decisions-20261003/INDEPENDENT_REVIEW_MIGRATIONS.md

# HANDOFF - JF-CLOSE-023 D-023-MGR (2026-10-03)

- Sources: Platform 6f58384cd22d13974177ca00521fc82cf7098412, Web bbfc067a124e5ba5d055ba4a9ac82b451de60b08, Mobile 6239f4b7bfdab666ffab7c6ff5880a8d0b1a7b18. No open 023 owner decision remains. Next-task selection only: JF-CLOSE-022 (024/025 ready on 023 acceptance). Preflight addition: migration 20261106120000 orders after 20261105130000.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-decisions-20261003/MANAGER_DECISION_RECORD.md

# HANDOFF - JF-CLOSE-023 owner acceptance (2026-10-03)

- 023 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Next-task selection only: 022 recommended; 024 and 025 now dependency-ready. Production NOT_APPLIED; preflight items unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-023/owner-acceptance-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-022 (2026-10-03)

- Sources: Platform c328b3aa9d0d5ffd2a84e578160a6852f1da4dab, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile 0372763a28a2e68a5b3fea08fc6e2476454948f3. 022 LOCAL functional closure recorded; acceptance pending. Next-task selection only: 024 (preferred) or 025; neither started.
- Preflight additions: migrations 20261107120000/130000/140000 order after 20261106120000; check production ACL of host_moderate_media_v1 + restored RPCs, storage.objects policies + bucket public flag, event_media path shapes, realtime publication (RELEASE_PREFLIGHT_022.sql).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/surface-first-20261003/TASK_RECORD.md

# HANDOFF - JF-CLOSE-022 owner decisions (2026-10-03)

- Sources: Platform d20d18c25a10c2aeebfae3ff02296d40a18ddd83, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile 8b99d141d66c881232f3e1ff9b2c01078c5b340e. Next-task selection only: 024 preferred over 025; neither started.
- Preflight additions: RELEASE_PREFLIGHT_022.sql items 11-19 (invariant fingerprint, signed-access counts, reconcile counts, deploy order + worker, events rewrite window).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/surface-first-20261003/OWNER_DECISIONS_RECORD.md

# HANDOFF - JF-CLOSE-022 final hardening (2026-10-04)

- Sources: Platform ca443cc366e85f51def5eadee03ab778ce36b03e, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile 8b99d141d66c881232f3e1ff9b2c01078c5b340e. Next-task selection only: 024 preferred over 025; neither started. Handoff to 024: tombstone-keyed media/comment notification (R14-024).
- Preflight additions: RELEASE_PREFLIGHT_022.sql items 20-24 (hidden comments, soft-deleted Events, delete-outbox state, pre-image hashes, old-client behaviour).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/surface-first-20261003/FINAL_HARDENING_RECORD.md

# HANDOFF - JF-CLOSE-022 owner acceptance (2026-10-04)

- 022 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Next-task selection only: 024 recommended over 025 (both dependency-ready); neither started. Production NOT_APPLIED; preflight items unchanged (RELEASE_PREFLIGHT_022.sql 1-24).
- Handoffs: 024 tombstone-keyed media/comment notification; 027 Mobile unhide UI + strings; 028 R16 attach existence signal; release: provider reconciliation + provider-delete workers.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/owner-acceptance-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-024 (2026-10-04)

- Sources: Platform da0d8cad7ac1b24826a4981212fc80aadf49e3ca, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile 39070ee81d28df0368ed67432bffb431b85bd575. Next-task selection only: 025 (only dependency-ready task); not started.
- Preflight: RELEASE_PREFLIGHT_024.sql; webhooks/schedulers/secrets are Dashboard configuration (see local_work.release_preflight).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-024/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-024 owner decisions (2026-10-04)

- Sources: Platform e1d7902949acbeec2e6edbf1e22968cf190c1fab, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile a90bc77636e65360313b7b462bcf6c3d8110a9e0. Next-task selection only: 025 (only dependency-ready task); not started.
- Production blockers: Dashboard auth.users password webhook must be DISABLED; schedulers/webhooks/secrets (see RELEASE_PREFLIGHT_024.sql items 1-18).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-024/surface-first-20261004/OWNER_DECISIONS_RECORD.md

# HANDOFF - JF-CLOSE-024 Q6 (2026-10-04)

- Sources: Platform 7368dd014705a640765f16f30eb81e2ba7b04fba, Web 4c899917cfa02bdaa6fdcbe5baf21150fb08b4af, Mobile 2ca980f4e4363768b5cc4ca71a6968e1950f14dd. Next-task selection only: 025 (only dependency-ready task); not started.
- Handoff to 025: R24-9 hard-coded transfer review inbox review@join-folk.com; ops_media_is_ops() authority (with 028).
- Production blockers: Dashboard password webhook DISABLED, vault secret, trigger/pg_net verified, SMTP/templates/redirects, schedulers, webhooks, real Expo/Resend, deep-link domains.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-024/surface-first-20261004/Q6_RECORD.md

# HANDOFF - JF-CLOSE-024 owner acceptance (2026-10-04)

- 024 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Next-task selection only: 025 (only dependency-ready task); not started. Production NOT_APPLIED; OWNER_REPORTED_PRODUCTION_LEDGER_HEAD=20260917120027 remains a future preflight input only.
- Handoffs to 025: R24-9 transfer review inbox, ops_media_is_ops authority; to 027: wording/localization; to 028: Edge verify_jwt/Auth config review.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-024/owner-acceptance-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-025 (2026-10-04)

- Sources: Platform 4cf71ddb92c34b23be69354a61c31f2c896253d8, Web 4d936359b49a3805f160cd7b54ed28ee7b39ad0c, Mobile 109c126d1d5c01d0759e011582caa6ca47f0bfb7. Next-task selection only: no OPEN task is dependency-ready; JF-CLOSE-011 gates 014.
- Deploy prerequisites: TRANSFER_REVIEW_INBOX, TRANSFER_EMAIL_FROM, privacy-exports private bucket, ITEM10_EXPORT_LINK_TTL_SECONDS; run RELEASE_PREFLIGHT_025.sql.
- Residuals: R25-1 (028), R25-2 (039/027), R25-3 (005/release), R25-4, R25-5.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-025/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-025 decisions applied (2026-10-04)

- Sources: Platform 3066fd7c49fce01239911849100a7aabcfc4c07b, Web 4d936359b49a3805f160cd7b54ed28ee7b39ad0c, Mobile 109c126d1d5c01d0759e011582caa6ca47f0bfb7. Next-task selection only (011); not started.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-025/surface-first-20261004/OWNER_DECISIONS_APPLIED.md

# HANDOFF - JF-CLOSE-025 owner acceptance (2026-10-04)

- 025 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Next: JF-CLOSE-011 (selection only, not started). Production NOT_APPLIED.
- Residuals: 028 (session/MFA, verify_jwt/CORS, provisioning), 039 (ops_media_drafts), 027 (wording), 005/release; release config: TRANSFER_REVIEW_INBOX, TRANSFER_EMAIL_FROM, privacy-exports bucket, ITEM10_EXPORT_LINK_TTL_SECONDS.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-025/owner-acceptance-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-011 (2026-10-04)

- Sources: Platform 2f9519fcc68d31a2919b36209f5480ea111913da, Web 4d936359b49a3805f160cd7b54ed28ee7b39ad0c, Mobile f9bc7e51457a9be55cfcae179a0980c714d56e83. 014 is not dependency-ready until Owner accepts 011.
- Release: apply 20261115120000, run RELEASE_PREFLIGHT_011.sql before/after; released Mobile builds keep working through the supported legacy RPCs.
- Residuals: R11-1 (027), R11-2 (014/Owner), R11-3 (030), R11-4 (014/030), R11-5 (027), R11-6 (030).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-011/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-011 final (2026-10-04)

- Q1 closed; delta review clean; new residuals R11-7 (030), R11-8 (027). Awaiting Owner acceptance; 014 becomes locally ready only after it (013 accepted).

# HANDOFF - JF-CLOSE-011 owner acceptance (2026-10-04)

- 011 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). 014 is LOCAL dependency-ready (011 + 013 accepted); selection only, NOT started. Production NOT_APPLIED.
- Residuals: 027 (R11-1, R11-5, R11-8), 014/Owner (R11-2), 014/030 (R11-4), 030 (R11-3, R11-6, R11-7).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-011/owner-acceptance-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-014 (2026-10-04)

- Sources: Platform b9475ca23aa55732fbacde2ec26dda1738d38b6f, Web 3ebcad8576e8e235c12609e6ea055c9bafd078e6, Mobile f75de737135d178ce85f0774f22b031de8aaa727.
- Release: apply 20261116120000; run RELEASE_PREFLIGHT_014.sql before/after (note CLAIMED_GIFT_TICKET_LOST_SESSION for historic rows, R14-10); released Mobile builds keep working (old RPCs unchanged; seated gift now refused).
- Residuals R14-1..R14-14 routed (see CHECKLIST preserved_residuals_20261004). No OPEN task is dependency-ready; 015 still needs 002 D07.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-014/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-014 final (2026-10-04)

- Sources: Platform 5b50871ada581be8e688e5c0a0036204edda76f5, Web a5870693e05f25b5339894f06ff25d575db6aed0, Mobile eb89e2ce6c99e770d41b4d33f01b4be84298e7be.
- Release: apply 20261116120000, 20261117120000, 20261118120000 in order; run RELEASE_PREFLIGHT_014.sql before/after (historic Session-less claimed/manual tickets and seated-gift orders reported informational); seated-gift pending_payment orders created before deploy can still issue a seatless claim for up to the 15-minute hold (R14-16).
- Residuals R14-2..R14-17 routed (CHECKLIST preserved_residuals_20261004). 015 must handle ORDER_NOT_FOUND / draft Event on payment confirmation (R14-15). No OPEN task is dependency-ready; 015 still needs 002 D07.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-014/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-014 owner acceptance (2026-10-04)

- 014 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). No engineering task is dependency-ready; 015 still blocked by 002 (D07 financial decision). Nothing started.
- Release preflight: RELEASE_PREFLIGHT_014.sql before/after applying 20261116120000, 20261117120000, 20261118120000 (production NOT_APPLIED); R14 residuals routed unchanged (R14-15 -> 015 must handle ORDER_NOT_FOUND / draft Event on payment confirmation).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-014/owner-acceptance-20261004/TASK_RECORD.md

# HANDOFF - D07 Owner approval / JF-CLOSE-002 (2026-10-04)

- D07 OWNER_APPROVED (Stripe Connect behind a provider-neutral adapter, fee 0, EUR, cards + Apple/Google Pay, Host-owned manual full/partial refunds). Blocker JF002-B01-D07 RESOLVED; denominator FROZEN; 002 IN_PROGRESS/LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED, C3 VERIFY_PENDING, parent not VERIFIED.
- Next selection: JF-CLOSE-015 (not started). It must reconcile the existing order/payment schema, preserve 014 exactly-once, and prove the real Stripe sandbox lifecycle; legal review, secrets and live activation separate. Contract: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-002/d07-owner-decision-20261004/D07_CONTRACT.md
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-002/d07-owner-decision-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-015 (2026-10-04)

- State LOCAL_IMPLEMENTATION_READY_REAL_PROVIDER_SANDBOX_PENDING. Blocker: SECURE_CREDENTIAL_CHECKPOINT (STRIPE_SECRET_KEY test, STRIPE_WEBHOOK_SECRET Connect endpoint, PAYMENTS_RECONCILE_SECRET, JOINFOLK_PAYMENT_ENVIRONMENT=test) + Stripe CLI approval + interactive onboarding.
- Release: migration 20261119120000; run RELEASE_PREFLIGHT_015.sql; scheduler for payments-reconcile; widen events_status_check check against production shape first.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-015/surface-first-20261004/TASK_RECORD.md

# HANDOFF - JF-CLOSE-015 EXTERNAL HOLD (2026-10-04)

- Real provider gate HOLD_EXTERNAL_COMPANY_FORMATION / JOINFOLK_UG_NOT_YET_INCORPORATED; resume November 2026 / after UG formation. Local implementation preserved; do not reopen.
- Resume checklist: UG formed -> Stripe account + Connect under UG -> secure local test creds + Stripe CLI approval -> onboarding checkpoint -> real sandbox scenarios (packet sections 8-26) -> ONE final bounded delta review -> LOCAL_FUNCTIONAL_CLOSURE_RECORDED. Related: JF-CLOSE-036 (HOLD-COMPANY) and JF-CLOSE-037 (HOLD-PAYMENTS-LIVE) are separate holds.
- Downstream 020/027/028/029/030 keep their 015 edge; no downstream started.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-015/external-hold-20261005/HOLD_RECORD.md

# HANDOFF - JF-CLOSE-018 (2026-10-04)

- State LOCAL_FUNCTIONAL_CLOSURE_RECORDED; C1/C2 LOCAL_CONTRACT_COMPLETE, C3 VERIFY_PENDING; Owner acceptance PENDING; parent NOT VERIFIED. Platform fc5ceaf6 / Web 8d2a9960 / Mobile 6825f9e5.
- Release: apply 20261120120000 (low-write window; non-concurrent index); run RELEASE_PREFLIGHT_018.sql (duplicate normalized handles -> OQ-3).
- Next: Owner acceptance of 018 (records only) -> JF-CLOSE-019 becomes the sole dependency-ready task. JF-015 stays HOLD_EXTERNAL_COMPANY_FORMATION.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-018/surface-first-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-018 owner decisions + final review (2026-10-04)

- OQ1/OQ2/OQ3 recorded; final delta review CLEAN_FOR_LOCAL_ACCEPTANCE; handle races 13/13; new proposed acceptance statement: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-018/surface-first-20261005/OWNER_ACCEPTANCE_STATEMENT_V2.md
- Release preflight unchanged: duplicate normalized handles expected 0 (non-zero -> D-018-OQ3); non-concurrent lower(username) index creation needs a controlled low-write window.
- Next: Owner acceptance of 018 (records only); then JF-CLOSE-019 becomes dependency-ready. JF-015 stays HOLD_EXTERNAL_COMPANY_FORMATION.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-018/surface-first-20261005/FINAL_DELTA_REVIEW.md

# HANDOFF - JF-CLOSE-018 owner acceptance (2026-10-04)

- 018 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Next-task selection only: 019 (dependency-ready); not started. 015 untouched (HOLD_EXTERNAL_COMPANY_FORMATION).
- Residuals: production duplicate handles preflight + later repair decision; JF021 block/social; JF021/JF008 visibility helper; JF030 anon grants; JF006/JF021 username hints; controlled-window index creation; device/AT/crawler/production evidence -> release/JF027/JF031.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-018/owner-acceptance-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-019 (2026-10-04)

- State LOCAL_FUNCTIONAL_CLOSURE_RECORDED; C1/C2/D01-CORE LOCAL_CONTRACT_COMPLETE, C3 VERIFY_PENDING, UIUX-PUBLIC-VENUE NOT_RUN (027); Owner acceptance PENDING; parent NOT VERIFIED. Platform e9bc33c0 / Web 37c50579 / Mobile 6825f9e5.
- Release: apply 20261121120000 (CREATE OR REPLACE only, fingerprint-guarded); run RELEASE_PREFLIGHT_019.sql (transferred legacy Hosts C1/C2 = reservations that were exposed to former Owners before this migration: review access logs); ship Web before/with Platform is NOT required (Web fail-soft).
- Next: Owner acceptance of 019 (records only). No task is dependency-ready afterwards while 015 is HOLD_EXTERNAL_COMPANY_FORMATION; 026 CONFIG_BLOCKED. 020/027/028/029/030 wait on 015.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/surface-first-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-019 owner decisions (2026-10-05)

- LOCAL_FUNCTIONAL_CLOSURE_RECORDED re-established; acceptance PENDING; proposed statement V2 in OWNER_ACCEPTANCE_STATEMENT_V2.md.
- Release: apply 20261121120000 then 20261122120000 (fingerprint-guarded); preflight RELEASE_PREFLIGHT_019.sql (Q1 addendum lists active Venues of non-business Hosts = rows suppressed from public).
- No task dependency-ready; 015 hold gates 020/027/028/029/030.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/surface-first-20261005/OWNER_DECISIONS_ADDENDUM.md

# HANDOFF - JF-CLOSE-019 owner acceptance (2026-10-05)

- 019 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Dependency-ready OPEN tasks: NONE. 015 untouched (HOLD_EXTERNAL_COMPANY_FORMATION) and still gates 020/027/028/029/030; 026 CONFIG_BLOCKED.
- Residuals: R19-1 legacy Host id = Owner Personal id (release/data); R19-2 archived_at; R19-3 unclamped limit; R19-4 anon grants (JF028/JF030); R19-5 RLS/Venue policy; R19-6 stale identity-ia-v3 tests; R19-9 P4 retry error view (JF027). R19-7/R19-8 CLOSED.
- Release: apply 20261121120000 then 20261122120000 (fingerprint-guarded), RELEASE_PREFLIGHT_019; production NOT_APPLIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/owner-acceptance-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-015 real sandbox (2026-10-05)

- State LOCAL_FUNCTIONAL_CLOSURE_RECORDED; next step = Owner acceptance decision (proposed statement C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-015/real-sandbox-20261005/OWNER_ACCEPTANCE_STATEMENT.md).
- JF027: refund UI must keep Refund distinct from Cancel ticket; Dashboard seller-country input UX. JF025/JF028: derive unresolved obligations from commerce_refunds not anomaly.status.
- JF028/JF030/release: schedule payments-reconcile; RELEASE_PREFLIGHT_015.sql; migrations 20261119120000 and 20261123120000 on production-shape data; UG Stripe account revalidation incl. per-Host seller country.
- Future: governed provider-account replacement workflow for seller-country change.

# HANDOFF - JF-CLOSE-015 owner acceptance (2026-10-05)

- 015 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Dependency-ready OPEN tasks: JF-CLOSE-020, JF-CLOSE-028, JF-CLOSE-029. 026 CONFIG_BLOCKED.
- Production gates: PRODUCTION_STRIPE_UG_ACCOUNT_REVALIDATION_REQUIRED (UG account, KYC, keys, webhooks, per-Host seller country, smoke, scheduler, preflight, then live); payments-reconcile needs a real scheduler (JF028/JF030/release).
- JF027: Refund distinct from Cancel ticket (D-015-Q6/Q3). JF025/JF028: unresolved money from commerce_refunds, not late_success anomaly existence.
- Release: apply 20261119120000 then 20261123120000 on production-shape data with RELEASE_PREFLIGHT_015.sql; production NOT_APPLIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-015/owner-acceptance-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-020 (2026-10-05)

- LOCAL_FUNCTIONAL_CLOSURE_RECORDED; acceptance PENDING; proposed statement in OWNER_ACCEPTANCE_STATEMENT.md.
- Release: apply 20261124120000 (guarded); preflight RELEASE_PREFLIGHT_020.sql (incl. config item 7: public origin, AASA/assetlinks, store URLs, marketing redirect). Native device acceptance still required.
- Next selection: 028 (recommended) or 029; 027 after Owner acceptance of 020.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-020/surface-first-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-020 owner decisions (2026-10-05)

- LOCAL_FUNCTIONAL_CLOSURE_RECORDED re-established; acceptance PENDING; proposed statement V2 in OWNER_ACCEPTANCE_STATEMENT_V2.md.
- Release: apply 20261124120000, 20261125120000, 20261126120000 in order (fingerprint-guarded); RELEASE_PREFLIGHT_020.sql updated (fingerprints, divergence checks, Mobile EXPO_PUBLIC_WEB_ORIGIN https requirement, noindex until SEO gate).
- Next selection: 028 (recommended) or 029; 027 after Owner acceptance of 020.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-020/surface-first-20261005/OWNER_DECISIONS_RECORD.md

# HANDOFF - JF-CLOSE-020 owner acceptance (2026-10-05)

- 020 LOCAL_FUNCTIONAL_CLOSURE_ACCEPTED (records only). Dependency-ready OPEN tasks: JF-CLOSE-027, JF-CLOSE-028, JF-CLOSE-029. 026 CONFIG_BLOCKED.
- Release: apply exactly 20261124120000_public_event_projection_status_parity_v1.sql (manifest 115); 20261125120000_public_event_neutral_unavailable_and_public_lifecycle_v1.sql (manifest 116); 20261126120000_public_event_projection_divergent_draft_state_guard_v1.sql (manifest 117) in order; production NOT_APPLIED. Preflight: exact migration fingerprints/order (full filenames above); lifecycle-divergence counts (status vs event_state); canonical public origin; store URLs; marketing /e redirect; AASA/assetlinks; production SEO/crawler decision (D-020-OQ2).
- Residuals: R20-1 -> release/native; R20-3 -> JF021/JF023; R20-6 kept; R20-7 -> P4/JF027.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-020/owner-acceptance-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-028 review (2026-10-05)

- Findings attach to owners (no owner task state changed). Next repair selection: JF-CLOSE-012 (F028-01), then 014, 009, 022.
- Production gates unchanged; deployed verify_jwt, production ACL/storage/realtime remain NOT_PROVEN.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/run1/FINDINGS_REGISTER.md

# HANDOFF - JF-CLOSE-012 security repair (2026-10-05)

- Next: JF-CLOSE-028 fresh independent DELTA REVIEW of F028-01 and F028-13 (not another remediation). Then the next JF028 owner (014, 009, 022).
- Production: migration 20261127120000 NOT_APPLIED; run RELEASE_PREFLIGHT_012S.sql first (data-reconciliation gate, nothing auto-deleted). Mobile build must ship with the migration (old builds that upsert event_participants will get 403).
- Consumers: Mobile RSVP callers now use set_my_event_rsvp_v1. JF021/JF022/JF023 consumer SQL unchanged (regression outputs identical PRE/POST).

# HANDOFF - JF-CLOSE-012 security repair follow-up (2026-10-05)

- Next: JF-CLOSE-028 fresh independent delta review (F028-01, F028-13, OQ2 checklist self-claim, OQ1 gallery). Production: migrations 118 and 119 NOT_APPLIED; run RELEASE_PREFLIGHT_012S.sql first. Mobile build must ship with them (old builds get 403 on direct participant writes and show a Claim button that now fails for participants).
- Accepted JF012 behavior test PERS_participant_claim_unchanged is superseded by D-012S-OQ2 (replaced by OQ2_* checks).

# HANDOFF - JF-CLOSE-028 delta review (2026-10-05)

- Next: JF-CLOSE-012 security repair pass 3 (F028D-01: remove role-only scanner branch from get_event_gallery_v2 and _media_read_access_v1 via a forward migration; keep exact-Event manager; re-run JF022 media suites), then a fresh delta review of F028-13 + OQ1, then JF012 Owner re-acceptance.
- Not started: JF-CLOSE-014 (F028-02 P1) and the other JF028 remediation owners.
- Release gates unchanged: migrations 118/119 NOT_APPLIED; run RELEASE_PREFLIGHT_012S.sql; old Mobile builds break on participant writes (minimum-version / coordinated rollout).

# HANDOFF - JF-CLOSE-012 security repair pass 3 (2026-10-05)

- Next: fresh independent JF028 delta review (F028-13 media half, F028D-01, D-012S-OQ1; regression F028-01 / OQ2). Production: migrations 118, 119, 120 NOT_APPLIED; real Supabase Storage service run NOT_RUN.
- Accepted JF022 suite check RD-16 ("v2 scanner SC allowed") encodes the role-only scanner defect and is superseded by D-012S-OQ1 (now NOT_PARTICIPANT).
- Observation OBS-P3-01 (JF022-owned): event_media participant table policy does not exclude a viewer blocked BY the uploader (blocks RLS bl_select_own hides the row from the policy subquery); RPC/Storage predicate deny correctly.
- Mobile get_event_gallery_v2 callers: exact-Event Scanner now sees NOT_PARTICIPANT unless another canonical relation applies (presentation = JF027).

# HANDOFF - JF-CLOSE-028 delta review #2 (media half) (2026-10-05)

- Next ONE task: JF-CLOSE-012 OWNER REACCEPTANCE of the security repair delta (records-only; Owner). Not JF014. Afterwards re-read the live register; expected next remediation owner JF-CLOSE-014 (F028-02 P1).
- Routed to JF022 owner: OBS-P3-01 (blocks sub-select under viewer RLS in the event_media table policy), OBS-D2-01 (tickets has no authenticated SELECT policy).
- Release gates unchanged: migrations 118/119/120 NOT_APPLIED (apply in order; run RELEASE_PREFLIGHT_012S.sql before 118); old Mobile builds break on participant writes (minimum supported version / coordinated rollout); confirm production function owner.

# HANDOFF - JF-CLOSE-012 security delta Owner reacceptance (2026-10-05)

- Next ONE task (selection only, NOT started): JF-CLOSE-014 remediation of F028-02 (P1), computed from the live register (open P1: F028-02 JF014, F028-03 JF022, F028-04 JF009; queue 014 > 009 > 022).
- Release gates: PRODUCTION_PARTICIPANT_DATA_RECONCILIATION_REQUIRED (run RELEASE_PREFLIGHT_012S.sql; no auto cleanup); old-Mobile gate before migration 118 (enforced minimum version or coordinated rollout; no direct-DML bypass); migrations 118/119/120 NOT_APPLIED.
- Open: F028D-02 (Owner, JF021/022/023), F028D-03, OQ3 reject->declined residual (JF012 functional), OBS-P3-01/OBS-D2-01 (JF022), D-012S-OQ5 -> JF027. JF022 RD-16 = STALE_EXPECTATION_SUPERSEDED_BY_OWNER_DECISION.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-012/security-reacceptance-20261005/TASK_RECORD.md

# HANDOFF - JF-CLOSE-014 security repair F028-02 (2026-10-05)

- Next: fresh independent JF028 delta review of F028-02 (Platform 32dd635e, manifest 121). Production: migrations 118-121 NOT_APPLIED. Release preflight scripts/RELEASE_PREFLIGHT_014S.sql (READ ONLY).
- Release runbook decisions (Owner): pre-repair pending_payment orders of non-audience buyers (hold <= 15 min) can still be paid; open gift claims for out-of-audience recipients become unclaimable; historical tickets are NOT invalidated (PRODUCTION_PRIVATE_EVENT_TICKET_RECONCILIATION_REQUIRED if the preflight finds candidates).
- Accepted JF013 session-order suite assertion J_DRAFT_EVENT_ERROR (INVALID_STATUS for a non-Host buyer on a draft Event) is superseded by the neutral EVENT_NOT_FOUND.
- JF020 commerce020 probe: public CANCELLED Event + stranger buyer now answers EVENT_NOT_FOUND (was INVALID_STATUS); public ENDED keeps INVALID_STATUS.
- Routed observations: create_reservation_v2 has no audience predicate (JF013/JF028 reviewer); event_shared_with_active_host_member_v1 host id mismatch for stable-Host Events (JF020/JF009); get_event_ticket_products_v1 not share-group aware (Owner OQ-014S-2); get_claim_preview_v1 disclosure (P3).

# HANDOFF - JF-CLOSE-014 security follow-up D-014S-OQ4 (2026-10-05)

- Next: fresh independent JF028 delta review of F028-02 testing initial acquisition (121) AND deferred finalization (122). Production: migrations 118-122 NOT_APPLIED. Release preflight scripts/RELEASE_PREFLIGHT_014S.sql (READ ONLY; added FN_STATE_122, O2B, O2C, P2D).
- Rollout: pre-121 in-flight pending orders / requests of non-audience users can no longer become entitlements after 122 (provider success -> unallocated payment + anomaly + full refund obligation; direct confirm raises BUYER_NOT_ELIGIBLE; no new checkout). Historical VALID tickets are not touched (reconciliation stays an Owner decision).
- Open: F014S-N1 (get_my_tickets_v2 projects pending rows with protected Event details), membership-writer lock residual, F028-06 time-ended, F028-07, OQ-014S-2, OQ-014S-3 (JF-CLOSE-013 reservations).
- Edge: payments checkout creation now fails EVENT_NOT_SELLABLE for an ineligible buyer (Edge error mapping not re-read in this packet).

# HANDOFF - JF-CLOSE-028 delta review of F028-02 (2026-10-05)

- Next: JF-CLOSE-014 security repair pass 3 (F028D2-01: audience helper must not use ticket-derived rule 3 and must bind to the named user; claim/transfer lifecycle), then a fresh delta review of F028-02.
- Routed: F014S-N1 (JF014 projection), F028D2-02 (JF-CLOSE-013 reservation audience), F028D2-03 (members-only audience for stable-Host Events), Owner question OQ-028D2-1 (membership revoke vs finalization).
- Release gates unchanged: migrations 121/122 NOT_APPLIED; run RELEASE_PREFLIGHT_014S.sql read-only; reconciliation of exploit-era tickets/pending rows required.

# HANDOFF - JF-CLOSE-014 security repair pass 3 (2026-10-06)

- Next: JF-CLOSE-028 fresh independent delta review of F028-02 (reviewer is not the implementer); mandatory scenarios: ended Event gift and claim, ticket/participant/reservation bootstrap, named recipient vs auth.uid(), migration 121 and 122 regressions.
- Not repaired here: F014S-N1, F028-06, F028-07, F028-17, F028D2-02 (JF-CLOSE-013), F028D2-03, membership race OQ-028D2-1.
- Release gates unchanged: migrations 121/122/123 NOT_APPLIED; run RELEASE_PREFLIGHT_014S.sql read-only (now with FN_STATE_123 and T1C ended-Event query); reconciliation of historical tickets required.

# HANDOFF - JF-CLOSE-028 delta review #2 of F028-02 (2026-10-06)

- Next: JF-CLOSE-014 OWNER REACCEPTANCE of the security repair delta (records only); then re-read the live JF028 register and choose the highest-severity remaining remediation owner (expected F028-03 JF-CLOSE-022, F028-04 JF-CLOSE-009).
- Routed and unchanged: F014S-N1 / F028-06 / F028-07 (JF014), F028D2-02 (JF-CLOSE-013), F028D2-03, Owner question OQ-028D2-1.
- Release gates unchanged: migrations 121/122/123 NOT_APPLIED; run RELEASE_PREFLIGHT_014S.sql read-only (FN_STATE_123, T1C); reconciliation of exploit-era tickets/pending rows required.

# HANDOFF - JF-CLOSE-014 security delta owner reacceptance (2026-10-06)

- JF014 security repair delta INDEPENDENTLY_VERIFIED_AND_OWNER_REACCEPTED (records only). Parent not VERIFIED; JF028 not closed.
- Next: JF-CLOSE-009 repair of F028-04 (selection only, not started), then JF-CLOSE-022 for F028-03 (JF009 coupling). Fresh delta reviewer after each repair.
- Release gates: migrations 121-123 NOT_APPLIED; PRODUCTION_PRIVATE_EVENT_TICKET_RECONCILIATION_REQUIRED; run RELEASE_PREFLIGHT_014S.sql read-only; no automatic destructive cleanup.
- Open JF014 residuals routed unchanged: F014S-N1, F028-06, F028-07, F028-17, F028D2-02 (JF-CLOSE-013), F028D2-03, F028D2-04/OQ-028D2-1, OQ-014S-2.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-014/security-reacceptance-20261006/TASK_RECORD.md

# HANDOFF - JF-CLOSE-009 security repair F028-04 (2026-10-06)

- Next: JF-CLOSE-028 fresh independent delta review of F028-04 (reviewer is not the implementer): expiry/removal/demotion ceiling, provenance, Owner-rooted positive, Scanner downstream denial, invite-accept race, Host transfer continuity, direct-table bypass absence. Then JF-CLOSE-022 for F028-03 (JF009 coupling).
- Release gates: migrations 121-124 NOT_APPLIED; run RELEASE_PREFLIGHT_009S.sql read-only before/after; PRODUCTION_TEAM_GRANT_PROVENANCE_RECONCILIATION_REQUIRED (historical Staff rows unattributed, no auto cleanup).
- Open Owner questions: OQ-009S-4 (Owner capability update re-ratification), OQ-009S-5 (Manager-turned-Owner dependents), OQ-009S-6 (Manager adding capabilities to Owner-rooted Staff).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-20261006/TASK_RECORD_SEC.md

# HANDOFF - JF-CLOSE-009 security follow-up F028-04 (2026-10-06)

- Next: JF-CLOSE-028 fresh independent delta review of F028-04 (reviewer is not the implementer). Mandatory: fresh grants AND the in-place historical pre-124 upgrade; an ambiguous historical Staff row must not retain privileged authority after 125. Then JF-CLOSE-022 for F028-03 (JF009 coupling).
- Release gates: migrations 121-125 NOT_APPLIED; RELEASE_PREFLIGHT_009S2.sql (part 2 on a restored clone after 124 + 125); PRODUCTION_TEAM_GRANT_PROVENANCE_RECONCILIATION_REQUIRED = ambiguous historical Staff rows are inert until the Owner re-grants them (remove + governed invitation); no automatic cleanup.
- Test harness note: Staff seeded by raw INSERT (replica role or service role) has no provenance and is NOT effective after 125; seed Staff through the governed RPCs or as the Owner.
- Open Owner questions: OQ-009S-6 (Manager adding capabilities to Owner-rooted Staff), OQ-009S-8 (Owner-visible reconciliation list / one-click re-ratification).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-followup-20261006/TASK_RECORD_FOLLOWUP.md

# HANDOFF - JF-CLOSE-028 delta review #5 of F028-04 (2026-10-06)

- VERDICT: F028-04 REOPENED. Failing cases: (1) in-place hH - Manager removed before becoming Owner by transfer: Staff stays effective after 125 (F028D5-01, P1); (2) hV - owner changed with no transfer record: classified Owner-rooted, effective (F028D5-02, P2); (3) Owner raw PATCH revives closed Manager-rooted row when the grantor is valid again (F028D5-03, P3).
- Next: JF-CLOSE-009 repair of F028D5-01/02 (+ optional F028D5-03..06), then a fresh independent delta review of F028-04 (fresh grants AND in-place historical upgrade); then JF-CLOSE-022 for F028-03.
- Record and evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-04-20261006/INDEPENDENT_DELTA_REVIEW.md (before-copies of the ledger in ledger-before/).
- Release gates: migrations 121-125 NOT_APPLIED; apply 124+125 to a restored clone and run RELEASE_PREFLIGHT_009S2 Part 2; SHARE ROW EXCLUSIVE window; Owner re-grant workflow; stale repo suites (F028D5-04).

# HANDOFF - JF-CLOSE-009 security repair pass 3 for F028-04 (2026-10-06)

- State: F028-04 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW (F028D5-01/02/03 repaired in migration 20261205120000_historical_staff_grant_proof_model_and_closed_staff_rows_terminal_v1.sql, LF SHA-256 72E7A6506A2C468880CD7ACFE7CECAED731E15F67ECB809104847339189D9712, manifest 126, Platform ef76b542db67e8a20298a2901d2573c9b5942f67; Web/Mobile unchanged; production NOT_APPLIED for 121-126). NOT closed; JF-CLOSE-009 and JF-CLOSE-028 NOT VERIFIED; no Owner acceptance.
- New Owner decisions recorded: D-009S-OQ9 (continuity gap fails closed only when evidenced), D-009S-OQ10 (closed Staff rows are terminal). Candidate open: OQ-PASS3-A legacy (unattested) transfers - fail-closed default applied.
- Next: fresh review-only JF028 delta review of F028-04 incl. F028D5-01/02/03 on fresh, reapply and all in-place entry states; then JF-CLOSE-022 for F028-03.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-pass3-20261006/TASK_RECORD_PASS3.md ; root cause: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-pass3-20261006/ROOT_CAUSE_PASS3.md ; preflight: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-pass3-20261006/scripts/RELEASE_PREFLIGHT_009S3.sql ; before-copies of the ledger: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-pass3-20261006/records-before/.
- Release gates: inventory of ownership changes outside host_identity_transfers (preflight O2/O3, answer from operational records for every listed host) | apply 124+125+126 to a RESTORED CLONE of production and record the counts closed by 125 and by 126 (preflight Part 2 B5/B3) and review them with the Owner; unattested legacy transfers close Owner-rooted Staff of those hosts (Owner decision candidate OQ-PASS3-A) | quiet window for the host_members lock: migrations 125 and 126 each take SHARE ROW EXCLUSIVE with lock_timeout 5 s (preflight Q1); retry when aborted cleanly | service-seeded Staff inventory (preflight S1/S2) and every seeding job/fixture must carry explicit owner/manager provenance (replica mode or the governed path): the table CHECK refuses ACTIVE Staff without it | update the routed repo suites/fixtures that seed provenance-less Staff before CI gating (15 suites + tools/final-integrated-closure/JOINFOLK_INTEGRATED_FIXTURES.sql + tools/event-layout-core-v2/setup-lab.mjs + out-of-repo JF010 fixtures fx010/fxq) | Owner re-grant workflow / OQ-009S-8 (no client lists closed rows) | Web HostAccessContext.tsx:43 reads status only: a clock-lapsed row stays status active (no privileged effect); old clients fail closed, no minimum client version

# HANDOFF - JF-CLOSE-028 delta review #6 of F028-04 (2026-10-06)

- VERDICT: F028-04 REOPENED. Failing case: F028D6-01 (P2) Owner direct-table 3-step role flip revives closed Staff rows (also R1/R2 rows closed by 126). Next: JF-CLOSE-009 repair (guard must make closed Staff rows terminal across role changes, incl. lapsed rows), then fresh review. Gate: apply 126 with team/transfer writes paused (deadlock risk, retry).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-04-review6-20261006/INDEPENDENT_DELTA_REVIEW_6.md (before-copies in ledger-before/).

# HANDOFF - JF-CLOSE-009 security repair pass 4 for F028-04 (2026-10-06)

- State: F028-04, F028D5-03, F028D6-01, F028D6-02, F028D6-03 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW (migration 20261206120000_host_members_no_client_writes_and_closed_staff_rows_terminal_v1.sql, LF SHA-256 FEB113A987EF93876A5E204369900FC026BEE79A006DB605C485414050DA072C, manifest 127, Platform 042ea50c76babbdb45d0566aa9821d28cb65bfed; Web/Mobile unchanged; production NOT_APPLIED for 121-127). NOT closed; JF-CLOSE-009 and JF-CLOSE-028 NOT VERIFIED; no Owner acceptance.
- Owner decisions recorded: D-009S-OQ11 (no direct client writes on host_members), D-009S-OQ-PASS3-A (legacy unattested transfer fails closed), D-009S-OQ8 (re-ratification list + re-invite before production rollout; not built), D-009S-OQ6 second statement (recorded as D-009S-OQ6-A), D-028D6-06.
- Next: fresh review-only JF028 delta review of F028-04 incl. F028D5-01/02/03 and F028D6-01/02/03 (fresh chain 1..127, reapply, in-place 123->127 and a DB at 126 holding closed rows incl. R1/R2, over real PostgREST + JWT); then JF-CLOSE-022 for F028-03.
- Release gates: restored-clone run of 124-127 with closed counts | quiet window + retry for the host_members lock (127: ACCESS EXCLUSIVE, lock_timeout 5 s) and the 125/126 deadlock gate | OQ8 re-ratification list and re-invite before rollout | service-seed provenance inventory | no minimum client version found (56 source tips) | compare production ACL/policies with the migration pre-image.
- New routed observations: 45 other public tables hold TRUNCATE for anon/authenticated (P3, not HTTP-reachable); host_member_invites keeps other client write grants behind one PERMISSIVE deny policy; remove_host_member_v2 is a silent no-op on closed rows; role change of a lapsed Staff row now refuses CLOSED_STAFF_ROW_TERMINAL.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/security-repair-pass4-20261006/TASK_RECORD_PASS4.md ; root cause: .../ROOT_CAUSE_PASS4.md ; service_role boundary: .../SERVICE_ROLE_BOUNDARY.md ; routed items and gates: .../ROUTED_AND_GATES.md ; before-copies of the ledger: .../ledger-before/ ; after-copies: .../ledger-after/

# HANDOFF - JF-CLOSE-028 delta review #7 of F028-04 (2026-10-06)

- VERDICT: CLOSED. F028-04, F028D5-01, F028D5-02, F028D5-03, F028D6-01, F028D6-02, F028D6-03 = INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE (Platform 042ea50c, migration 127 LF SHA-256 FEB113A987EF93876A5E204369900FC026BEE79A006DB605C485414050DA072C, manifest 127; Web c39482ff / Mobile b98df0dc unchanged; production NOT_APPLIED for 121-127). This is an independent review, NOT Owner acceptance; JF-CLOSE-009 and JF-CLOSE-028 NOT VERIFIED; F028-03 stays OPEN P1.
- New findings (not fixed): F028D7-01 P3 drift pinning ignores policy expressions; F028D7-02 P3 host_member_invites client write grants behind one deny policy; F028D7-03 P4 loosened V3 test assertions.
- Next: Owner security delta re-acceptance of the JF-CLOSE-009 pass-4 delta (Owner action; not performed here); then JF-CLOSE-022 for F028-03 (P1).
- Release gates: restored-clone run of 124-127 | quiet window + retry for the 127 lock (waits behind a held transaction, aborts cleanly after 5 s, re-apply works) and the 124-126 deadlock gate | OQ8 re-ratification list and re-invite before rollout | production preflight incl. policy expressions (F028D7-01) | service-seed provenance inventory | no minimum client version found | R-A TRUNCATE on 45 other tables.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-04-review7-20261006/INDEPENDENT_DELTA_REVIEW_7.md (before-copies of the ledger in ledger-before/).

# HANDOFF - JF-CLOSE-009 security delta owner reacceptance for F028-04 (2026-10-06)

- D-009-SECURITY-DELTA-OWNER-REACCEPTANCE-F028-04 OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 042ea50c / Web c39482ff / Mobile b98df0dc. F028-04, F028D5-01/02/03, F028D6-01/02/03 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. JF009 and JF028 NOT VERIFIED.
- Open JF028 P1: F028-03 (JF-CLOSE-022, JF009 coupling) only. Counters recomputed: P1 1, P2 15 (ledger had 14; +F028D-02), P3 29, P4 12. Next task NOT chosen (Owner selects).
- F028D7-01: ACCEPTED_NOT_A_REOPEN, open P3 (JF009); production catalog preflight must compare host_members policy expressions with the canonical image and stop on any difference.
- Gates (migrations 124-127, PRODUCTION NOT_APPLIED for 121-127): G1 restored-clone run of migrations 124-127 with the closed-row counts reviewed by the Owner; G2 preflight O2/O3/O5 answered from operational records; G3 catalog preflight including policy EXPRESSIONS (F028D7-01), policy set, grants and default privileges of host_members and host_member_invites against the canonical 127 image; stop on any difference; G4 quiet window, retry procedure and paused team/transfer writes for the host_members locks (127 ACCESS EXCLUSIVE lock_timeout 5 s; F028D6-05 deadlock gate for 124-126); G5 D-009S-OQ8 re-ratification list and re-invite flow available before rollout (not built); G6 service-seed provenance inventory (jobs inserting Staff without owner/manager provenance fail the CHECK); G7 store binaries not inspected for direct host_members writes (none found in Web/Mobile source tips).
- Routed test debt before any Ring 3 run (owner JF009 tests): 15 repo suites + 2 non-repo seeders seed Staff without provenance; stale-red suites; F028D7-03 loosened V3 assertions.
- Open routed unchanged: F028D5-05, F028D5-06, F028D6-04, F028D6-05, F028D6-06 (accepted), F028D7-02, F028D7-03, R-A, R-B, R-C, R-D.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-009/owner-security-delta-reacceptance-20261006/OWNER_REACCEPTANCE_RECORD.md

# HANDOFF - JF-CLOSE-022 security repair for F028-03 (2026-10-06T15:49:02.000Z)

- F028-03 (P1) = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW (implementer; NOT closed) at Platform 79b6767db5a5f5db37bd71db72feaa59891610ff / Web 9e18b0d4d436f863e18d865647dcabeb2bdc1d04 / Mobile b98df0dc14a9dc0c079d2f7e0b56356e218a1b09; migration 128 20261207120000_posters_storage_authority_follows_attached_host_event_v1.sql (LF SHA-256 AF463C14947DFD9BF56F11350B64CED34A4166113E7131698F27E90D5A8A260A), manifest 128, predecessor 127. D-022S-1..4 recorded verbatim. JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-128.
- Next: fresh review-only JF028 delta review of F028-03 (reviewer is not the implementer): fresh chain 1..128, reapply, a 127 database in place holding objects from real flows (removed / demoted Manager, former Owner, promoted Manager, Staff, non-member, unresolvable), real Storage API + PostgREST + real JWTs, the authority matrix and the attach doors, races. Selection only; nothing started.
- Gates (NOT done): production storage policy + bucket preflight incl. expressions (RELEASE_PREFLIGHT_022S.sql 1-3); inventory of attached objects whose uploader is no longer authorised and of unresolvable references (4a-4g); lock/quiet window; no minimum client version; storage schema exposure; apply role; restored-clone dry run; coordinate with account deletion (R22S-3).
- Routed: R22S-1 event-videos legacy (P3), R22S-2 venue buckets (P3), R22S-3 account deletion vs referenced posters (P2), R22S-4 client TRUNCATE on storage.objects (P3), R22S-5/6 client false-success helpers (P3), R22S-7..12 (P4).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/security-repair-20261006/TASK_RECORD.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-028 delta review 8 of F028-03 (2026-10-06)

- VERDICT: REOPENED (Platform 79b6767db5a5f5db37bd71db72feaa59891610ff, migration 128 LF SHA-256 AF463C14947DFD9BF56F11350B64CED34A4166113E7131698F27E90D5A8A260A, manifest 128; Web 9e18b0d4d436f863e18d865647dcabeb2bdc1d04, Mobile b98df0dc14a9dc0c079d2f7e0b56356e218a1b09; production NOT_APPLIED for 121-128). This is an independent review, NOT Owner acceptance.
- New finding F028R8-01 (P1): the migration's own URL parser (_posters_object_path_v1) does not recognise certain percent-encoded / backslash spellings that the real Storage API still serves as the real object; the attach guard and the storage-authority function both fall back to the pre-128 uploader-keyed rule for those spellings. Reproduced end-to-end (real GoTrue + Storage API + PostgREST): a current Manager attaches using such a spelling, is removed, then overwrites/deletes the still-live public poster.
- E1-E3, E5-E9: PASSED. E4: FAILED (the finding above). R22S-1 (event-videos): NOT_REACHABLE (already fixed). R22S-2 (venue-posters/venue-media): dead write policy, not exploitable by any actor (functional defect, routed separately, not a reopen trigger). R22S-3 (account deletion): executed as a real flow for a removed Manager; live attached poster unchanged before/after; not a reachable destructive route. R22S-4: not HTTP-reachable (storage schema not exposed via PostgREST).
- Next: repair F028R8-01 (normalise/decode consistently with the real Storage API, or re-derive the stored URL server-side rather than trusting the client string) and re-review before any Owner acceptance of F028-03.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-03-review8-20261006/INDEPENDENT_DELTA_REVIEW_8.md (before-copies of the ledger in ledger-before/).

# HANDOFF - JF-CLOSE-022 security repair pass 2 for F028-03 / F028R8-01 (2026-10-06T18:23:34.000Z)

- F028-03 (P1, reopened by delta review 8) and F028R8-01 (P1) = **REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW** (implementer record; NOT closed) at Platform 5cfb6593a437fe9daef30dc981b90a193ca15ff5, Web 9e18b0d4d436f863e18d865647dcabeb2bdc1d04 (unchanged), Mobile c58f1a0bf8b0c49bf9f666c1e34f2888fa1517a7; migration 20261208120000_posters_objects_immutable_for_client_roles_attach_allowlist_v1.sql (LF SHA-256 616FB0A591D0298BBC25E14EC60DA4C791772F7BFDBFDEEE722DD37C9D036C41), manifest 129, predecessor exactly 128; migrations <= 128 byte-unchanged. D-022S-6 recorded verbatim (posters objects immutable for client roles) and D-022S-5. JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-129.
- What it does: no client UPDATE / DELETE policy for the posters bucket (none replaces the 128 ones); client INSERT only for a new object in the own folder at a name nothing references (live, dangling or spelled); a BEFORE UPDATE trigger on storage.objects refuses any change of an existing posters object by every role (the Storage API's privileged completion made RLS alone insufficient: signed upsert URL, slow upload and concurrent uploads overwrote a live poster after removal on the first draft); the attach column accepts only NULL / '' / unchanged / the canonical public posters URL of this project / the named legacy `file:///` shape, everything else refused; existing rows untouched; no object row touched.
- Evidence [EXEC]: PRE (review-8 exploit, 4 spellings) vulnerable; fresh chain 1..129, reapply no-op, 45/45 refusals (126 / 127 databases, 30 mutations of 128, 15 of 129), in-place C with real-flow objects (18 object rows and 23 event rows byte-identical); POST matrix 2268 cells 0 violations, 228 spellings 0 wrong, 4104 planted-row calls 0 changes, 129 SQL-role statements 0 failures, squatting 0, races and TOCTOU clean, client SDK 17/17, behaviour suites 139/0 (F028-03, updated) and 118/0 (new).
- Client: Web no change; Mobile `freshPosterObjectName` at both upload sites (the same-version retry used to overwrite in place); minimum-version gate recorded for released Mobile builds.
- **New routed finding R22T-4 (proposed P1, executed, NOT fixed here): the same Storage-API completion weakness lets a removed Manager overwrite a live `event-videos` poster video through a signed upsert URL minted while authorised (500 -> 700 bytes); event-media / venue buckets NOT_RUN. R22S-1 (excluded by this task) was rated NOT_REACHABLE by review 8 for direct requests only.** Other routed: R22T-1 (P3, REQUIRED BEFORE PUBLIC LAUNCH: service-side cleanup of unreferenced poster objects), R22T-2 (P4: poster_config / poster_config_v1 / poster_video_thumb_url can carry references; no public renderer; not fixed), R22T-3 (P3: Mobile stores a device-local file:// URI in poster_snapshot_url).
- Counters recomputed from the register (old -> new): open_p1 1 -> 3 (F028-03, F028R8-01, R22T-4 proposed); open_p2 15 -> 15; open_p3 29 -> 35 (+R22S-2, -4, -5, -6, R22T-1, R22T-3); open_p4 12 -> 19 (+R22S-7..12, R22T-2).
- Next: fresh review-only JF028 delta review of F028-03 / F028R8-01 (not the implementer): fresh chain 1..129, reapply, a 128 database in place with real-flow objects, real Storage API + PostgREST + JWTs, the immutability matrix incl. signed upsert URLs / slow uploads / concurrent uploads, the spelling set, squatting, races; and a rating of R22T-4. Selection only; nothing started.
- Gates (NOT done): production preflight RELEASE_PREFLIGHT_022S2.sql items 1-3 incl. expressions; the project base derived from item10_storage_path_v1 must equal what the clients store; inventory of poster_snapshot_url values outside the allowlist (squat / attach cost grows with their number: stop above about 10,000) and of dangling references; apply role must own storage.objects; lock and quiet window; minimum Mobile version; restored-clone dry run with the production Storage API version; the routed cleanup job before public launch; decide R22T-4 before any Ring 3 / production rollout.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/security-repair-pass2-20261006/TASK_RECORD_PASS2.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-022 security repair pass 3 for R22T-4 and siblings (2026-10-06T19:41:35.000Z)

- **F028-03, F028R8-01, R22T-4 (proposed P1) and the siblings fixed here (R22T-5 proposed P1, R22T-6 / R22T-7 / R22T-8 proposed P2, R22T-9 proposed P3) = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW** (implementer record; NOT closed) at Platform cb71fe8ecb2f991bf7eabb62648e4fd47f7c0662, Web 9e18b0d4d436f863e18d865647dcabeb2bdc1d04 (unchanged), Mobile 1a61ef06c256a63da65ce41f6a901da89813d2fe; migration 20261209120000_shared_media_objects_immutable_for_client_roles_attach_guards_v1.sql (LF SHA-256 6621646073162DE7561DD12BDFF69891B00BC2D0CF9E272B509DABE7ED9E3576), manifest 130, predecessor exactly 129; migrations <= 129 byte-unchanged. D-022S-7 recorded verbatim. JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-130.
- What it does: the five client UPDATE / DELETE policies of the shared-media buckets are dropped and not replaced; ONE table-level BEFORE UPDATE rule covers posters, event-media, event-videos, venue-posters and venue-media for every role (bucket, name, version, metadata, user_metadata, owner, owner_id; the Storage API's privileged completion included) and replaces the 129 posters trigger; a table-level BEFORE INSERT rule refuses a NEW object at a path an existing reference names (event-media, event-videos, venue-posters, venue-media); allowlist attach guards for the free-text path references events.poster_video_path, venues.poster_image_path, venue_media.storage_path (canonical shape bound to this Event / Venue, object exists; event-videos: and uploaded by the caller). Personal bucket avatars, relic-assets and privacy-exports untouched. No object or reference row touched.
- Evidence [EXEC]: Phase 1 PRE on 129: event-videos, event-media, venue-posters, venue-media VULNERABLE (posters NOT_VULNERABLE = the 129 control; TUS NOT_VULNERABLE; R22S-2 "dead venue policy" NOT confirmed: alive for legacy-bound Hosts); PRE matrix 130 / 1460 violations, attach doors 104 wrongly accepted, creation-squat 20 / 25 failed. POST: Phase 1 all NOT_VULNERABLE / NOT_REACHABLE; matrix 1460 cells 0 violations; planted objects 1664 calls 0 changes; squat 25 / 25 refused; attach doors 10 / 0 failures; positive controls 79 / 79; races 12 / 12; client check 23 / 23; behaviour suite 156 / 0 (93 / 117 on 129). Proofs: A fresh chain 1..130 (in-place catalog == fresh catalog, 0 differing lines), B reapply no-op + 126 / 127 / 128 refused + 73 / 73 mutations refused, C in place twice (rows byte-identical: 53 and 1950 objects).
- Client: Web no change; Mobile orphan cleanup no longer reports a refused client remove() as OBJECT_REMOVED (`event-media-removal-result.v1.ts`); minimum-version gate recorded. Consequence to know: every replace / clear / moderation delete / user delete now leaves the Storage object until the routed cleanup job R22T-1 (now covering all five buckets) exists; Web shows its honest "removal pending" notice on every moderation delete.
- New findings registered (proposed, awaiting independent rating): R22T-5 (P1 event-media), R22T-6 (P2 venue-posters), R22T-7 (P2 venue-media), R22T-8 (P2 free-text path references), R22T-9 (P3 creation-squat at legacy dangling references). R22S-2 correction appended (the venue write policies are alive for legacy-bound Hosts).
- Counters recomputed from the register (old -> new): open_p1 3 -> 4, open_p2 15 -> 18, open_p3 35 -> 36, open_p4 19 -> 19.
- Next: fresh review-only JF028 delta review of F028-03 / F028R8-01 / R22T-4..R22T-9 (not the implementer): fresh chain 1..130, reapply, a 129 database in place with real-flow objects in every shared-media bucket, real Storage API + PostgREST + JWTs, the per-bucket immutability matrix incl. signed upsert URLs minted before removal / transfer, slow uploads, concurrent uploads, resumable writes, the attach doors, creation-squat, races, the production Storage API version, and ratings. Selection only; nothing started.
- Gates (NOT done): all pass-2 gates; RELEASE_PREFLIGHT_022S3.sql (policy set pin with expressions, guarded bodies, triggers on storage.objects, bucket configuration, per-bucket reference inventories incl. dangling references, apply role); **production Storage API version check + mandatory restored-clone run with that image**; minimum client versions; retention / privacy decision until R22T-1 exists; wait one signed-upload-URL lifetime after the apply; decide R22T-5..9 ratings before any Ring 3 / production rollout.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/security-repair-pass3-20261006/TASK_RECORD_PASS3.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-028 delta review #9 of F028-03 (2026-10-06)

- VERDICT: REOPENED. F028-03 and R22T-9 reopened (R9-1 posters creation squat; R9-2 aliased legacy spelling). Independently verified closed by migration 130 (LF SHA-256 6621646073162DE7561DD12BDFF69891B00BC2D0CF9E272B509DABE7ED9E3576, manifest 130, Platform cb71fe8e, Web 9e18b0d4 / Mobile 1a61ef06 unchanged since their reviews): F028R8-01, R22T-4, R22T-5, R22T-6, R22T-7, R22T-8. Independent review, NOT Owner acceptance; production NOT_APPLIED for 121-130; JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED.
- New findings (not fixed): R9-1 P2, R9-2 P2, R9-3 P2 (account deletion fails globally on one legacy out-of-allowlist reference), R9-4 P2 (deletion exposure; Owner decision), R9-5 P3; R22S-2 re-rated P2.
- Next: JF-CLOSE-022 repair pass 4 (R9-1 table-level rule for posters with the normalised comparison, R9-2, preflight corrections, R9-3 evaluability scan; Owner decisions R22T-1 / standalone photos / signed-URL lifetime), then a fresh JF028 delta review. Owner re-acceptance of the 129/130 delta is NOT requested yet.
- Release gates: repair R9-1 (and R9-2) in a forward migration, fresh delta review; migrations 121-130 stay NOT_APPLIED | production preflights 022S2 and 022S3 read-only on a restored clone and on production: policy set md5 e1354a46 (post-129), project base of item10_storage_path_v1 = the real project URL (unmaterialised function refuses every poster attach), bucket public flags and limits of all eight buckets (NOT_PROVEN here), OTHER_SHAPE = 0 and dangling = 0 (clear or normalise first), item10-evaluability scan of every reference column (R9-3) | quiet window + retry for ACCESS EXCLUSIVE on storage.objects; documented operator bypass and a restored-clone rehearsal for a Storage API upgrade that rewrites row identity columns (the immutability trigger would refuse it) | service-side cleanup job for all five buckets BEFORE public launch (R22T-1 / R9-4) with an Owner decision on standalone photos and on a maximum signed-URL lifetime for private media | minimum client version decision for Mobile builds that upload fixed poster names / legacy video removal (they now get errors); Web deploy | venue media for team-managed Hosts (R22S-2, P2 functional) before launch relies on venue galleries
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-03-review9-20261006/INDEPENDENT_DELTA_REVIEW_9.md (before-copies of the ledger in ledger-before/).

# HANDOFF - JF-CLOSE-022 security repair pass 4 for F028-03 / R9-1 / R9-2 / R22T-9 (2026-10-06T23:41:21.000Z)

- **F028-03, R9-1, R9-2, R22T-9 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW** (implementer record; NOT closed) at Platform 9116e6b965d08028d714fc0bfd8b643cb47d1e1f, Web 20b6e63f1565f31e4c0335c9236954422f29fe46 (comment-only), Mobile 1a61ef06c256a63da65ce41f6a901da89813d2fe (unchanged); migration 20261210120000_shared_media_object_names_are_single_use_tombstones_normalised_reference_check_v1.sql (LF SHA-256 758A298D1719CBC940D18F60151424375AC119174E62C939154CBB8869B5DFF9), manifest 131, predecessor exactly 130; migrations <= 130 byte-unchanged and not altered. D-022S-9 recorded verbatim (built), D-022S-8 recorded verbatim (NOT built). JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-131.
- What it does: one AFTER INSERT table-level rule on storage.objects for posters, event-media, event-videos, venue-posters and venue-media refuses a new object at a name that is tombstoned, exactly referenced, or referenced in any other spelling (129 normal form over the five reference columns + city_catalog; an uncertain reference blocks its whole bucket); a durable append-only tombstone store written by an AFTER DELETE trigger for any role; canonical dangling references tombstoned at the first apply; six indexes; pre-image guard incl. the 127 host_members grants. No object row and no reference row touched.
- Evidence [EXEC] (real Storage API v1.77.0, real JWTs): PRE on 130: R9-1 and R9-2 reproduced; creation matrix 112 cells / 896 attempts = 41 creations. POST on 131: 112 cells / 896 attempts = 0 creations, 0 live-object changes; attach-vs-delete race + pre-minted URL 36 / 36 refused; two-session commit race 8 / 8 refused (control 4 / 4 created); positive controls g7 32 / 32 and g8 18 / 18; proofs A (fresh chain, catalog diff 24 added / 0 removed), B (reapply no-op; 22 mutated 130 + 10 of 13 mutated 131 databases refused; 3 tombstone-store ACL / RLS drifts healed by the reapply), C (in place, 10 tables byte-identical; 27 tombstones backfilled; every dangling reference blocked). Timing at 302k events / 331k objects: 0.2-0.4 ms per upload with no unclassified reference, 223-273 ms with 2,796 exotic ones (pass-2 worst case), 370-441 ms with 5,000, apply 13.5 s. Regression: F028-03 139/0, 129 118/0, 130 156/0 unchanged in result; 131 suite 171/0; contract tests 9 / 8 / 7 / 5; authority validator PASS 914 tests / 131 migrations.
- R9-5: F028-03 suite header corrected (C3, C6, C7 need >= 130); preflight 4d corrected (RELEASE_PREFLIGHT_022S2_corrected_pass4.sql); stale Web comment corrected (comment only); item10-evaluability scan added to the new RELEASE_PREFLIGHT_022S4.sql.
- Counters recomputed from the register (old -> new): open_p1 1 -> 1, open_p2 20 -> 20, open_p3 34 -> 34, open_p4 19 -> 19 (nothing closed, no new finding).
- Routed (not built): D-022S-8 physical deletion + the Mobile false-success in deleteOwnedMedia / removePosterVideo (next task, required before release candidate); R9-3 (JF-CLOSE-008 + preflight scan); R22S-2 (JF-CLOSE-019 with JF-CLOSE-022); R22T-2, R22T-3, the F028-04 family, other open P2s, UI polish.
- Next: fresh review-only JF028 delta review of F028-03 / R9-1 / R9-2 / R22T-9 (not the implementer): fresh chain 1..131, reapply, a 130 database in place with live / dangling / aliased references and service-deleted names in every shared bucket, real Storage API + PostgREST + JWTs, creation at referenced and tombstoned names for every actor and upload path (incl. S3, not run here), the delete-versus-insert race, timing at scale, preflight 022S4. Selection only; nothing started.
- Gates (NOT done): all earlier gates; RELEASE_PREFLIGHT_022S4.sql on a restored clone and on production (uncertain references = 0, scan set below about 10,000 exotic values, item10-evaluability = 0); **record the tombstone backfill count and the dangling / aliased reference inventory from the restored clone** before the apply; production Storage API version check + restored-clone rehearsal; service-side cleanup before public launch (D-022S-8); minimum client versions.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/security-repair-pass4-20261007/TASK_RECORD_PASS4.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-028 delta review #10 of F028-03 (2026-10-07)

- VERDICT: REOPENED. F028-03 (P1), R22T-9 and R9-2 reopened by the failing case R10-1: migration 131 (LF SHA-256 758A298D1719CBC940D18F60151424375AC119174E62C939154CBB8869B5DFF9, manifest 131, Platform 9116e6b9, Web 20b6e63f, Mobile 1a61ef06) blocks creation at referenced / tombstoned names for every clean name, arm and actor, but its normal form misses names with consecutive slashes and upper-case names whose reference percent-encodes an upper-case letter. R9-1 is independently closed (parent reopened). F028R8-01 and R22T-4..R22T-8 stay closed as review 9 left them.
- New findings (not fixed): R10-1 P2 data-conditional, R10-2 P4, R10-3 P4. Counters: open_p1 1, open_p2 20, open_p3 34, open_p4 21.
- Next: JF-CLOSE-022 repair pass 5 for R10-1 (lower-case the decoded form, keep or mirror consecutive slashes, extend the 131 suite with both classes through plain / signed / TUS / S3 and authority loss), then a fresh JF028 delta review. Owner re-acceptance of the 129 / 130 / 131 delta is not requested.
- Release gates: repair R10-1 in a forward migration (compare the lower-cased decoded form; keep consecutive slashes in the compared form or normalise the name the same way) and add class A / B (+ S3, TUS, signed URL, authority loss) to the 131-line behaviour suite, then a fresh independent delta review; migrations 121-131 stay NOT_APPLIED | production preflights 022S4 and the corrected 022S2 read-only on a restored clone and on production: policy md5 8fa80a09 / events 5a82787b, project base of item10_storage_path_v1 = the real project URL, items 4 / 4b / 4c (uncertain = 0) / 5 (record the backfill counts) / 5b / 6 (evaluability = 0); review the dangling and aliased inventory with the Owner before the apply | quiet window + retry for the locks (apply measured 0.6 s here), documented operator bypass and a restored-clone rehearsal for a Storage API upgrade that rewrites row identity columns | service-side cleanup / physical deletion (D-022S-8, R9-4 / R22T-1) before public launch; R9-3 account-deletion evaluability; R22S-2 venue media for team-managed Hosts; minimum client versions
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-03-review10-20261007/INDEPENDENT_DELTA_REVIEW_10.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-022 security repair pass 5 for F028-03 / R10-1 / R9-2 / R22T-9 (2026-10-07T09:15:09.000Z)

- **F028-03, R10-1, R9-2, R22T-9 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW** (implementer record; NOT closed) at Platform 2fc44bc2b58801c4cf1d0504806477eae76472da, Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 1a61ef06c256a63da65ce41f6a901da89813d2fe (both unchanged); migration 20261211120000_shared_media_references_must_be_canonical_for_every_writer_v1.sql (LF SHA-256 69CE3F1DF89F4AB921C6B46A0F57783082CAAB1AEDE54F1327BD0D49B97FB95C), manifest 132, predecessor exactly 131; migrations <= 131 byte-unchanged and not altered. D-022S-10 recorded verbatim (built). JF-CLOSE-022 and JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-132.
- What it does: five canonical predicates + five validated CHECK constraints bind every writer of the five reference columns (service_role and direct SQL included); a precondition refuses to apply while any non-canonical value exists (JF022S5_NONCANONICAL_REFERENCES_PRESENT, counts per column; nothing changes); an exact-name AFTER INSERT rule on storage.objects (all five buckets) that is complete without the 131 normal form; canonical dangling references tombstoned at the first apply; the reapply guard also pins the tombstone store owner / columns / CHECKs (R10-2). No object row and no reference row is touched by the migration. Reconciliation tooling (read-only listing, service-only audited per-row function) is separate and NOT run by the migration: tools/jf022-reference-reconciliation.
- Evidence [EXEC] (real Storage API v1.77.0, PostgREST, real JWTs): PRE on in-place 131: class A and class B creations reproduced (posters and event-videos; the reference served ATTACKER-BYTES). POST on 132: 637 write attempts by every role / door / direct SQL = 0 stored, 0 non-canonical rows; creation matrix 3,093 planned = 968 executed attacks with 0 creations, 2,114 legacy plants refused by the constraints, 11 skipped; with the 130 / 131 triggers disabled 224 / 224 refused (the 132 rule stands alone); positive controls g7 32 / 32 and g8 18 / 18; proofs A (fresh chain; in place = fresh), B (reapply no-op; 45 mutated databases refused, 3 ACL drifts healed), C1 (clean in place, rows byte-identical, 5 tombstones), C2 (60 legacy rows: designed refusal 12 / 12 / 12 / 12 / 12, per-row reconciliation 18 set + 42 clear with 60 audit records, then apply COMMIT, objects byte-identical). Regression: native suites 139 / 118 / 156 / 171 unchanged; new 132 suite 183 / 0; contract tests 38 / 38; validator PASS 920 tests / 132 migrations.
- R10-2: the reapply refuses a changed tombstone store owner, columns, primary key, bucket / source CHECK or an extra constraint (proof B). R10-3: exact manifest indexes in the 129 / 130 / 131 contract tests; preflight item A3 accepts http:// and https://; the corrected 022S2 inventory is folded into RELEASE_PREFLIGHT_022S5.sql (read-only); the implementer ledger-before was verified non-empty and hash-equal.
- Gates added: the non-canonical listing on a restored production clone first; if not zero, an Owner-approved reconciliation packet precedes the apply of 132. All earlier gates stand.
- Not built, routed: D-022S-8 / R9-4 / R22T-1 physical deletion and the Mobile false success (next task); R9-3 (JF-CLOSE-008 + preflight scan); R22S-2; R22T-2; R22T-3; the F028-04 family; client shape hygiene (Mobile file:// thumbnail URIs, Web venue poster extension) found by the writer inventory.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/security-repair-pass5-20261007/TASK_RECORD_PASS5.md

# HANDOFF - JF-CLOSE-028 delta review #11 of F028-03 (2026-10-07)

- VERDICT: REOPENED. Migration 132 (LF SHA-256 69CE3F1DF89F4AB921C6B46A0F57783082CAAB1AEDE54F1327BD0D49B97FB95C, manifest 132, Platform 2fc44bc2, Web 20b6e63f, Mobile 1a61ef06) holds up as a database mechanism (the 132 database mechanism verified on every executed database (constraints bind every non-superuser writer, predicates sound against the real Storage API, exact rule complete alone, 0 creations at referenced / tombstoned names in 2,272 + 84 S3 attacks); J1-J6, J8, J10-J12 passed), but the D-022S-10 rollout path fails: R11-1 (P2) the reconciliation function `set` attaches any existing object regardless of the row's authority (another owner's poster, a foreign-host URL, another user's private event-media object) and R11-2 (P2) the apply deadlocks with concurrent Storage uploads (15/15, clients get HTTP 500 during each attempt).
- States: F028-03 REOPENED (P1); R10-1, R9-2, R22T-9 REOPENED; R10-2 and R10-3 FIXED (verified); F028R8-01, R22T-4..R22T-8, R9-1 unchanged. New: R11-1 P2, R11-2 P2, R11-3 P3, R11-4 P3, R11-5 P3 (Web), R11-6 P4. Counters: open_p1 1, open_p2 22, open_p3 37, open_p4 20.
- Next: JF-CLOSE-022 repair pass 6 (R11-1, R11-2, R11-3, R11-4; R11-6 hygiene; R11-5 to the Web Dashboard), then a fresh JF028 delta review. Owner re-acceptance is not requested.
- Release gates: repair R11-1 (set only the row own decoded object, own namespace, project host, not attached elsewhere), R11-3, R11-4 and R11-2 (take all locks incl. storage.objects up front, or a maintenance window with Storage writes paused), then a fresh independent delta review; migrations 121-132 stay NOT_APPLIED | non-canonical listing and RELEASE_PREFLIGHT_022S5 read-only on a restored clone and then on production; an Owner-approved per-row packet if anything is non-canonical | confirm the production owner of events / venues / venue_media / event_media (a non-superuser owner such as postgres can drop the constraints; here supabase_admin owns them) | earlier gates stand: quiet window, operator bypass for a Storage upgrade, D-022S-8 deletion before launch, R9-3, R22S-2, minimum client versions
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-03-review11-20261007/INDEPENDENT_DELTA_REVIEW_11.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-022 security repair pass 6 (2026-10-07T12:03:42.000Z)

Implementer record. Not a review; not Owner acceptance; nothing closed.

## State

F028-03, R10-1, R9-2, R22T-9, R11-1, R11-2, R11-3 and R11-6 are `REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW`. JF-CLOSE-022 and JF-CLOSE-028 are NOT VERIFIED.

## Heads

- Platform ad45ea3e80d0bdf4a081b804ea041644e7922927: tools only, under `tools/jf022-reference-reconciliation/` and `tools/jf022-apply-runbook/`.
- Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 1a61ef06c256a63da65ce41f6a901da89813d2fe: unchanged.
- Manifest: 132. Migration 132 LF 69CE3F1DF89F4AB921C6B46A0F57783082CAAB1AEDE54F1327BD0D49B97FB95C: unchanged. No database rule changed.

## Built

- **Reconciliation tool 022S6 (D-022S-11):**
  - two actions only;
  - canonicalise only to the single existing same object, in the row's own namespace on the project base;
  - otherwise clear only;
  - the pass-5 tool is dropped and refuses to install.
- **Apply runbook** for 129-132 (`apply_022s_migration.sh`, `APPLY_RUNBOOK_022S.md`): all contended locks first, `storage.objects` first, `lock_timeout` 100 ms, unchanged migration bytes.
- **Preflight 022S6:**
  - A4 ids for all five columns;
  - A4b non-canonical rows only;
  - A4c off-base posters (D-028R11-4);
  - A2b owners;
  - A9 long transactions.

## Proofs (executed)

- **PRE:** R11-1 reproduced 3/3; R11-2 reproduced (3 deadlocks, 14 uploads HTTP 500).
- **Tool:** 85/85 checks; the 60-row database reconciled to 0 with the two actions only; 132 applied; objects byte-identical.
- **Apply:** 79 runbook applies under continuous uploads and reference writes:
  - 79 commits;
  - 35 clean aborts, each with the database unchanged;
  - 0 deadlocks;
  - 0 client HTTP 500;
  - max client wait 648 ms.
- **Raw 129:** 1 client HTTP 500 as deadlock victim.
- **Regression:**
  - 132 suite 183/0;
  - contract tests 38/38;
  - validator PASS 920/132.

## Open Owner questions

- **OQ-022S-P6-1:** a published Event with a dangling non-canonical poster. The database requires a poster; clients would render `''` safely.
- **OQ-022S-P6-2:** at synthetic 300k Events, 132 holds its locks for about 100 s. That exceeds the PostgREST timeouts, and under continuous load the runbook gives up cleanly.

## Routed

- **R11-5:** to the Web Dashboard task.
- **O-P6-1** (slow concurrent uploads at synthetic 300k scale, also without any apply; cause NOT_PROVEN): to the next review.

## Next

A fresh independent JF028 delta review of F028-03 / R10-1 / R9-2 / R22T-9 / R11-1 / R11-2 / R11-3 / R11-6, plus the two Owner answers.

## Release gates

All earlier gates stand, plus:

- 129-132 are applied only through APPLY_RUNBOOK_022S (direct session; first on a restored production clone, with the window recorded);
- preflight 022S6: A4 = 0 before 132; A4c reported; A9 = 0;
- confirm on production who owns events, venues, venue_media and event_media;
- OQ-022S-P6-1 and OQ-022S-P6-2 answered.

## Production

PRODUCTION NOT_APPLIED for migrations 121-132.

Record: `JF-CLOSE-022/security-repair-pass6-20261007/TASK_RECORD_PASS6.md`

# HANDOFF - JF-CLOSE-028 delta review #12 of F028-03 (2026-10-07)

- VERDICT: CLOSED (independent review, not Owner acceptance). Platform ad45ea3e changed tools only (9 files in tools/jf022-reference-reconciliation/ and tools/jf022-apply-runbook/); migration 132 LF SHA-256 69CE3F1DF89F4AB921C6B46A0F57783082CAAB1AEDE54F1327BD0D49B97FB95C unchanged, manifest 132; Web 20b6e63f and Mobile 1a61ef06 unchanged.
- Reconciliation 022S6: 47/47 attack cases passed: 29 canonicalise stored the same object (same bytes through browser/raw, direct/Kong, Web storage-js getPublicUrl, Mobile string URL, signed URL, download), 18 refused as required (other Host / user / venue object, foreign host, tombstoned, attached elsewhere, wrong object id, ambiguous, dangling); review 11 j7 cases refused; only canonicalise / clear; authority, audit, races passed; end-to-end 70 planted legacy rows: 1 published-dangling fixed by the Host normal flow, 69 reconciled (57 canonicalise, 57 same bytes; 12 clear), 69 audit rows, listing 0 rows, 132 committed through the runbook in 513 ms, storage.objects rows and bytes identical (103 objects).
- Apply runbook: 60/60 applies committed under uploads to five buckets + reference writers + slow writer + long reader (30 x 132, 10 each 129/130/131), 228 clean aborts with unchanged fingerprint, 0 deadlocks (server log 0), 0 HTTP 500 of 221,315 client calls, longest client wait 288 ms, lock-holding <= 599 ms; raw control 132 raw 45/45 attempts deadlocked, 9 client HTTP 500; 129 raw 7 deadlocks + 7 client HTTP 500; review-11 j9apply 15/15 deadlocked, 31 uploads HTTP 500; failure modes killed while acquiring and inside the body: unchanged, rerun commits; 2 instances x6: one apply + idempotent reapply; already at target exit 0; drift exit 2 unchanged; tampered bytes exit 5; non-canonical exit 2 unchanged; connection failure exit 2 (R12-1); 132 window 117.8 s at 300k Events + 30k event_media (synthetic, quiet); 42.4 s at 110k; 0.48-0.60 s on the real-flow databases.
- States: F028-03, R10-1, R9-2, R22T-9, R11-1, R11-2, R11-3, R11-6 = INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE; F028R8-01, R22T-4..R22T-8, R9-1 unchanged INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE; R11-4, R11-5 open P3. New: R12-1 P4, R12-2 P4. Counters: open_p1 0, open_p2 18, open_p3 36, open_p4 21.
- Next: Owner security-delta re-acceptance of JF-CLOSE-022 (F028-03 family; records only, not requested by this review), then the next JF-CLOSE-022 task (D-022S-8 / R9-4 / R22T-1 physical deletion and the Mobile false success).
- Release gates: migrations 129-132 only through tools/jf022-apply-runbook/apply_022s_migration.sh against a direct session; RELEASE_PREFLIGHT_022S6 read-only on a restored production clone, then production: A4 = 0 in every column before 132, A9 = 0 at apply time, A2b owners recorded, A4c reported (accepted P3 D-028R11-4) | measure first (Owner answer OQ-022S-P6-2 as stated in the review packet): the 132 window on a restored production clone; apply at low traffic through the runbook only if below the client timeouts (PostgREST 8 s, anon 3 s, Storage pool 30 s), otherwise in a short announced maintenance window; measured here 117.8 s at 300k synthetic Events (42.4 s at 110k) | any non-canonical row: Owner-approved per-row packet with the 022S6 plan (canonicalise the shown object id or clear); a published Event the plan cannot reconcile is fixed by the Host through the normal flow (OQ-022S-P6-1 = A as stated in the packet) | earlier gates stand: quiet window, operator bypass for a Storage upgrade, D-022S-8 deletion before launch, R9-3, R22S-2, minimum client versions; PRODUCTION NOT_APPLIED for 121-132
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-F028-03-review12-20261007/INDEPENDENT_DELTA_REVIEW_12.md (before-copies of the ledger in ledger-before/, after-copies in ledger-after/).

# HANDOFF - JF-CLOSE-022 security delta owner reacceptance for F028-03 (2026-10-07)

- D-022-SECURITY-DELTA-OWNER-REACCEPTANCE-F028-03 OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform ad45ea3e / Web 20b6e63f / Mobile 1a61ef06 (migrations 128-132 + pass-6 tools). F028-03, F028R8-01, R22T-4, R22T-5, R22T-6, R22T-7, R22T-8, R22T-9, R9-1, R9-2, R10-1, R11-1, R11-2, R11-3, R11-6 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. JF022 and JF028 NOT VERIFIED.
- Owner answers: D-022S-OQ-P6-1 = A (Host replaces the poster; no rule change); D-022S-OQ-P6-2 = MEASURE_ON_RESTORED_CLONE_FIRST.
- JF028 open P1 0. Counters recomputed: P1 0, P2 18, P3 36, P4 21 (unchanged). Next task NOT chosen (Owner selects).
- Recorded next JF-CLOSE-022 work item: D-022S-8 DELETE_MEANS_PHYSICALLY_DELETED with R22T-1 (P2) / R9-4 / Mobile false success (deleteOwnedMedia / removePosterVideo); REQUIRED_BEFORE_RELEASE_CANDIDATE.
- REQUIRED_BEFORE_RELEASE_CANDIDATE: D-022S-8 work item; R22S-2 (JF-CLOSE-019 with JF-CLOSE-022). REQUIRED_BEFORE_PRODUCTION: R9-3 (JF-CLOSE-008 + preflight).
- Gates (migrations 128-132, PRODUCTION NOT_APPLIED for 121-132): G1 apply 128-132 only through tools/jf022-apply-runbook (apply_022s_migration.sh, APPLY_RUNBOOK_022S.md), first on a restored production clone with the 132 window measured (D-022S-OQ-P6-2); G2 RELEASE_PREFLIGHT_022S6 with zero non-canonical rows (A4 = 0 in every column) before 132, or an Owner-approved per-row reconciliation packet first (022S6 canonicalise / clear only); G3 off-base poster hosts reported (preflight A4c; D-028R11-4); G4 table owners of events, venues, venue_media and event_media confirmed (A2b); G5 production Storage API version confirmed and the completion-write behaviour re-checked on the clone; G6 one signed-upload-URL lifetime waited after the apply; G7 minimum Mobile version for the poster-retry and removal-result changes; G8 service-side cleanup (D-022S-8) in place before public launch; G9 the pass-5 reconciliation function (jf022s5_reconcile_reference_v1) absent in production.
- Open routed unchanged: R11-4 (accepted P3, D-028R11-4), R11-5 (P3 Web), R12-1 / R12-2 (P4 JF022), R22T-2 (P4), R22T-3 (P3), R22S-4..12.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/owner-security-delta-reacceptance-20261007/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-07T21:35:35.000Z JF-CLOSE-022 D-022S-8 physical deletion: implementer handoff

This is an implementer record. Nothing is closed.

#### State

- **D-022S-8 work item, R22T-1 and R9-4 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.**
- **Heads:** Platform 507d5c2c605fe179670771fb2d55ee14ec9494f3; Web 20b6e63f1565f31e4c0335c9236954422f29fe46 (unchanged); Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0.
- **Migration 133:** `20261212120000_shared_media_physical_deletion_governed_queue_v1.sql`, LF `F401B9B5EA1BB70726C11F3F639FC3B31892F2002C9311F8AAF89C1DFF66852E`, manifest 133, predecessor 132 (unchanged).
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-133.

#### What was built

- **Migration 133:**
  - a service-only queue, an append-only audit and a config table;
  - AFTER-row release triggers on the five reference locations;
  - attach serialisation;
  - `claim_v1`: never waits, re-checks every location under the per-object lock, batches the JSON / thumb scan;
  - `complete_v1`, `status_v1`, and `enqueue_operator_v1` for the Owner-approved backlog.
- **Worker:** the edge function `shared-media-deletion-worker` deletes through the Storage API. It is scheduled by pg_cron and pg_net through the operator tool, and can be hand-run.
- **Mobile:** removal results come from the governed response, with no client `remove()`.

#### Next

A fresh, independent JF028 delta review of D-022S-8. The reviewer is not the implementer.

#### Gates (NOT done)

- 133 only through the runbook, first on a restored clone.
- The worker deployed, scheduled and verified on production before public launch (preflight 022S8 B2 / B4).
- The pre-133 backlog inventoried on a restored clone (B5) and drained only under an Owner-approved count.
- A minimum Mobile version for the removal-result change.
- Hosted S3 backend and CDN deletion re-checked on the clone.
- Claim batch kept at 10.
- B5 run after any `session_replication_role=replica` window.
- Earlier gates G1-G9 stand.

#### Routed

- Never-attached orphan uploads: retention policy.
- Trash retention.
- Undo / restore of deleted media.
- R22S-2, R9-3, other open P2s, UI polish.
- Web stale comment (P4).
- Observation: at 300k synthetic Events, the 130-132 creation triggers cost ~5 s per `storage.objects` insert. Real upload latency is NOT_PROVEN. Route to OQ-022S-P6-2 / the scale gate.

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/d022s8-physical-deletion-20261007/TASK_RECORD_D022S8.md

### 2026-10-07T23:21:31.000Z JF-CLOSE-028 independent delta review 13 of D-022S-8: REOPENED

The D-022S-8 work item, R22T-1 and R9-4 are **REOPENED**. JF-CLOSE-022 and JF-CLOSE-028 stay IN_PROGRESS and are NOT VERIFIED. There is no Owner acceptance and nothing was committed.

**Reviewed heads:**
- Platform 507d5c2c605fe179670771fb2d55ee14ec9494f3
- Web 20b6e63f1565f31e4c0335c9236954422f29fe46
- Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0
- Manifest 133 (migrations NOT_APPLIED)

#### Failing case

**R13-1 (P1).** The worker leases its whole claim batch at once and then removes the objects sequentially, without re-checking or extending the lease. With slow Storage (25 s per delete), the default lease (300 s) and limit 50, an object's lease expires before the worker reaches it. A governed re-attach then succeeds (200), and the late Storage delete removes the object anyway. The Event references a deleted object, and the audit records `deleted`.

This was reproduced with the committed `run_worker_once.ts` and with the real edge function. Scripts: `scripts/stale.mjs` and `scripts/slowproxy*`.

#### Passed

- L1, L2 and L5 to L10 passed.
- L3 passed on 19/19 executable paths: unreachable 316-322 s after the action, driven by pg_cron alone with the default config. One additional path is NOT_RUN (R13-6).
- L4 passed except R13-1.
- L8 found no upload breach on realistic data. A skewed-data pathology (R13-2) was found in the pre-existing 131/132 guards.

#### Next

- JF-CLOSE-022 repairs R13-1. The repair must hold with a slow Storage API.
- Then a fresh JF028 delta review.
- R13-2 and R13-3 become scale gates.

#### New findings

- R13-1 P1
- R13-2 P2
- R13-3 P3
- R13-4, R13-5, R13-6 P4

All are owned by JF-CLOSE-022.

#### Counters

0/1/19/37/24 (p0/p1/p2/p3/p4)

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review13-20261008/INDEPENDENT_DELTA_REVIEW_13.md

### 2026-10-08T01:30:49.000Z JF-CLOSE-022 D-022S-8 pass 2: implementer handoff

This is an implementer record. Nothing is closed.

#### State

- **D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3 and R13-5 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.**
- **Heads:** Platform 2698fb1f6c27e70da6a868d23c9e05bfa3253a97 (parent 507d5c2c); Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0 unchanged.
- **Migration 134:** `20261213120000_shared_media_deletion_claimed_names_unattachable_live_lease_v1.sql`, LF `B8ACCA390599F1F8773766CF80CFBA19C7BB606521DACB886F64A5E9951189BA`, manifest 134, predecessor 133 (unchanged).
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-134.

#### What was built

- **D-022S-13 (D-022S-13):**
  - A claimed name is unattachable regardless of lease time.
  - `extend_v1` re-confirms the token holder's live lease before every Storage delete; the worker aborts that object if it fails.
  - The worker's hard per-delete timeout is T = 20 s.
  - `claim_v2` reclaims only after expiry + M (60 s), back to pending with a re-check.
  - `complete_v2` holds a row claimed when the Storage answer is not definite.
  - A BEFORE DELETE guard refuses deleting a referenced object.
  - `claim_v1` / `complete_v1` are revoked from service_role.
- **R13-2:** per-call plans in the name-blocked guards (v6 / v7) and in the 129 posters insert-policy helper (v3) and attach guard (v2), re-pointed.
- **R13-3:** trigram indexes for the claim's reference scan; `134-prebuild` builds them CONCURRENTLY.
- **R13-5:** sequence grants revoked and verified.

#### Next

A fresh, independent JF028 delta review of the D-022S-8 work item (pass 2). The reviewer is not the implementer.

#### Gates (NOT done)

- Apply 134 only through the runbook, after `134-prebuild`, first on a restored production clone, and measure the window there.
- Then deploy the pass-2 worker.
- Verify the worker constants as production config (preflight B7, the deployed worker version, `SHARED_MEDIA_DELETION_DELETE_TIMEOUT_MS` unset or at most 20000).
- `pg_trgm` is available on the production server.
- Measure poster sharing skew (preflight B8) on a restored clone.
- All earlier gates stand. OQ-022S-P2-1 is open (Owner).

#### Routed

R13-6 (P4) to JF-CLOSE-022; never-attached orphan retention; undo / restore; R22S-2; R9-3; other open P2s; UI polish. R13-4 stays OPEN: the keys are restored and the reviewer verifies.

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/d022s8-pass2-20261008/TASK_RECORD_D022S8_PASS2.md

### 2026-10-08T07:52:35.000Z JF-CLOSE-028 independent delta review 14 of D-022S-8 pass 2: REOPENED

The D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3 and R13-5 are **REOPENED**. JF-CLOSE-022 and JF-CLOSE-028 stay IN_PROGRESS and are NOT VERIFIED. There is no Owner acceptance and nothing was committed.

**Reviewed heads:**
- Platform 2698fb1f6c27e70da6a868d23c9e05bfa3253a97
- Web 20b6e63f1565f31e4c0335c9236954422f29fe46
- Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0
- Manifest 134 (migrations NOT_APPLIED)

#### Failing cases

**R14-1 (P1).** The 134 attach trigger refuses an object that is gone only when a queue row or a `deleted` audit exists. A Storage API delete with the service key that does not go through the queue (account deletion, cleanup, operator emptying) leaves neither, and the BEFORE attach guards read the not-yet-committed deleted row. A concurrent governed attach therefore commits a reference to a deleted object.

- Posters: 31/40 without a timing aid.
- Venue-posters 16/20, venue-media 7/20, event-media 4/20.
- Deterministic variant D2.
- Scripts: `scripts/race_direct.mjs`, `scripts/race_buckets.mjs`.

**R14-3 (P1).** `events.poster_config` and `poster_config_v1` count as references for deletion but have no attach rule and no per-object lock.

- J1: a claimed name is attachable there.
- J3: the worker path (claim_v2, extend_v1, Storage delete, complete_v2) deleted an object while a committed `poster_config` reference named it, and the audit recorded `deleted`.
- Scripts: `scripts/race_json.mjs`, `scripts/race_json3.mjs`.

#### Passed

- M1: catalog additions only; no 129-133 function body edited.
- M2:
  - fresh, reapply, and 12 drift and refusal cases including the M > T inequality;
  - in place at 133 with a queue in every state: rows and files byte-identical;
  - 10 applies under load: 0 deadlocks, 0 5xx in 65,108 calls, lock 499-600 ms.
- M3: the queue-path matrix with the slow proxy (25 s, 20 s, 150 s holds), frozen and killed workers and Storage outages: 0 dangling, 0 referenced deletions.
- M4: cleanup, the worker path and account deletion pass.
- M5: 19/19 paths deleted by pg_cron alone; authorization 226 checks; races 6/6; immutability 5/5; single-use 2/2.
- M6:
  - the worker mutants are rejected;
  - the 13 failures of the 133 suite on 134 are only the intended revocation (37/0 with the grants restored);
  - the 130 G1 failure is only the intended policy re-point;
  - validator 932.
- M7:
  - 134 uploads at most 127 ms at 100k and 300k, uniform and skewed (133 skewed at 300k: posters uploads time out after 30 s);
  - claim 10-50 ms, flat with Event count.
- M8: ledger append-only; R13-4 keys restored.

#### Next

- JF-CLOSE-022 repairs R14-1 and R14-3.
- Then a fresh JF028 delta review.
- Gates:
  - 134-prebuild (mandatory);
  - pause uploads for the apply on skewed data (R14-6);
  - TRUNCATE privilege (R14-2);
  - operator emptying pre-filter (R14-5).

#### New findings

- R14-1 P1
- R14-3 P1
- R14-2 P3
- R14-6 P3
- R14-4, R14-5 P4

All are owned by JF-CLOSE-022.

#### Counters

0/3/19/39/26 (p0/p1/p2/p3/p4)

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review14-20261008/INDEPENDENT_DELTA_REVIEW_14.md

### 2026-10-08T10:34:22.000Z JF-CLOSE-022 D-022S-8 pass 3: implementer handoff

This is an implementer record. Nothing is closed.

#### State

- **The D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5 and R14-1 to R14-5 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.**
- **Heads:** Platform ac8c7edad22fe738be9c95fc7c6c69c2d44ab242 (parent 2698fb1f); Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0 unchanged.
- **Migration 135:** `20261214120000_shared_media_attach_locks_object_row_config_references_registered_v1.sql`, LF `D44AE923536D6B0D9F3B4FD53F676F5D75C9FEC1EC24124DCC78BD991B61853D`, manifest 135, predecessor 134 (unchanged).
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-135.

#### What was built

- **D-022S-14 (D-022S-14):** every newly named object row is locked `FOR KEY SHARE NOWAIT` until COMMIT, before the per-object advisory lock, in `_shared_media_reference_release_v3`, which all five trg_09 triggers run. Missing is `NOT_FOUND`, tombstoned is `DELETED`, a delete in progress is `BUSY`. The delete guard v2 requires READ COMMITTED.
- **D-022S-15 (D-022S-15):** the config fields are a registered location at `bg.imageUri` only (the row's own canonical poster). The thumb and asset references name no object.
  - Precondition counts per field: a full scan before the locks, then a delta pass under the locks.
  - Tooling: `INSTALL_CONFIG_RECONCILIATION_022S15.sql`, `LIST_CONFIG_REFERENCES_022S15_READONLY.sql`.
- **R14-2:** TRUNCATE on storage.objects revoked from non-owners. **R14-4:** indexed claim scan on small tables. **R14-5:** reference-status RPC and `operator_bulk_delete.ts`.

#### Next

A fresh, independent JF028 delta review of the D-022S-8 work item (pass 3). The reviewer is not the implementer.

#### Gates (NOT done)

- 134-prebuild is mandatory before 134; on skewed data pause uploads for 134 (R14-6).
- On a restored production clone before 135: preflight B10 / B11; install the 022S15 tool, LIST, Owner-approved reconciliation, LIST = 0; measure 135's lock-free scan time.
- Apply 135 only through the runbook. The function owner must be superuser or BYPASSRLS with UPDATE on storage.objects (precondition-checked).
- Preflight B9 after any Storage API upgrade.
- All earlier gates stand. OQ-022S-P2-1, OQ-022S-P3-1 and OQ-022S-P3-2 are open (Owner).

#### Routed

R13-6, R14-6, retention of never-attached orphans, undo / restore, R22S-2, R9-3, other open P2s, UI polish. Observation: anon / authenticated hold TRUNCATE on events / venues / venue_media (SQL sessions only).

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/d022s8-pass3-20261008/TASK_RECORD_D022S8_PASS3.md

## 2026-10-08T16:15:50.000Z JF-CLOSE-028 independent delta review 15 (D-022S-8 pass 3): REOPENED

- **Bound:** Platform ac8c7edad22fe738be9c95fc7c6c69c2d44ab242, Web 20b6e63f1565f31e4c0335c9236954422f29fe46, Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0.
- **Manifest:** 135 entries, 0 hash mismatches. 134 LF `B8ACCA39...`, 135 LF `D44AE923...`. NOT_APPLIED.
- **Verdict:** REOPENED for the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5 and R14-1 to R14-5.
- **Failing cases:**
  - R15-1 (P1): the D-022S-15 predicate misses names glued to other characters, names with space or parentheses, and names created later; the claim and delete guard count them as references, unlocked. R14-3 reproduced: J1 and J3, audit `deleted`.
  - R15-2 (P2): existing non-own canonical `bg.imageUri` values are neither refused by 135 nor reconcilable with the 022S15 tool.
- **What held:**
  - The D-022S-14 attach lock: 800 race trials and account deletion, 0 dangling; no attach/delete/claim deadlock.
  - TRUNCATE revocation; claim plan at about 1k Events.
  - Runbook under load: 0 5xx.
  - Mobile flow end to end.
- **New findings:** R15-3 (P4, runbook log / rescan cost); R15-4 (P4, attach-attach advisory deadlock, pre-existing on 134).
- **Counters:** 0/4/20/39/28.
- **Next:** JF-CLOSE-022 repair of R15-1 and the R15-2 Owner question, then a fresh independent JF028 delta review. All earlier gates stand.
- **Status:** no Owner acceptance, nothing VERIFIED, nothing committed. PRODUCTION NOT_APPLIED for 121-135.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review15-20261008/INDEPENDENT_DELTA_REVIEW_15.md

### 2026-10-08T18:10:32.000Z JF-CLOSE-022 D-022S-8 pass 4: implementer handoff

This is an implementer record. Nothing is closed.

#### State

- **The D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1 to R14-5 and R15-1 to R15-4 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.**
- **Heads:** Platform c56bab312e44aab863c937ceb1504f3b3edb24e5 (parent ac8c7eda); Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0 unchanged.
- **Migration 136:** `20261215120000_shared_media_one_reference_extractor_for_config_fields_v1.sql`, LF `040469ADDB10864D0F41696EB196E29857B777728589E10E970995A6CAEB4AE0`, manifest 136, predecessor 135 (unchanged).
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-136.

#### What was built

- **D-022S-16 (D-022S-16):** one IMMUTABLE extractor (`_shared_media_config_refs_v1`). The config predicate, the attach lock (release v4), the worker's claim (`claim_v3`), the delete guard (v3) and the reference status (v2) all use it.
  - Built-in corpus in the post-image verify.
  - Behaviour suite: 184 writes, and every consumer agrees on each.
  - Real-API corpus: 126 writes, all agreeing.
- **R15-2:** the precondition counts non-own and dangling `bg.imageUri` and every other refused value, per field. The 022S15 tool has `plan_v2` / `reconcile_v2` (audited; `canonicalise` only to the row's own poster).
- **R15-4:** attaches take the per-object lock in SHARE mode, and the posters-object lock is a try-lock. Opposite-order attaches: 0 deadlocks in 40 trials (135: 10/10 deadlocked).
- **R15-3:** the runbook reports the lock-free scan and the lock hold separately. A clean abort resumes from the last clean scan; at 100k: one full scan of 233 s, then six resumed attempts of 43-58 ms each.
- **D-022S-OQ-P3-1 (D-022S-OQ-P3-1):** recorded. It is a production gate before 135 (022S6 tool, preflight B11).

#### Next

A fresh, independent JF028 delta review of the D-022S-8 work item (pass 4). The reviewer is not the implementer.

#### Gates (NOT done)

- On a restored production clone:
  - before 135: clear the dangling draft snapshots (022S6, B11);
  - before 136: install the pass-4 022S15 tool, run LIST (`plan_v2`), get Owner approval per field, reconcile (`reconcile_v2`), LIST = 0 (B12);
  - measure the 136 scan time (237-296 s at 100k here).
- Apply 136 only through the runbook.
- Deploy the worker (`claim_v3`) and `operator_bulk_delete.ts` (status v2) with 136; the old ones fail closed. Then run B13 / B14.
- All earlier gates stand: 134-prebuild, R14-6, B9 after Storage upgrades. OQ-022S-P2-1, OQ-022S-P3-2 and OQ-022S-P4-1 are open (Owner).

#### Routed

- R13-6, R14-6.
- The account-deletion STORAGE_OWNERSHIP observation -> JF-CLOSE-008.
- The other-host spelling of the row's own `bg.imageUri` (R9-3 family), R9-3.
- Retention of never-attached orphans, undo / restore, R22S-2, other open P2s, UI polish.

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/d022s8-pass4-20261008/TASK_RECORD_D022S8_PASS4.md

## 2026-10-08T19:52:13.000Z JF-CLOSE-028 independent delta review 16 (D-022S-8 pass 4): REOPENED

- **Bound:** Platform c56bab312e44aab863c937ceb1504f3b3edb24e5 (parent ac8c7eda), Web 20b6e63f1565f31e4c0335c9236954422f29fe46, Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0.
- **Manifest:** 136 entries, 0 hash mismatches. 135 LF `D44AE923...`, 136 LF `040469AD...`. NOT_APPLIED.
- **Verdict:** REOPENED for the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1 to R14-5 and R15-1 to R15-4.
- **Failing case:**
  - R16-1 (P1): the extractor does not remove ASCII TAB / LF / CR (a WHATWG URL parser does). A URL or name split by them resolves to the object (client GET 200) but is not returned by the extractor: accepted for Manager JWT, service_role and SQL at any key, including `bg.imageUri` and another Host's poster; never counted, locked or guarded.
  - The HEAD worker deleted an own poster while `bg.imageUri` named it (GET 200 -> 400). 136's precondition counted 0 for two such stored values and applied over them.
- **What held:**
  - Single-extractor agreement 80/80 configs across extractor, attach lock, claim_v3, scan, delete guard and status_v2.
  - R15-1 held-delete race: 104 trials, 0 counted-reference deletions. Race matrix 400 trials, 0 dangling. Attach-attach 40 trials, 0 deadlocks.
  - 225 guard pins with own values; no earlier body edited; 13 drift refusals; in place with a live lease: refused with per-field counts, reconciled, applied byte-identical.
  - 10 applies under load, 0 5xx in 50,989 calls; resume executed (100k: one 192 s scan, 20 resumed retries of 42 ms).
  - Pre-136 worker fails closed; M3, M4, 19 removal paths, immutability, TRUNCATE, Mobile flow, account deletion.
  - 100k: lock-free scan 201 / 245 s, clients max 252 ms; nothing over 2 s.
- **New findings:** R16-1 (P1); R16-2 (P3, "own namespace" accepts another user's object named with this Event's id; the 129 snapshot guard refuses it).
- **Counters:** 0/5/20/40/28.
- **Next:** JF-CLOSE-022 repair of R16-1 (extractor and the 022S15 tool copy see a string as a URL parser does; 136's precondition counts such values) and an Owner decision on R16-2, then a fresh independent JF028 delta review. Rollout gates: 136 scan time on a production clone; deploy the claim_v3 worker and the operator tool with 136; all earlier gates.
- **Status:** no Owner acceptance, nothing VERIFIED, nothing committed. PRODUCTION NOT_APPLIED for 121-136.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review16-20261008/INDEPENDENT_DELTA_REVIEW_16.md

### 2026-10-08T22:42:33.000Z JF-CLOSE-022 D-022S-8 pass 5: implementer handoff

This is an implementer record. Nothing is closed.

#### State

- **REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW:** the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1 to R14-5, R15-1 to R15-4, R16-1 and R16-2.
- **Heads:** Platform 2d75ef207f7966ec7eb5c6c2eb4b13048c3b5b31 (parent c56bab31); Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0 unchanged (no client change needed).
- **Migration 137:** `20261216120000_poster_config_schema_contract_registered_keys_v1.sql`, LF `6BEB34B2EE806B9799F1F6929FD7872743A1C39A49B509041416F674AEB20114`, manifest 137, predecessor 136 (unchanged).
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-137.

#### What was built

**D-022S-17 (D-022S-17): the configuration fields are a schema contract.**

- **The registered tree:** `tools/jf022-reference-reconciliation/CONFIG_SCHEMA.md`.
  - REFERENCE keys hold only the 132 canonical form, byte-exact: `bg.imageUri` takes the own canonical poster or a device-local `file:///`; `overlays[].imageUri` takes `file:///` only.
  - TEXT keys take any content within a cap and are never references.
  - VALUE keys are validated explicitly.
  - Unknown keys and wrong kinds are refused for every writer.
- **One validator:** `_poster_config_schema_v1` is the predicate's, the attach lock's, `claim_v4`'s, the delete guard's (v4), the reference status's (v3) and the 022S17 tool's only source of references. The tool calls it through the new runbook mode `137-prebuild`; it carries no copy.

**R16-1:**

- The TAB / LF / CR / unicode spellings are refused at every REFERENCE key and are inert at TEXT keys.
- 10 trials: 180/180 writes refused, 0 referenced deletions, 0 dangling.
- Corpus: 150 configs x 3 writers, 100 % agreement of the consumers and the tool.

**R16-2:** "own" requires the uploader to be the writer, a current Host owner / active Manager, or the personal event's owner. Another Host's upload, and a former Manager's after removal, are refused for every writer.

**OQ-022S-P4-1:** resolved by TEXT keys. Free text such as `posters/2026` or a pasted URL is accepted, and the render paths were executed: no image loads from TEXT.

#### Next

A fresh, independent JF028 delta review of the D-022S-8 work item (pass 5). The reviewer is not the implementer.

#### Gates (NOT done)

On a restored production clone, before 137:

1. Run `137-prebuild`, then install the 022S15 (audit table) and 022S17 tools.
2. Run LIST (preflight B15) and get Owner approval per field.
3. Apply `jf022s17_reconcile_config_v3`; LIST must return 0.
4. Map every refused key found on the clone to the client version that writes it: that version becomes the minimum supported version (no bypass).
5. Measure the 137 scan time (151 s at 100k here).

Then:

- Apply 137 only through the runbook.
- Deploy the worker (`claim_v4`) and `operator_bulk_delete.ts` (status v3) right after; then run B16 / B17.
- **OQ-022S-P5-1 (new, Owner):** before 135 on production, path-like free text that 135 / 136 refuse cannot be modified by any tool.
- All earlier gates stand.

#### Routed

R13-6, R14-6, JF008 storage ownership, orphan retention, undo / restore, R22S-2, R9-3, other open P2s, UI polish, the BUSY client retry.

## 2026-10-08T23:39:23.000Z JF-CLOSE-028 independent delta review 17 (D-022S-8 pass 5): REOPENED

- **Bound:** Platform 2d75ef207f7966ec7eb5c6c2eb4b13048c3b5b31 (parent c56bab31), Web 20b6e63f1565f31e4c0335c9236954422f29fe46, Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0.
- **Manifest:** 137 entries, 0 hash mismatches. 136 LF `040469AD...`, 137 LF `6BEB34B2...`. NOT_APPLIED.
- **Verdict:** REOPENED for the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1 to R14-5, R15-1 to R15-4, R16-1 and R16-2.
- **Failing case R17-1 (P2):**
  - `jf022s17_config_plan_v3` offers `clear` for `CONFIG_TOO_MANY_ITEMS` at `overlays`, and `jf022s17_reconcile_config_v3` applies it.
  - A 201-text-overlay config written by the Manager at 136 was reduced to `{"v": 1}`, removing 201 TEXT strings. The prior config survives only in the audit row's `prior_field`.
  - D-022S-17: no tool modifies TEXT.
- **What held:**
  - Schema attacks: 29,106 validator vectors and 80 writer cells, 0 accepted. That covers control / invisible characters at every position, R16-2, the removed member, duplicate keys and `file:` variants.
  - 11 accepted REFERENCE shapes are counted and guarded (and locked, where the write is a new attach).
  - No current client write is refused (key tree from source). No renderer loads a TEXT value (executed on Mobile and the Web Expo tree).
  - Catalog: 269 pinned values with the reviewer's own values; 861 earlier functions unchanged; 13 drift refusals.
  - In place: refused with per-kind counts equal to the reviewer's expectation; applied byte-identical. 5 applies under load: 0 deadlocks, 0 5xx in 29,618 calls.
  - Regression: R16-1 scenario 10 trials, 0 dangling; M3 0 dangling; M4; 5 pg_cron removal paths; immutability; pre-137 worker fails closed; Mobile 9/9 and Web 6/6 flows.
  - 100k: scan 116 s, nothing over 2 s.
- **New finding:** R17-1 (P2).
- **Counters:** 0/5/21/40/28.
- **Next:**
  - JF-CLOSE-022 repair of R17-1 (the tool never offers or applies an action that removes or changes TEXT), then a fresh independent JF028 delta review.
  - OQ-022S-P5-1 stays with the Owner.
  - Gates: the 022S17 LIST on a restored production clone, plus the client-version gate; 137 scan time on a clone; deploy claim_v4 / status_v3 with 137.
- **Status:** no Owner acceptance, nothing VERIFIED, nothing committed. PRODUCTION NOT_APPLIED for 121-137.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review17-20261009/INDEPENDENT_DELTA_REVIEW_17.md

### 2026-10-09T00:07:11.000Z JF-CLOSE-022 D-022S-8 pass 6: implementer handoff

This is an implementer record. Nothing is closed.

- **State:** REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW for the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1 to R14-5, R15-1 to R15-4, R16-1, R16-2 and R17-1.
- **Heads:** Platform c95f778e1a0bbbb7f4d411a48c0083508a16fbe8 (parent 2d75ef20; tools only); Web 20b6e63f1565f31e4c0335c9236954422f29fe46 and Mobile 67ea2ba4cdac9bd65dd3b7b418794fff95be08a0 unchanged.
- **Migrations:** manifest 137; migration 137 LF `6BEB34B2EE806B9799F1F6929FD7872743A1C39A49B509041416F674AEB20114` unchanged; no new migration.
- **Tasks:** JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-137.

**What was built:** the 022S17 tool v4, per D-022S-18 (D-022S-18). Details in `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/d022s8-pass6-20261009/TASK_RECORD_D022S8_PASS6.md`.
- `INSTALL_CONFIG_RECONCILIATION_022S17_V4.sql` installs plan v4 (status `RESOLVABLE` / `REQUIRES_HOST_EDIT`, with the exact path and the TEXT places concerned) and reconcile v4 (`JF022S18_TEXT_PROTECTED` before the plan check; stored TEXT sequence compared after the write, `JF022S18_TEXT_SET_CHANGED` aborts).
- `LIST_CONFIG_SCHEMA_VIOLATIONS_022S17_V4_READONLY.sql` and preflight B15 count `RESOLVABLE` / `REQUIRES_HOST_EDIT` per column and kind.
- The v3 installer and listing refuse.

**Gate:** run the v4 LIST on a restored production clone.
- `REQUIRES_HOST_EDIT` rows go to their Host (an in-app edit) or to an Owner one-off under OQ-022S-P5-1.
- `RESOLVABLE` rows are reconciled under Owner approval.
- Then runbook 137.

**Routed:**
- `APPLY_RUNBOOK_022S.md` (137 steps 1-3) still names v3.
- The 137 contract test still pins the refusing v3 bytes.

**Next:** a fresh independent JF028 delta review of D-022S-8 pass 6 (R17-1 together with the reopened set). The reviewer is not the implementer.

## 2026-10-09T06:20:23.000Z JF-CLOSE-028 independent delta review 18 (D-022S-8 pass 6): CLOSED

- Bound: Platform c95f778e1a0bbbb7f4d411a48c0083508a16fbe8 (parent 2d75ef20), Web 20b6e63f, Mobile 67ea2ba4; manifest 137 entries, 0 mismatches; migration 137 LF SHA-256 6BEB34B2... unchanged; diff 8 files, all under tools/jf022-reference-reconciliation/ plus the B15 block of RELEASE_PREFLIGHT_022S8.sql.
- S1 PASS: v3 installer and listing refuse; v4 drops plan_v3 / reconcile_v3; the TEXT walk calls the 137 tree; plan / writer service_role only; 54/54 caller checks (REST anon 401, client roles 403, a service JWT with an end-user sub JF022S15_SERVICE_ONLY; SQL client roles permission denied).
- S2 PASS: 74 planted tags (review 17's 33 + 41 mine), 72 places = my expectation, 0 missed / 0 extra / 0 mismatched; RESOLVABLE 41, REQUIRES_HOST_EDIT 31; every TEXT-touching place has no action.
- S3 PASS: my own TEXT dump (963 -> 964 nodes, the extra one my concurrency row) identical across every tool action (shape-normalised; one TEXT moved index 3 -> 2 with identical bytes after a planned removal); 36/36 forced requests refused, rows and audit unchanged; 4/4 post-write tampers aborted JF022S18_TEXT_SET_CHANGED; a real concurrent Host edit was waited for (5.2 s) and kept.
- S4 PASS: 38 reconcile calls ok, 2 refused by rules outside the tool (MIX OQ-022S-P5-1, asset row) as before; 30 REQUIRES rows fixed by the Manager's PATCH; listing 0; runbook 137 committed; rows of 11 tables, 20 files and the TEXT dump byte-identical; reapply no-op.
- S5 PASS: contracts 106/106; validator 950 / 137.
- New: R18-1 (P3) reconcile_v4 accepts duplicated / conflicting items (duplicates of an array-element clear remove later non-TEXT elements; audit misdescribes; TEXT never affected); R18-2 (P3) runbook steps name v3; R18-3 (P3) the 137 contract test asserts the superseded v3 tool; R18-4 (P4) preflight line 138 \echo apostrophe (pre-existing). Owner JF-CLOSE-022.
- Counters 0/0/17/40/24 (p0..p4). Next: Owner security-delta re-acceptance of the closed set (Owner action); JF-CLOSE-022 follow-ups R18-1..R18-4. Not Owner acceptance; nothing VERIFIED. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D022S8-review18-20261009/INDEPENDENT_DELTA_REVIEW_18.md

# HANDOFF - JF-CLOSE-022 security delta owner reacceptance for D-022S-8 (2026-10-09)

- D-022-SECURITY-DELTA-OWNER-REACCEPTANCE-D022S8 OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform c95f778e / Web 20b6e63f / Mobile 67ea2ba4 (migrations 133-137, worker claim_v4, 022S15 / 022S17 v4 tooling). the D-022S-8 work item, R22T-1, R9-4, R13-1, R13-2, R13-3, R13-5, R14-1..R14-5, R15-1..R15-4, R16-1, R16-2, R17-1 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. JF022 and JF028 NOT VERIFIED.
- Owner answers: D-022S-OQ-P2-1 = PREBUILD_MANDATORY; D-022S-OQ-P3-2 = BUSY_IS_CORRECT_SERVER_BEHAVIOUR_CLIENT_RETRIES_ONCE; D-022S-OQ-P4-1 = RESOLVED_BY_TEXT_KEYS (D-022S-17); D-022S-OQ-P5-1 = COUNT_ON_CLONE_THEN_OWNER_APPROVED_ONE_OFF. Confirmed present: D-022S-8, D-022S-12, D-022S-13, D-022S-14, D-022S-15, D-022S-16, D-022S-17, D-022S-18, D-022S-OQ-P3-1.
- Dispositions: R18-1 ACCEPTED_P3 (rollout gate: one action item per path per call until fixed); R18-2, R18-3 (P3), R18-4 (P4) to JF-CLOSE-022 tooling hygiene before release candidate.
- Open routed unchanged: R13-6, R14-6, account-deletion STORAGE_OWNERSHIP observation, retention of never-attached orphans, undo / restore, R22S-2, R9-3, O1, O2, O3.
- JF028 open P1 0. Counters recomputed: P0 0, P1 0, P2 17, P3 40, P4 24 (unchanged). Next task NOT chosen (Owner selects).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: R22S-2 venue media for team-managed Hosts, JF-CLOSE-019 with JF-CLOSE-022; R18-2, R18-3, R18-4 JF-CLOSE-022 tooling hygiene (next tooling touch). REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch).
- Gates (migrations 133-137, PRODUCTION NOT_APPLIED for migrations 121-137; gates, NOT done): G1 apply 133-137 only through the runbook (tools/jf022-apply-runbook); 134-prebuild and 137-prebuild mandatory (D-022S-OQ-P2-1); on skewed data pause uploads during the apply (R14-6); G2 on a restored production clone before 135: the 022S6 clear of dangling draft snapshots (preflight B11; D-022S-OQ-P3-1) and the path-like free-text count (D-022S-OQ-P5-1; any non-zero count by Owner-approved audited one-off only); G3 before 136 / 137: 022S15 and 022S17 v4 listings on the clone, Owner-approved reconciliation, REQUIRES_HOST_EDIT rows handled, listing 0; G4 scan times measured (on the restored clone); G5 deploy the claim_v4 worker (shared-media-deletion-worker), status_v3 and the operator tooling together with 137 (the old worker fails closed); G6 worker scheduled (pg_cron -> pg_net -> edge) and verified in production before public launch; G7 initial orphan backlog inventoried (preflight B5) and drained under an Owner-approved count; G8 worker constants set as production config (lease, max delete 20 s, margin 60 s); G9 minimum Mobile version 67ea2ba4 for the removal-result change; G10 R18-2 runbook text fixed before operators use it; G11 pg_trgm available; G12 R18-1 rollout gate: one action item per path per call until fixed.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-022/owner-security-delta-reacceptance-d022s8-20261009/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-09T07:53:21.000Z JF-CLOSE-028 P2 cluster "client-server RPC contract": implementer handoff

This is an implementer record. Nothing is closed.

- **State:** REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW for F028-17, F017C-1, F017C-2, F017C-3, R18-2, R18-3 and R18-4.
- **Heads:** Platform cf85330eeddd8aa6ce3104579df93e94d4ad5bb1 (parent c95f778e); Web b640b63c4002b273cdec261c496e8dd1485d823b (parent 20b6e63f); Mobile ed980784f5d16a4b1a2e1452409a619b85e8811c (parent 67ea2ba4).
- **Migrations:**
  - Manifest 138.
  - Migration 138 `20261217120000_client_rpc_contract_executable_with_authority_inside_v1.sql`, LF `C641B016A7DE548206ECB440D69C19C7E42E2F4AF280830B1242DD0AAA64FE57`, predecessor 137.
  - 137 is unchanged (LF `6BEB34B2...`).
- **Tasks:** JF-CLOSE-028 is not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-138.

**What was built:** D-017S-1 (D-017S-1). Details are in `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-rpc-contract-20261009/TASK_RECORD_P2_RPC_CONTRACT.md` and `RPC_CONTRACT_RESOLUTION.md` (the corrected scope and dispositions).

- **Migration 138:**
  - Seven grants on bodies that check authority inside.
  - `list_venue_media_v2` and `get_host_rating_summary_v2`.
  - `delete_venue_layout_v1`.
  - Client DELETE / TRUNCATE on `venue_layouts` revoked.
  - Pre-image guard (136 and drifted 137 refused); post-image verify of the exact grant set.
  - Runbook mode 138: no prelude lock, 290 ms in place.
- **Clients:**
  - Dashboard venue media v2.
  - VenuePage save design through the Host-bound insert, delete design through the RPC.
  - Mobile ticket-sales-manage admission by `can_manage_event_row_v1`.
  - Mobile v2 venue media and host rating; no eager visibility RPC; the reminder price label from the products list.
  - Refusals surface as errors.
  - 11 dead exports removed; the tickets tab on v2.
- **Inventory corrections:**
  - Default privileges were not modelled.
  - 6 RPCs are not authenticated-executable on a fresh chain.
  - 11 RPCs are absent from a fresh chain.
  - 32 RPCs have their ACL only in production-only migrations.

**Proofs:**
- PRE: 22/22 scoped calls denied.
- POST: matrix 152/152, client flows 44/44.
- Refusals: 11 (136 chain, 136 + prebuild, 9 drift).
- Reapply: no-op.
- Catalog diff 137 vs 138: exactly the intended set.
- Suites 124-137: identical.
- Validator: 956 / 138.
- Web and Mobile tests and typecheck: no new failure.

**Next:** a fresh independent JF028 delta review of this packet. The reviewer is not the implementer.

**Gates (NOT done):**
1. `tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql` on a restored production clone and on production, before and after 138. Every MISMATCH / MISSING is explained by the Owner.
2. Apply 138 only through runbook mode 138.
3. Minimum client versions: Web `b640b63c`, Mobile `ed980784`.
4. All earlier gates stand.

**Owner questions:** OQ-017S-1 to OQ-017S-5.

**Routed:**
- Web-root Expo tree calls (not shipped).
- R22S-2.
- `update_venue_v2` lacks the transfer guard (observation).
- 5 media suites need the real Storage stack.
- Every other open P2, UI polish.

## 2026-10-09T08:50:27.000Z JF-CLOSE-028 independent delta review 19 (P2 RPC contract): REOPENED

- **Reviewed:** Platform cf85330e, Web b640b63c, Mobile ed980784; manifest 138; migration 138 LF SHA-256 C641B016A7DE548206ECB440D69C19C7E42E2F4AF280830B1242DD0AAA64FE57.
- **Verdict:** REOPENED. F028-17, F017C-1, F017C-2, F017C-3, R18-2, R18-3 and R18-4 are REOPENED.
  - F028-17 carries the failing case.
  - The other six passed their own checks.
- **Failing case R19-1 (P2):** `list_venue_media_v2` checks only `venues.status = 'active'`. Any signed-in user therefore lists the media of:
  - an active Venue whose Host has no business entitlement (D-019-Q1: Host tier semi_pro or pro);
  - an active row with `archived_at` set.

  The canonical public Venue reads hide both, and on the parent v1 was 42501.
- **Next repair:** JF-CLOSE-028 (Platform), a forward migration after 138:
  - the public branch uses the canonical public Venue predicate (`status = 'active'`, `archived_at IS NULL`, Host tier semi_pro / pro), or the management surfaces use a Host-authority read;
  - then a fresh independent delta review.
- **Also new:** R19-2 (P3, layout delete ignores `source_template_id`), R19-3 (P3, `host_reviews.user_id` readable through RLS; Owner / privacy with OQ-017S-2), R19-4 (P4, runbook log wording for 138).
- **Counters:** 0 / 0 / 21 / 42 / 25 (p0..p4).
- **Status:** No Owner acceptance; nothing VERIFIED; PRODUCTION NOT_APPLIED for migrations 121-138.
- **Record:** C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-rpc-contract-review19-20261009/INDEPENDENT_DELTA_REVIEW_19.md

### 2026-10-09T09:31:42.000Z JF-CLOSE-028 P2 cluster "client-server RPC contract", pass 2: implementer handoff

This is an implementer record. Nothing is closed.

- **State:** REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW for F028-17, F017C-1, F017C-2, F017C-3, R18-2, R18-3, R18-4, R19-1, R19-2 and R19-4.
- **Heads:** Platform 95c9a3b4cae224ba17dc37d90f23402527cb2c09 (parent cf85330e); Web ca96a7b54cf982235e731aa9253efe51c9ae95c3 (parent b640b63c); Mobile 08c340aa93a24ec2c91d076fbb3557294a7195cd (parent ed980784).
- **Migrations:**
  - Manifest 139.
  - Migration 139 `20261218120000_client_read_rpcs_use_canonical_visibility_helper_v1.sql`, LF `F2C75751D899504E2DBF1EA06C5242183D9B3ED519653D782D7ED11728A98CFD`, predecessor 138.
  - 138 and earlier are unchanged (138 LF `C641B016...`).
- **Tasks:** JF-CLOSE-028 is not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-139.

**What was built:** D-017S-2.
- `_venue_public_visible_v1` (the canonical surface predicate, extracted).
- `list_venue_media_v3`: the helper OR `can_manage_host_content`.
- `delete_venue_layout_v2`: a copied design is in use; authority before the row lock.
- v2 media and delete v1 revoked from client roles.
- Runbook mode 139, and the no-prelude log wording (R19-4).
- **Clients:** Dashboard media page and Mobile host panel on v3; a refused read shows "unavailable". The Web design delete is on v2.

**Proofs:**
- PRE: R19-1 and R19-2 reproduced on cf85330e.
- Equivalence: 360/360 signed-in cells; anon 42501 (36/36).
- Helper = surface predicate: 42/42.
- POST matrix: 249/249. Client flows: 63/63.
- Apply states: 137 and 10 drifted-138 refusals; 5 doctored post-images rolled back; reapply no-op.
- Runbook on a populated 138: data unchanged.
- Catalog diff: exactly the intended set.
- Suites identical; validator 962 / 139; contracts with the same pre-existing failures; Web and Mobile green apart from pre-existing env failures.

**Next:** an independent JF028 delta review of the P2 RPC contract cluster (138 + 139). Also:
- R19-3 goes to the privacy cluster.
- F017C-4 (P4) goes to JF-CLOSE-019.
- OQ-017S-6 goes to the Owner.
- The 017C preflight needs 139 rows (gate).

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-rpc-contract-pass2-20261009/TASK_RECORD_P2_RPC_CONTRACT_PASS2.md

## 2026-10-09T09:56:22.000Z JF-CLOSE-028 independent delta review 20 (P2 RPC contract pass 2, migration 139): CLOSED

- **Bound:** Platform 95c9a3b4cae224ba17dc37d90f23402527cb2c09 (parent cf85330e), Web ca96a7b5 (parent b640b63c), Mobile 08c340aa (parent ed980784).
  - Manifest 139 entries, 0 mismatches; 139 LF F2C75751...; 138 unchanged.
  - Platform diff 8 files; no migration <= 138 touched.
- **U1 PASS (catalog):**
  - Catalog 138 -> 139 is exactly: the helper (service_role only), v3 and delete v2 (+authenticated), and v2 / delete v1 revoked from client roles.
  - anon 92 -> 92 and PUBLIC 75 -> 75 unchanged; authenticated +2 / -2, exactly as intended.
  - Guards: 16 pre-image drifts refused, 13 post-image doctorings rolled back.
- **U2 PASS (visibility):**
  - 468/468 cells (12 Venues x 3 tiers x 13 callers); anon 36/36 get 42501; 13/13 extra cases.
  - Fuzz: 5,200 states, helper = surface with 0 mismatches. detail_v2 differs only on `archived_at` (F017C-4).
- **U3 PASS (delete):** 62/62, including removal, transfer and Event-link races under the row lock. A caller without authority gets an answer without waiting on the lock.
- **U4 PASS (clients):** 19/19 executed client flows. A refusal shows "unavailable" or throws, never an empty gallery or a false success.
- **U5 PASS (regression and states):**
  - Regression 113/113; the 15 old RPCs are 42501.
  - fresh 1..139 applies; reapply is a no-op; a 137 chain is refused; drifted 138 is refused.
  - Runbook on a populated 138: data fingerprint identical.
- **U6 PASS (suites):**
  - Behaviour suites identical on 138 and 139; contracts have the same 3 pre-existing failures; the 139 test passes 10/0.
  - The pins admit exactly 139 (mutation-tested).
  - Validator 962 / 139.
  - Web: typecheck 0, node 503/504 env, vitest env as before. Mobile: tsc 0, 587 / 0.
- **U7 PASS:** ledger append-only; D-017S-2, F017C-4 and OQ-017S-6 recorded.
- **New:** R20-1 (P4) media order differs from the surface on `sort_order` ties.
- **Counters:** 0/0/16/39/25.
- **Next:**
  - Owner security-delta re-acceptance of the closed set (an Owner action).
  - Gate: 017C ACL preflight rows for 139.
  - F017C-4 goes to JF-CLOSE-019; OQ-017S-6 and R19-3 go to the Owner / privacy.
- Not Owner acceptance; nothing VERIFIED. Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-rpc-contract-review20-20261009/INDEPENDENT_DELTA_REVIEW_20.md

# HANDOFF - JF-CLOSE-028 security delta owner reacceptance for the P2 RPC contract cluster (2026-10-09)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-RPC-CONTRACT OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 95c9a3b4 / Web ca96a7b5 / Mobile 08c340aa (migrations 138-139). F028-17, F017C-1, F017C-2, F017C-3, R18-2, R18-3, R18-4, R19-1, R19-2, R19-4 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. JF028 NOT VERIFIED.
- F028-17: local chain closed; production ACL part stays as gate G2.
- Owner answers: D-017S-OQ-1 = NO_BLANKET_VERSION_SWITCH; D-017S-OQ-2 = RATING_SUMMARY_WITHOUT_NAMES_IS_INTENDED; D-017S-OQ-3 = MANAGER_MAY_APPROVE_CHECKLIST_ITEMS; D-017S-OQ-4 = PERSONAL_REMINDERS_STAY; D-017S-OQ-5 = RELICS_AWARDED_SERVER_SIDE; D-017S-OQ-6 = SOURCE_TEMPLATE_DELETE_REFUSED. Confirmed present: D-017S-1, D-017S-2.
- Version pairs routed: get_event_gallery_v1 -> JF-CLOSE-022; get_event_seat_availability_v1 -> JF-CLOSE-014; get_event_ticket_queue_v2 -> JF-CLOSE-014; update_venue_v1 -> JF-CLOSE-010; upsert_event_ticket_product_v2 -> JF-CLOSE-014; create_venue_reservation_v2 -> JF-CLOSE-016; get_venue_availability_v2 -> JF-CLOSE-016.
- Dispositions: F017C-4 re-rated P3 (JF-CLOSE-019, before release candidate); R19-3 P3 to the privacy cluster with F028-09 / F028-16; R20-1 P4 routed.
- JF028 open P1 0. Counters recomputed: P0 0, P1 0, P2 16, P3 40, P4 24 (F017C-4 P4 -> P3). Next task NOT chosen (Owner selects).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: R22S-2 venue media for team-managed Hosts, JF-CLOSE-019 with JF-CLOSE-022; F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019. REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part).
- Gates (migrations 138-139, PRODUCTION NOT_APPLIED for migrations 121-139; gates, NOT done): G1 ship 138 and 139 together (runbook modes 138 then 139, after 137); G2 ACL preflight tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql (with the 139 rows) run read-only on a restored production clone and on production, before and after 138 / 139; every MISMATCH / MISSING explained by the Owner; the 32 production-only RPCs are provable only there (F028-17 production part); G3 minimum client versions: Dashboard ca96a7b5 and Mobile 08c340aa; older builds fail closed on the same calls.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-rpc-contract-20261009/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-09T10:58:38.000Z JF-CLOSE-019 with JF-CLOSE-022: R22S-2 venue media write authority: implementer handoff

This is an implementer record. Nothing is closed.

- **State:** R22S-2 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.
- **Heads:** Platform 85cca8ac3ec2736805e7fcf490221473164680eb (parent 95c9a3b4); Web 9dd4e17a9967231bbafa1e813ca05d2c170a98ff (parent ca96a7b5); Mobile 8381aee63ed0b76d0ae9a0c0454d5d9dfb446624 (parent 08c340aa).
- **Migrations:**
  - Manifest 140.
  - Migration 140 `20261219120000_venue_media_write_authority_is_canonical_host_content_authority_v1.sql`, LF `FD0FDBD9DDE03FE23083A174FD66CC1FCE6FDA1AB1A2F647B6DCACA030F7902A`, predecessor 139.
  - 139 and earlier are unchanged (139 LF `F2C75751...`).
- **Tasks:** JF-CLOSE-019, JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-140.

**What was built:** D-019S-1.
- **Storage:** the venue-posters / venue-media INSERT policies require the canonical Venue-folder name AND `can_manage_host_content` of the Venue's Host. No client UPDATE / DELETE policy.
- **RPCs:** add / remove / update_venue_media_v2, with the authority checked before and under the row lock; the v1 writers are revoked.
- **venue_media:** the dead direct-INSERT policy is dropped; the owner read is now the management read.
- **Runbook:** mode 140 (prelude: storage.objects, then venue_media).
- **Preflight:** `RELEASE_PREFLIGHT_019S1.sql`.
- **Clients:** Dashboard and Mobile call v2. Refusals surface as errors.

**Proofs:**
- PRE on 95c9a3b4: 35 deviations, exactly R22S-2.
- POST matrix: 492 / 492. Extras: 18 / 18, including one worker run deleting a removed gallery object after grace.
- Client flows: 120 / 120.
- Apply states:
  - fresh 1..140 on a second server;
  - reapply no-op;
  - a real 138 chain and 15 drift / doctored states refused, catalog unchanged;
  - runbook on a populated 139: attempt 1, data unchanged;
  - catalogs identical.
- Regression: 14 suites identical; validator 968 / 140; contracts with the same 3 pre-existing failures; Web and Mobile green apart from pre-existing failures.

**Next:** an independent JF028 delta review of R22S-2 (migration 140 plus the Dashboard / Mobile call sites).
- F019S-1 (P4) goes to JF-CLOSE-022.
- update_venue v1 / v2 and the Mobile host panel header go to JF-CLOSE-010 / the selected-Host client migration.
- Gates: storage policy and ACL preflight 019S1, minimum client versions, and the restored-clone venue inventory.

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/r22s2-venue-media-authority-20261009/TASK_RECORD_R22S2_VENUE_MEDIA_AUTHORITY.md

### 2026-10-09T11:39:48.000Z JF-CLOSE-028 independent delta review 21: R22S-2 (migration 140) REOPENED

This is a review record. Nothing is closed.

- **Bound:** Platform 85cca8ac (parent 95c9a3b4), Web 9dd4e17a (parent ca96a7b5), Mobile 8381aee6 (parent 08c340aa).
- **Manifest:** 140. LF 139 `F2C75751...`, 140 `FD0FDBD9...`. Migrations <= 139 are unchanged.
- **State:** R22S-2 = REOPENED. The two-session race fails:
  - `add_venue_media_v2` (removed Manager RC-D; Host transferred away RC-E);
  - `update_host_venue_v1` poster attach (RC-F);
  - Storage INSERT (RC-G).
  In each, the write lands after the authority change commits during a lock wait that follows the check.
- **Passed:** catalog / guards (gap R21-1), matrix 270/270, public read unchanged, paths 44/44, deletion 6/6, clients 44/44, suites / contracts / pins / validator / runbook.
- **Next repair task (for JF-CLOSE-019 with JF-CLOSE-022):** serialise the venue media writers with authority changes, or re-check the authority after the write in the same transaction. Then a fresh JF028 delta review.
- **Optional (P4):** R21-1 (trigger enabled-state pin), R21-2 (runbook timing / reapply wording), F019S-1 (signed-upload TTL or orphan sweep).
- Routed as before: update_venue v1 / v2 (JF-CLOSE-010); F017C-4.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-140.
- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-R22S2-review21-20261009/INDEPENDENT_DELTA_REVIEW_21.md

### 2026-10-09T12:50:35.000Z JF-CLOSE-019 with JF-CLOSE-022: R22S-2 pass 2 (RC-D / RC-E / RC-F, R21-1, R21-2): implementer handoff

This is an implementer record. Nothing is closed.

- **State:** R22S-2, R21-1, R21-2 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW.
- **Heads:** Platform d3e70ba05fa981682787b9678e34412d9d3e59e1 (parent 85cca8ac); Web 7c5251a19c19a838765d53efc54c8af7a4a76145 (parent 9dd4e17a); Mobile a1099a7fb901e9a98b8498b27f3924dbc2a35ff7 (parent 8381aee6).
- **Migrations:**
  - Manifest 141.
  - Migration 141 `20261220120000_venue_media_writes_recheck_authority_under_the_write_lock_v1.sql`, LF `DED904C495DBD2A8FB94FA5505CC3D93DAE02DF448E44A73DDE44365C7765B94`, predecessor 140.
  - 140 and earlier are unchanged (140 LF `FD0FDBD9...`).
- **Decision:** D-028-REVOCATION-1 recorded verbatim.
- **Tasks:** JF-CLOSE-019, JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-141.

**What was built:**
- **add_venue_media_v3 / update_host_venue_v2:** Venue row lock, then Host row and member row FOR KEY SHARE, re-check, write, re-check. add_venue_media_v2 / update_host_venue_v1 revoked from clients.
- **Clients:** Dashboard (gallery add, Venue update / cover attach) and Mobile (gallery add) switched.
- **R21-1:** the guards pin tgenabled of every pinned trigger, including the 129-140 media triggers.
- **R21-2:** portable ms in the runbook. The reapply wording for 138-141 now says it re-runs idempotent DDL and verifies.
- **Runbook / preflight:** runbook mode 141; preflight `RELEASE_PREFLIGHT_019S2.sql`.

**Proofs:**
- PRE on 85cca8ac: RC-D / E / F / G reproduced.
- POST: RC-D / E / F 80/80 (10 trials per case and order, incl. revocation during the write). Demotion 40/40.
- RC-G: reproduced as the accepted residual (cleanup NOT_PROVEN).
- Matrix: 270/270. Client flows: 48/48.
- Apply states:
  - fresh chain; reapply catalog identical;
  - 139 refused;
  - 41 drifts refused (10 trigger-state);
  - runbook on a populated 140 under load: 93 ms, 0 client errors.
- Regression: 14 suites identical; contracts with the same 3 pre-existing failures; pins admit exactly 141; validator 974 / 141; Web and Mobile green apart from pre-existing failures.

**Next:** an independent JF028 delta review of R22S-2 pass 2 (migration 141 plus the Dashboard / Mobile call sites).
- The authority / revocation cluster F028-08 / F028-12 / F028-14 comes next.
- update_venue v1 / v2 go to JF-CLOSE-010.
- F019S-1 / the RC-G orphan cleanup go to JF-CLOSE-022.

Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/r22s2-pass2-20261009/TASK_RECORD_R22S2_PASS2.md

## 2026-10-09T13:37:07.000Z JF-CLOSE-028 independent delta review 22 (R22S-2 pass 2, migration 141): CLOSED

- **Verdict: CLOSED.** R22S-2, R21-1 and R21-2 = INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE. The 140 parts are cited from review 21.
- Bound at Platform d3e70ba0, Web 7c5251a1, Mobile a1099a7f; manifest 141.
- Races: 500/500 trials, with 0 deadlocks and 0 timeouts. Review-21 RC-D / E / F are now refused. RC-G is the accepted residual: the orphan stays publicly readable with no deletion mechanism (still readable after 313 s and two worker runs).
- New: R22-1 (P4, removal / leave ordering rests on the final re-check) and R22-2 (P4, leave_host_membership_v1 not pinned). Both are owned by JF-CLOSE-019.
- Counters: 0 / 0 / 15 / 40 / 27.
- Next: Owner security-delta re-acceptance of R22S-2 / R21-1 / R21-2 (with D-028-REVOCATION-1 semantics, R22-1); then the authority / revocation cluster F028-08 / F028-12 / F028-14; RC-G / F019S-1 orphan cleanup to JF-CLOSE-022.
- No Owner acceptance, nothing VERIFIED, no commit. PRODUCTION NOT_APPLIED for migrations 121-141.
- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-R22S2-review22-20261009/INDEPENDENT_DELTA_REVIEW_22.md

# HANDOFF - JF-CLOSE-019 security delta owner reacceptance for R22S-2 venue media (2026-10-09)

- D-019-SECURITY-DELTA-OWNER-REACCEPTANCE-R22S2 OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform d3e70ba0 / Web 7c5251a1 / Mobile a1099a7f (migrations 140-141). R22S-2, R21-1, R21-2 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. Nothing VERIFIED.
- Confirmed present: D-019S-1, D-028-REVOCATION-1.
- Dispositions: R22-1 ACCEPTED_P4_FOLDED_INTO_REVOCATION_CLUSTER (member-row lock conflicting with KEY SHARE on removal / leave, in F028-08 / 12 / 14); R22-2 P4 -> JF-CLOSE-019; F019S-1 + RC-G -> ORPHAN-CLEANUP-022 (P3, JF-CLOSE-022, before release candidate).
- UX decisions (JF-CLOSE-027, final version): D-027-UX-1 = ASSIGNMENT_CARDS_LIVE_ON_THE_PERSONAL_CONTROL_SCREEN; D-027-UX-2 = UPGRADE_TO_PRO_STARTS_FROM_THE_PERSONAL_SIDE. UX_CONTRACT.md has no decisions section (not edited).
- Counters recomputed: P0 0, P1 0, P2 15, P3 41, P4 26. Next task NOT chosen (Owner selects).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019; ORPHAN-CLEANUP-022 (P3) orphan objects F019S-1 + RC-G (sweep never-referenced objects older than signed-upload TTL plus grace), JF-CLOSE-022. REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part); venue media production rollout gates G1-G5 for migrations 140-141 (R22S-2 production part).
- Gates (migrations 140-141, PRODUCTION NOT_APPLIED for migrations 121-141; gates, NOT done): G1 preflights tools/jf019s1-venue-media-authority/RELEASE_PREFLIGHT_019S1.sql, tools/jf019s1-venue-media-authority/RELEASE_PREFLIGHT_019S2.sql and tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql run read-only on a restored production clone and on production, before and after 140 / 141 (expected after 141 as recorded by pass 2 / review 22: 019S2 all MATCH with no disabled pinned trigger; 019S1 exactly 2 expected MISMATCH rows add_venue_media_v2, update_host_venue_v1; 017C one more, update_host_venue_v1); G2 minimum client versions: Web (Dashboard) 7c5251a1 and Mobile a1099a7f; older Dashboard builds cannot edit venue fields (fail closed); G3 runbook mode 141 (tools/jf022-apply-runbook/apply_022s_migration.sh 141, no prelude), after 140; G4 ORPHAN-CLEANUP-022 (JF-CLOSE-022) done before release candidate; G5 production signed-upload TTL confirmed.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-019/owner-security-delta-reacceptance-r22s2-20261009/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-09T15:46:58.000Z JF-CLOSE-028 P2 cluster "authority oracles and revocation" (F028-08, F028-12, F028-14, R22-1; D-017S-OQ-3): implementer handoff

This is an implementer record. Nothing is closed.

- **State:** F028-08, F028-12, F028-14, R22-1 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; D-017S-OQ-3 implemented, pending independent review.
- **Heads:** Platform cf61836e6eb2a076f9c01e192eeecd334c7b85d1 (parent d3e70ba0); Web a29547dfc558e83be0a63120b289844083b67d3a (parent 7c5251a1); Mobile c28143bb0071dfaaacd6e95a4b0d65736140c0b0 (parent a1099a7f).
- **Migrations:** manifest 142; migration 142 `20261221120000_authority_oracles_take_no_identity_and_tier1_writes_recheck_under_locks_v1.sql`, LF `3EB6CF593CA7A60F8E6C334FC835FA552F728A3F5DCD2F072640517B7E5A82AC`, predecessor 141; 141 and earlier unchanged (141 LF `DED904C4...`).
- **Decisions:** D-028-ORACLE-1 and D-028-REVOCATION-1-SCOPE recorded verbatim.
- **Tasks:** JF-CLOSE-019, JF-CLOSE-022 and JF-CLOSE-028 are not VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-142.

**What was built:** the service-only lock-then-recheck helper; 40 Tier 1 versions (+ 4 wrappers for production-divergent ticket bodies); 4 no-identity oracle versions and 7 re-pointed policies; 64 functions revoked
from clients (superseded, 11 dead, 13 oracles); removal / leave / capability change lock the member row FOR UPDATE; F028-14 and D-017S-OQ-3; runbook mode 142 (prelude of the six policy tables);
preflight `RELEASE_PREFLIGHT_028R.sql`; contract test; Web and Mobile call sites switched (Mobile /control: Managers read the activity tab and approve).

**Proofs (EXECUTED):** PRE on d3e70ba0 (oracles answer about others: 6 for anon, 9 for authenticated; reservation decide / capability update races reproduced; R22-1 window on ticket approve; revoked Staff completes;
Manager refused on approve). POST: 13 oracles 42501 for anon / authenticated, no-identity versions answer only about the caller, RLS results identical (8 actors x 6 tables); races 660/660
(11 kinds x 4 revocations x 3 orders x 5), 0 deadlocks; F028-14 and approve as decided; role matrix 72 cells (69 identical, 3 intended); client flows 42/42 (old builds fail closed); fresh 1..142 on a
second server, reapply catalog identical, 140 chain refused, 22 drifted / partial states refused; runbook on a populated 141: 129 ms lock window, 0 deadlocks, 0 client errors. Regression: suites,
contracts (same 3 pre-existing failures), validator 980 / 142, Web / Mobile typecheck and tests.

**New findings:** F028R-1 (P3, JF-CLOSE-017): legacy reject_checklist_item (and v2) always fails 23514 (claim_status 'rejected' forbidden by the table CHECK). F028R-2 (P4): clients label 42501 JF028_AUTHORITY_ENDED as TRANSIENT.

**Owner questions:** OQ-028R-1 (_user_has_host_tier_v1), OQ-028R-2 (Web legacy publish v1), OQ-028R-3 (Host content writers outside Tier 1), OQ-028R-4 (F028-14 vs the JF-CLOSE-012 tested behaviour).

**Gates:** independent JF028 delta review; 028R preflight before / after 142 on a production clone and production (ACL rows, production-divergent body form, triggers, policies); 017C preflight exactly 41 more
expected MISMATCH rows; minimum clients Web a29547dfc558e83be0a63120b289844083b67d3a, Mobile c28143bb0071dfaaacd6e95a4b0d65736140c0b0; runbook mode 142.

**Next:** fresh independent JF028 delta review of this pass. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-authority-revocation-20261009/TASK_RECORD_JF028_P2_AUTHORITY_REVOCATION.md`.

### 2026-10-09T16:33:51.000Z JF-CLOSE-028 independent delta review 23 (P2 authority oracles and revocation, migration 142): REOPENED

- Bound heads:
  - Platform `cf61836e6eb2a076f9c01e192eeecd334c7b85d1` (parent `d3e70ba0`).
  - Web `a29547dfc558e83be0a63120b289844083b67d3a` (parent `7c5251a1`).
  - Mobile `c28143bb0071dfaaacd6e95a4b0d65736140c0b0` (parent `a1099a7f`).
- Manifest 142; 141 `DED904C4…65B94`; 142 `3EB6CF59…82AC`; 0 hash mismatches.
- Failing cases:
  - **FC-1 (F028-14):** an active Staff member without the completion key cannot complete an explicitly assigned item through any path. Generic v2: 42501. Assigned path: HOST_FORBIDDEN.
  - **FC-2 (F028-12 / F028-14):** a removed Manager, a former Owner and a removed exact-Event Manager complete an item assigned under the revoked relation through `complete_checklist_item_v2`.
- Passed:
  - X1 catalog: exactly the intended sets; 8 drifts refused; true 1..140 refused; reapply identical.
  - X2 oracles: 26/26 refused; RLS 64/64 identical.
  - X3 wrappers: underlying functions 42501; recheck raced.
  - X4 races: 540/540; R22-1 closed in behaviour.
  - X6 matrix: 108/110, no new admission; the 2 differences are Manager approve and FC-1.
  - X7 clients: switched; no false success.
  - X8: 48/51 suites identical, 3 explained; contracts; pins admit exactly 142; validator 980 / 142; runbook 663 ms, 0 client errors.
  - X9 ledger.
- New: R23-1 (P4), R23-2 (P4). Counters 0 / 0 / 15 / 42 / 29.
- Next: repair FC-1 / FC-2 (and decide OQ-028R-4 with the assigned path admitting active assigned Staff), then a fresh JF028 delta review.
- Nothing closed. No Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-142.
- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-authority-revocation-review23-20261009/INDEPENDENT_DELTA_REVIEW_23.md

### 2026-10-09T17:28:37.000Z JF-CLOSE-028 P2 cluster "authority oracles and revocation", pass 2 (review 23: FC-1, FC-2, R23-1, R23-2; D-017S-2A): implementer handoff

This is an implementer record. Nothing is closed.

- **State:** F028-14, F028-12, F028-08, R22-1, R23-1, R23-2 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; D-017S-OQ-3 pending independent review (unchanged by 143).
- **Heads:** Platform 07b60bcbf589adc603a18440a68022708f8cd7d3 (parent cf61836e); Web 3ea79f2d53698d4c58dff630ee2c0e304bffa8bf (parent a29547df); Mobile 331578fd5ea7109956411ab404f528d4b5878ca9 (parent c28143bb).
- **Migrations:** manifest 143; migration 143 `20261222120000_checklist_completion_authority_rechecked_under_locks_and_owner_branches_recheck_owner_v1.sql`, LF `F100FA52FD19D1E120AEBE5C5F18ECC258930D8376AE67D9C862B4BB03E823F3`, predecessor 142; 142 and earlier unchanged (142 LF `3EB6CF59...82AC`; 0 of 143 manifest hash mismatches).
- **Decision:** D-017S-2A = CHECKLIST_COMPLETION_AUTHORITY recorded verbatim (the Owner's corrected text; suffix A for the id collision with D-017S-2 = CLIENT_READ_RPCS_USE_THE_CANONICAL_VISIBILITY_HELPER).
- **Tasks:** JF-CLOSE-017, JF-CLOSE-019, JF-CLOSE-022 and JF-CLOSE-028 stay IN_PROGRESS; nothing VERIFIED.
- **Production:** PRODUCTION NOT_APPLIED for migrations 121-143.

**What was built:** `_checklist_completion_authority_locked_v1` (service-only; Event -> Host -> member / grantor rows -> exact-Event assignments KEY SHARE -> participant / ticket rows SHARE -> item FOR UPDATE -> D-017S-2A re-check); `complete_checklist_item_v3` and `complete_assigned_checklist_item_v2` (Staff surface, no key for an assigned item) decide through it; the consent marker `event_checklist_items_v2.assignment_consent_generation` (generation trigger only); R23-2 `create_host_member_invite_v5`, `revoke_host_member_invite_v4`, `update_host_staff_capabilities_v3` (Owner branch re-checks 'owner' under the lock); 5 superseded versions revoked from client roles; runbook mode 143 (prelude event_checklist_items_v2); read-only preflight `RELEASE_PREFLIGHT_028S2.sql`; contract test; 135-142 pins admit exactly 143; Web / Mobile call sites switched; R23-1 suites re-pointed.

**Proofs (EXECUTED):** PRE on cf61836e over PostgREST: FC-1 (Staff 07 without the key refused on both paths; demoted 03 refused) and FC-2 (removed Manager, former Owner after transfer, removed exact-Event Manager complete). A: fresh 1..143 (replay chain) and reapply (catalog identical); 143 refuses a 1..141 chain and 8 drifted / partial states (psql exit 3, catalog unchanged); catalog delta exactly the intended set; lock set = event_checklist_items_v2 only; runbook mode 143 on a populated 142 under load: attempt 1, 79 ms, 0 deadlocks, 13,350 client requests 0 errors, data fingerprint equal, reapply 73 ms. POST over PostgREST: completion matrix 86/86 (142 comparison shows FC-1 / FC-2); races 300/300, 0 deadlocks (7 completion kinds incl. participant removal and consent withdrawal, 3 R23-2 kinds with transfer; first / in flight / write first x 10); client flows 29/29 (shipped Mobile / Web functions; old builds 42501, nothing written); old names 42501; approve / reject unchanged. Regression: 51 suites (49 identical; the 2 differing are re-pointed); 124-127 team suites identical; the three re-pointed suites 104/0, 140/0, 165/9 (174/174 with production-like owners); contracts on LF exports parent 91 / task 92 files, the same 5 failures (3 pre-existing, 2 export-scope); 135-143 tests pass; pin mutation admits exactly 143; validator 986 / 143 PASS; Web typecheck 0 / root tsc 0, test:node 509/510, vitest 521 + 11 skipped (1 env load failure); Mobile tsc 0, node 591/591, Deno 295/296 (env).

**New findings:** F028R-3 (P3): manage_participant_v1 reject writes 'declined' (CHECK forbids) -> 23514. F028R-4 (P4): get_staff_event_operations_v1.can_complete still follows the key (Staff work page hides the button; My Tasks completes).

**Owner questions:** OQ-017S2A-1..4 (assignee-only completion; exact-Event crew under (a); no-relation users keep the consent request; pre-143 consents re-asked). OQ-028R-4 answered by D-017S-2A.

**Gates:** independent JF028 delta review of this pass before any Owner security-delta re-acceptance; RELEASE_PREFLIGHT_028S2.sql read-only on a restored production clone and production before / after 143 (ACL rows EXPECTED_AFTER_143 / NOT_YET_PRESENT -> MATCH; state POST_142 -> POST_143; section 3 BLOCK_REVIEW_UNEVIDENCED_CONSENT must be decided); after 143 RELEASE_PREFLIGHT_028R.sql shows the 5 superseded 142 functions authenticated = false (expected); minimum clients Web 3ea79f2d53698d4c58dff630ee2c0e304bffa8bf, Mobile 331578fd5ea7109956411ab404f528d4b5878ca9; runbook mode 143 after 142; all 142 / 141 / 140 / JF-CLOSE-022 gates unchanged.

**Next:** fresh independent JF028 delta review of this pass. Record: `C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-authority-revocation-pass2-20261009/TASK_RECORD_JF028_P2_AUTHORITY_REVOCATION_PASS2.md`.

### 2026-10-09T18:12:39.000Z JF-CLOSE-028 independent delta review 24 (P2 authority oracles and revocation, pass 2, migration 143): CLOSED

- Bound heads:
  - Platform `07b60bcbf589adc603a18440a68022708f8cd7d3` (parent `cf61836e`).
  - Web `3ea79f2d53698d4c58dff630ee2c0e304bffa8bf` (parent `a29547df`).
  - Mobile `331578fd5ea7109956411ab404f528d4b5878ca9` (parent `c28143bb`).
- Manifest 143; 142 `3EB6CF59…82AC`; 143 `F100FA52FD19D1E120AEBE5C5F18ECC258930D8376AE67D9C862B4BB03E823F3`; 0 hash mismatches; no migration <= 142 touched.
- Executed, all PASS:
  - Y1 catalog: +6 functions (helper service-only), 1 trigger body, 5 ACL-only, 1 column; anon / authenticated / PUBLIC sets unchanged in size (authenticated exactly +5 / -5); 14 drifts / partials refused (exit 3, catalog unchanged); true 1..141 chain refused; reapply identical.
  - Y2 matrix 108/108 (Host + personal Event, 26 actor kinds; reassign-to-self and claim paths ok).
  - Y3 races 330/330, 0 deadlocks; R23-2 in flight refused with `owner` (142: `content`).
  - Y4 consent marker trigger-only; client writes refused or overwritten; pre-143 consent blocked by preflight 028S2 and refused until re-asked.
  - Y5 Tier 1 races 90/90; oracles 6/6; wrappers not bypassable; approve 8/8.
  - Y6 shipped adapters 57/57.
  - Y7: 47/51 suites identical, 4 explained (JF-CLOSE-012 104/104, host_members 140/0, venue 174/174 normalised); contracts; pins admit exactly 143; validator 986 / 143; runbook mode 143 committed in 69 ms under 48,565 client transactions with 0 failures.
  - Y8 ledger.
- Closed (INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE): F028-08, F028-12, F028-14, R22-1, R23-1, R23-2. D-017S-OQ-3 independently confirmed.
- New: R24-1 (P4), R24-2 (P3). Counters 0 / 0 / 12 / 44 / 28.
- Next: Owner security-delta re-acceptance of the cluster; preflight 028S2 section 3 decision (re-ask procedure, R24-1); R24-2 Owner decision.
- No Owner acceptance. Nothing VERIFIED. PRODUCTION NOT_APPLIED for migrations 121-143.
- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-authority-revocation-review24-20261009/INDEPENDENT_DELTA_REVIEW_24.md

# HANDOFF - JF-CLOSE-028 security delta owner reacceptance for the authority-oracles-and-revocation cluster (2026-10-09)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-AUTHORITY-REVOCATION OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 07b60bcb / Web 3ea79f2d / Mobile 331578fd (migrations 142-143). F028-08, F028-12, F028-14, R22-1, R23-1, R23-2 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED; D-017S-OQ-3 = IMPLEMENTED_AND_VERIFIED. Nothing VERIFIED.
- Confirmed present: D-028-ORACLE-1, D-028-REVOCATION-1, D-028-REVOCATION-1-SCOPE, D-017S-2A.
- Owner answers: D-017S2A-OQ-1 = COMPLETION_IS_ASSIGNEE_ONLY; D-017S2A-OQ-2 = EXACT_EVENT_CREW_COUNTS_UNDER_A; D-017S2A-OQ-3 = CONSENT_REQUEST_FOR_NO_RELATION_USERS_UNCHANGED; D-017S2A-OQ-4 = PRE_143_CONSENTS_ARE_RE_ASKED; D-028R-OQ-1 = USER_HAS_HOST_TIER_STAYS; D-028R-OQ-2 = ROUTED_TO_THE_LIFECYCLE_CLUSTER; D-028R-OQ-3 = TIER_2_RESIDUAL; D-028R-OQ-4 = ANSWERED_BY_D-017S-2A.
- Dispositions: R24-2 P3 COMPLETION_FIELDS_ARE_RPC_ONLY + F028R-1 / F028R-3 P3 -> lifecycle cluster (JF-CLOSE-017 / JF-CLOSE-013), before release candidate; R24-1 P4 runbook gate G6; F028R-2 / F028R-4 -> JF-CLOSE-027.
- Counters recomputed: P0 0, P1 0, P2 12, P3 44, P4 28 (unchanged). Next task NOT chosen (Owner selects).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019; ORPHAN-CLEANUP-022 (P3) orphan objects F019S-1 + RC-G (sweep never-referenced objects older than signed-upload TTL plus grace), JF-CLOSE-022; R24-2 (P3) COMPLETION_FIELDS_ARE_RPC_ONLY: client UPDATE policy on event_checklist_items_v2 excludes completion fields, lifecycle cluster (JF-CLOSE-017 / JF-CLOSE-013); F028R-1 (P3) checklist reject fails 23514, lifecycle cluster (JF-CLOSE-017 / JF-CLOSE-013); F028R-3 (P3) participant reject fails 23514, lifecycle cluster (JF-CLOSE-017 / JF-CLOSE-013). REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part); venue media production rollout gates G1-G5 for migrations 140-141 (R22S-2 production part); authority/revocation production rollout gates G1-G6 for migrations 142-143.
- Gates (migrations 142-143, PRODUCTION NOT_APPLIED for migrations 121-143; gates, NOT done): G1 preflights tools/jf028r-authority-revocation/RELEASE_PREFLIGHT_028R.sql, tools/jf028r-authority-revocation/RELEASE_PREFLIGHT_028S2.sql (section 3 decided: D-017S2A-OQ-4 PRE_143_CONSENTS_ARE_RE_ASKED) and tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql run read-only on a restored production clone and on production, before and after 142 / 143 (expected rows as recorded by passes 1-2 and reviews 23-24); G2 the production-only ACL set re-checked after the 64 revocations; G3 wrapped ticket functions' underlying bodies service-only in production (approve_ticket_by_id_v2, checkin_ticket_by_id_v3, checkin_ticket_v2, undo_checkin_ticket_v3, staff_checkin_ticket_v2 as executed locally by review 24 Y5); G4 minimum client versions: Web 3ea79f2d and Mobile 331578fd (older builds fail closed); G5 runbook modes 142 (6-table prelude: events, event_participants, event_share_groups, event_modules, event_checklists_v2, event_checklist_items_v2) then 143 (tools/jf022-apply-runbook/apply_022s_migration.sh); G6 R24-1: the runbook / preflight 028S2 section 3 text documents the re-ask procedure unassign -> request -> accept (not yet present in the runbook text at Platform 07b60bcb; documentation pending).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-authority-revocation-20261009/OWNER_REACCEPTANCE_RECORD.md

## JF-CLOSE-028 P2 cluster "event lifecycle and audience" - implementer pass (2026-10-09T19:42:25.000Z)

- Status: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW for F028-05, F028-06, F028-07, F028-15, F014S-N1, F028D2-02, F028R-1, F028R-3, R24-2; D-028R-OQ-2 implemented pending review. Nothing closed; no Owner acceptance; JF-CLOSE-028 NOT VERIFIED.
- Heads: Platform f6060f8982642c2af5b727ea2d18a2971fa0d5dc, Web 12b15b6fc1d12d44185059bb5d1bbe19183e3b70, Mobile 6adbd3726c2fa51b69420cd8d3333c94ecb9a4cd. Manifest 144; migration 144 LF SHA-256 8D8644B921D6CE1AB44FD18DDBD11BC03FFA986F551286FA85CE365972A3E6F2; 1-143 unchanged. PRODUCTION NOT_APPLIED for 121-144.
- Decisions recorded: D-LIFE-1..4, the R24-2 disposition, D-028R-OQ-2 (verbatim in DECISIONS.md).
- What changed: one lifecycle function + five predicates decide discovery / feed / venue page, ticket request / buy / claim / finalize, seat availability, reservations, RSVP, ticket and participant check-in; protected fields only through the projection helper (pending rows outside the audience: placeholder); no client DELETE on events (draft: trash_draft_event_v2; published / live: transition_event_status_v4 'cancel'); rejects write the CHECK-allowed values; completion fields RPC-only; publish v1 revoked.
- Proofs: PRE 23/23 reproduced; lifecycle matrix 3,276/3,276 on 144 (660 nonconforming on 143); POST HTTP 138/138; client flows 45/45 (old builds fail closed); apply states incl. 14 refusals and a production-form 143; runbook mode 144: 102 ms under load, 0 errors, 0 deadlocks; contracts / pins / validator (992 / 144) green; Web / Mobile typecheck and tests at their recorded baselines.
- Next: fresh independent JF028 delta review of this pass. Owner questions OQ-LIFE-1..9 open; F028D-02 facts listed. Gates: RELEASE_PREFLIGHT_028L.sql before / after 144 (status / event_state inventory to the Owner), 017C +19 / 028R +6 expected MISMATCH rows after 144, minimum client versions above, runbook mode 144.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-lifecycle-audience-20261009/TASK_RECORD_JF028_P2_LIFECYCLE_AUDIENCE.md

### 2026-10-09T20:38:52.000Z JF-CLOSE-028 independent delta review 25 (P2 event lifecycle and audience, migration 144): REOPENED

- Bound heads:
  - Platform `f6060f8982642c2af5b727ea2d18a2971fa0d5dc` (parent `07b60bcb`).
  - Web `12b15b6fc1d12d44185059bb5d1bbe19183e3b70` (parent `3ea79f2d`).
  - Mobile `6adbd3726c2fa51b69420cd8d3333c94ecb9a4cd` (parent `331578fd`).
- Manifest 144; 143 `F100FA52…E823F3`; 144 `8D8644B921D6CE1AB44FD18DDBD11BC03FFA986F551286FA85CE365972A3E6F2`; 0 hash mismatches; no migration <= 143 touched.
- Executed:
  - Z1 catalog: +32 functions, 30 ACL-only, 2 policies, 1 dropped, 1 trigger, events ACL; anon +11/-8, authenticated +29/-30, PUBLIC -2; 10 refusals; reapply identical.
  - Z2 matrix: 15,996/15,996.
  - Z3: HTTP 312/312; races 60/60, 0 deadlocks.
  - Z4: 46/46.
  - Z5: 21/21 with a real Storage upload.
  - Z6: wrappers and production-form md5 6/6.
  - Z7: 29/31 (2 FAIL).
  - Z8: suites, contracts, pins, validator 992/144, typechecks, runbook under load (committed, 377 ms, 0 errors), preflight 028L.
- Failing cases:
  - R25-1 (P2): `get_my_pending_gift_claims_v1` leaks title / location / poster outside the audience.
  - R25-2 (P3): the Web legacy discard does a direct DELETE (silent).
  - R25-3 (P3): the Web legacy checklist reject false success.
- REOPENED: F014S-N1, F028-15, F028R-1 (failing cases); F028-05, F028-06, F028-07, F028D2-02, F028R-3, R24-2 (own checks passed; stay with the set). D-028R-OQ-2 own check passed, not verified.
- New: R25-1 .. R25-8. Counters 0 / 0 / 13 / 48 / 31.
- Next: a repair pass for R25-1 .. R25-3, then a fresh independent JF028 delta review; Owner decisions R25-4, OQ-LIFE-5.
- No Owner acceptance. Nothing VERIFIED. PRODUCTION NOT_APPLIED for migrations 121-144.
- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-lifecycle-audience-review25-20261009/INDEPENDENT_DELTA_REVIEW_25.md

### 2026-10-09T21:42:18.000Z JF-CLOSE-028 P2 event lifecycle and audience, pass 2 (implementer; migration 145): REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW

- Heads: Platform `80687923728a9b2fe583978c0f8be1a5f038b72e` (parent `f6060f89`), Web `439c7a09f13fd81ee06b23576f5cb3db3dbddc03` (parent `12b15b6f`), Mobile `b119401266525aef5a5ce0fa87621be855880ce6` (parent `6adbd372`).
- Manifest 145; 145 `20261224120000_every_event_projection_through_the_helper_and_issuance_needs_an_open_event_v1.sql`, LF SHA-256 `C1F8CCDFF37378052B49A112E4BCFC1773F3FDD929CE0E8F7F952D37E701F348`; 1-144 unchanged (144 `8D8644B9…5A3E6F2`).
- Owner decisions recorded verbatim: D-LIFE-5, D-LIFE-6, the R25-4 disposition (D-LIFE-R25-4-DISPOSITION; OQ-LIFE-10 default refuse), D-028-WEB-ROOT-EXPO-TREE-NOT-SHIPPED.
- Repair: 8 client projections that joined events directly converted to the projection helper (gift claims, claim preview, ticket by id, own media x3, my checklist tasks; the guest's reservation notification through the guest's audience) and public_verify_checkin revoked; create_event_ticket_v3 and transfer_gift_ticket_v2 (OQ-LIFE-5, authority inside) need an Event open for ticket sales; get_event_sessions_v3 purchase_open from the predicate; start_event_v3 through transition v4; 14 superseded names revoked; post-image D-LIFE-5 allowlist (44 entries).
- Executed: PRE 14 + race 5/5 reproduced; apply states (14 refusals, production form passes); POST HTTP 210/210; races 10/10 (0 deadlocks); review 25 specials 112/112; client flows 27/27 + Dashboard 6/6; preflight 028L2; suites 51/51 identical; contracts, pins (exactly 145), validator 998/145; runbook 145 under load (255 ms, 0 errors); Web / Mobile typecheck and tests at baseline.
- States: F014S-N1, F028-05, F028-06, F028-07, F028-15, F028D2-02, F028R-1, F028R-3, R24-2, R25-1, R25-4, R25-6, R25-7 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; R25-2, R25-3 = ROUTED_NOT_SHIPPED_SIMPLIFICATION. Counters unchanged 0 / 0 / 13 / 48 / 31.
- Owner questions: OQ-LIFE-10 (implemented default refuse), OQ-LIFE-11 (D-LIFE-6 holder reading), OQ-LIFE-12 (D-LIFE-5 by class).
- Next: a fresh independent JF028 delta review of this pass; then Owner security-delta re-acceptance. Gates: preflight 028L2 before / after 145; minimum clients Mobile `b119401266525aef5a5ce0fa87621be855880ce6` / Web `439c7a09f13fd81ee06b23576f5cb3db3dbddc03`; runbook mode 145 after 144.
- No Owner acceptance. Nothing VERIFIED. PRODUCTION NOT_APPLIED for migrations 121-145.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-lifecycle-audience-pass2-20261009/TASK_RECORD_JF028_P2_LIFECYCLE_AUDIENCE_PASS2.md

## 2026-10-09T22:26:17.000Z JF-CLOSE-028 independent delta review 26 (P2 lifecycle / audience pass 2, migration 145): REOPENED

- Verdict REOPENED on R26-1: the D-LIFE-5 post-image allowlist assertion and preflight 028L2 miss unlisted readers written `SELECT * FROM public.events` (SETOF events), as a comma join, or with a quoted `"events"` (planted readers pass reapply; shipped get_control_host_events is unlisted and undetected, host-only gated). No protected-field exposure to a non-audience caller was found.
- Passed on 145: catalog delta (+13 fn, 11 ACL-only; 15 drift refusals), AA3 projection matrix 116/116, gift flow 30/30 (incl. a real purchase + provider confirmation + token claim), issuance 128/128, start race 10/10, review 25 regression (matrix 15,996/15,996 identical outcomes; specials 112/112; DELETE / trash / cancel 312/312; cancel race), suites / contracts / pins (exactly 145) / validator 998/145 / clients, runbook mode 145 under load (attempt 1, no prelude, measured lock set: temp tables only), shipped client modules 72/72.
- States: F014S-N1, R25-1 REOPENED (failing case R26-1); F028-05, F028-06, F028-07, F028-15, F028D2-02, F028R-1, F028R-3, R24-2, R25-4, R25-6, R25-7 REOPENED (own check passed). New R26-1 (P3), R26-2 (P4), R26-3 (P4). Counters 0 / 0 / 13 / 49 / 33.
- Next: repair R26-1 (complete the D-LIFE-5 enumeration in the post-image and preflight 028L2; classify or convert get_control_host_events), Owner decision R26-2, then a fresh independent JF028 delta review. PRODUCTION NOT_APPLIED for 121-145. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-lifecycle-audience-review26-20261009/INDEPENDENT_DELTA_REVIEW_26.md

### 2026-10-09T23:23:58.000Z JF-CLOSE-028 P2 event lifecycle and audience, pass 3 (implementer; migration 146): REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW

- Heads: Platform `c8c103096e057bc3d5ca150a8168706cf9909309` (parent `80687923`), Web `81df32b533aea84c2eb6759ac9c2a70e5145b021` (parent `439c7a09`), Mobile `f44c9782f07d5483c7e0bf02699a94d77113f5c0` (parent `b1194012`).
- Manifest 146; 146 `20261225120000_event_readers_allowlisted_by_any_reference_and_start_needs_a_consistent_published_event_v1.sql`, LF SHA-256 `C73D4F4E992A9425351B0BF312ED298A9E46A46999296FB6B124B64D05AD3FCA`; 1-145 unchanged (145 `C1F8CCDF…E701F348`).
- Owner decisions recorded verbatim: D-LIFE-5A, the R26-3 disposition, R26-2 accepted; D-LIFE-7 (Owner answer in this session: close R26-3 on every client start path; the Web Dashboard call site switched too).
- Repair: `_event_reader_allowlist_audit_v1()` (D-LIFE-5A rule + 158-entry allowlist; post-image and preflight 028L3 call it); transition_event_status_v5 / start_event_v4 (consistent published start); v4 / start_event_v3 revoked from clients; Mobile control.v2 and Dashboard api.ts on v5.
- Executed: PRE (R26-1 three forms, R26-3 on both paths) reproduced; apply states (10 refusals); POST plants 16 refused + 1 not flagged + 1 stated limit; start proofs 53/54 (1 fixture CHECK, identical with v4); race 10/10; review 26's AA3 116/116, AA4 30/30, AA5 issuance PASS; client flows 10/10, old builds 4/4 fail closed; preflight 028L3 (writes nothing); suites 50 identical + 1 whitespace; contracts (same 5 failing files as parent), pins (exactly 146), validator 1004/146; runbook 146 under load (353 ms, 0 errors).
- Next: a fresh independent JF028 delta review of this pass; then the Owner security-delta re-acceptance. Gate: 028L3 on a restored production clone (production-only readers need a class before 146). Minimum builds: Mobile `f44c9782`, Web `81df32b5`.
- Nothing closed; JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-146. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-lifecycle-audience-pass3-20261010/TASK_RECORD_JF028_P2_LIFECYCLE_AUDIENCE_PASS3.md

## JF-CLOSE-028 delta review 27 (P2 lifecycle / audience pass 3, migration 146): REOPENED (2026-10-09T23:59:44.000Z)

- Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-lifecycle-audience-review27-20261010/INDEPENDENT_DELTA_REVIEW_27.md (fresh review-only session; procedural AI-session independence, not an external professional audit).
- Bound: Platform c8c10309 (parent 80687923), Web 81df32b5 (parent 439c7a09), Mobile f44c9782 (parent b1194012); manifest 146, 0 hash mismatches; no migration <= 145 touched.
- Failing cases: R27-1 (D-LIFE-5A call-edge regex evaded by a comment between the callee name and "("; exposure demonstrated on a planted function), R27-2 (get_event_public_highlights_v1 returns the poster of a public lifecycle-draft Event to anon). New R27-3 (P4).
- Passed: start (R26-3 / D-LIFE-7) 308/308 + race 10/10; matrix 15,996/15,996; AA3/AA4/AA5 276/276; DELETE 12/12; all 17 required AB2 forms refused in their plain spelling (comment-only flagged: over-inclusion); post-image = preflight on all 28 plants; guards; runbook mode 146 under load; pins admit exactly 146; validator 1004/146.
- Next: repair R27-1 / R27-2 / R27-3, then a fresh independent JF028 delta review; only then Owner security-delta re-acceptance. Counters 0/0/13/49/33 -> 0/0/13/51/34.

### 2026-10-10T07:47:33.000Z JF-CLOSE-028 P2 event lifecycle and audience, pass 4 (implementer; migration 147): REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW

- Heads: Platform `14372f33d4ba696896dfda6b0cfdc7e83f3db410` (parent `c8c10309`), Web `81df32b533aea84c2eb6759ac9c2a70e5145b021` (unchanged), Mobile `c1ab35c1aa700a2fe351081bb836958bc72f1751` (parent `f44c9782`).
- Manifest 147; 147 `20261226120000_public_highlights_gated_by_lifecycle_and_audience_and_reader_audit_v2_non_exhaustive_v1.sql`, LF SHA-256 `7B2BF686E5E6CFFEC12FE007FD28CF24D064C2F43C2DF35F68F932EA9598C0C7`; 1-146 unchanged (146 `C73D4F4E…05AD3FCA`).
- Owner decisions recorded verbatim: D-LIFE-5B (exposure is proven by a canary probe, not by text), the R27-2 disposition.
- Repair: get_event_public_highlights_v2 (lifecycle active / ended + canonical audience; v1 revoked; Mobile switched); `_event_reader_allowlist_audit_v2()` (R27-1 / R27-3 cheap misses; non-exhaustive by decision; post-image and preflight 028L4 call it); canary probe CANARY_PROBE_028L.mjs.
- Executed: PRE reproduced R27-2 and the R27-1 / R27-3 plants; the canary on 146 flagged highlights_v1 and every planted form and nothing else; A (21 refusals); POST canary on 147: 0 exposures over 531 functions (anon 204, stranger 531), every review-27 form flagged when planted; highlights matrix 18/18; AA3 116/116; suites 50 identical + 1 echo order; contracts, pins (exactly 147), validator 1010/147; runbook 147 under load (514 ms, 0 errors).
- Next: a fresh independent JF028 delta review of this pass (the canary probe is the primary instrument); then the Owner security-delta re-acceptance. Gate: preflight 028L4 and the canary probe on a restored production clone (0 exposures) before 144-147 apply. Minimum build: Mobile `c1ab35c1`.
- Nothing closed; JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-147. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-lifecycle-audience-pass4-20261010/TASK_RECORD_JF028_P2_LIFECYCLE_AUDIENCE_PASS4.md

## 2026-10-10T08:43:08.000Z JF-CLOSE-028 independent delta review 28 (P2 lifecycle / audience pass 4, migration 147): CLOSED

- Bound: Platform 14372f33d4ba696896dfda6b0cfdc7e83f3db410, Web 81df32b533aea84c2eb6759ac9c2a70e5145b021, Mobile c1ab35c1aa700a2fe351081bb836958bc72f1751; manifest 147 (147 LF 7B2BF686E5E6CFFEC12FE007FD28CF24D064C2F43C2DF35F68F932EA9598C0C7).
- Canary (committed tool on the reviewer's DB, 13 reviewer canaries): 0 exposures over 531 functions; sample 40/40; related rows 0; plants flagged by both tools. Highlights v2 168/168.
- 18 items INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE; D-028R-OQ-2 confirmed; new R28-1 (P3), R28-2 (P4); counters 0/0/6/45/31.
- Next: Owner security-delta re-acceptance of the lifecycle / audience cluster (reviews 25-28); OQ-LIFE-15 and R28-1 Owner decisions; preflight 028L4 + full canary on a restored production clone. PRODUCTION NOT_APPLIED for 121-147. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-lifecycle-audience-review28-20261010/INDEPENDENT_DELTA_REVIEW_28.md

# HANDOFF - JF-CLOSE-028 security delta owner reacceptance for the event lifecycle and audience cluster (2026-10-10)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-LIFECYCLE-AUDIENCE OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 14372f33 / Web 81df32b5 / Mobile c1ab35c1 (migrations 144-147, client commits, canary probe tool). F028-05, F028-06, F028-07, F028-15, F014S-N1, F028D2-02, F028R-1, F028R-3, R24-2, R25-1, R25-4, R25-6, R25-7, R26-1, R26-3, R27-1, R27-2, R27-3 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED; D-028R-OQ-2 = IMPLEMENTED_AND_VERIFIED. Nothing VERIFIED.
- Confirmed present: D-LIFE-1, D-LIFE-2, D-LIFE-3, D-LIFE-4, D-LIFE-5, D-LIFE-5A, D-LIFE-5B, D-LIFE-6, D-LIFE-7, D-LIFE-R25-4-DISPOSITION, D-LIFE-R26-2-ACCEPTED, D-LIFE-R26-3-DISPOSITION, D-LIFE-R27-2-DISPOSITION, D-028-WEB-ROOT-EXPO-TREE-NOT-SHIPPED, D-028R-OQ-2.
- Owner answers: D-LIFE-OQ-1 = ORDERS_PLACED_WHILE_OPEN_MAY_BE_CONFIRMED_LATER_NO_NEW_ORDERS_AFTER_CLOSE; D-LIFE-OQ-2 = ACQUISITION_AUDIENCE_IS_CAN_VIEW_PROJECTION_AUDIENCE_INCLUDES_HOLDERS; D-LIFE-OQ-3 = ENDED_EVENTS_STAY_ON_HOST_PROFILE_AS_HISTORY; D-LIFE-OQ-4 = ROW_VISIBILITY_OF_DIVERGENT_DRAFTS_IS_P4; D-LIFE-OQ-5 = TRANSFER_GIFT_TICKET_OPENED_WITH_AUTHORITY_INSIDE; D-LIFE-OQ-6 = CHECKIN_GRACE_WINDOW_4H_AFTER_ENDS_AT; D-LIFE-OQ-7 = CANCEL_MUST_NOTIFY_HOLDERS; D-LIFE-OQ-8 = SEAT_AVAILABILITY_TO_NON_MANAGERS_ONLY_WHILE_OPEN; D-LIFE-OQ-9 = CANCEL_ONLY_FROM_PUBLISHED_OR_LIVE; D-LIFE-OQ-10 = OWNER_COMP_ON_NON_OPEN_EVENT_REFUSED; D-LIFE-OQ-11 = AS_IMPLEMENTED; D-LIFE-OQ-12 = AS_IMPLEMENTED; D-LIFE-OQ-13 = OPERATOR_ONLY_CLASS_LABEL_ADDED_TO_THE_ALLOWLIST; D-LIFE-OQ-14 = TRIGGER_AND_VENDOR_SCHEMA_FUNCTIONS_IN_SCOPE_ACCEPTED; D-LIFE-OQ-15 = ENDED_PUBLIC_EVENTS_VISIBLE_TO_ANON_ARCHIVED_NEUTRAL.
- Dispositions: R28-1 P3 ANON_ROW_VISIBILITY_FOLLOWS_THE_LIFECYCLE_PREDICATE -> privacy cluster (F028-09 JF-CLOSE-021 / F028-16 JF-CLOSE-022), before release candidate; R28-2 P4 routed (tool exit code); R25-2 / R25-3 ROUTED_NOT_SHIPPED_SIMPLIFICATION; R25-5 + participant photos feed -> privacy cluster; R25-8 -> JF027. D-LIFE-OQ-6 (JF-CLOSE-017 with -020) and D-LIFE-OQ-7 (JF-CLOSE-024) functional, before release candidate. Refund on cancel: separate work item (none recorded).
- Counters recomputed: P0 0, P1 0, P2 6, P3 45, P4 31 (unchanged). Next task NOT chosen (Owner selects).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019; ORPHAN-CLEANUP-022 (P3) orphan objects F019S-1 + RC-G (sweep never-referenced objects older than signed-upload TTL plus grace), JF-CLOSE-022; R28-1 (P3) ANON_ROW_VISIBILITY_FOLLOWS_THE_LIFECYCLE_PREDICATE, privacy cluster (F028-09 JF-CLOSE-021 / F028-16 JF-CLOSE-022); D-LIFE-OQ-6 (functional) CHECKIN_GRACE_WINDOW_4H_AFTER_ENDS_AT, JF-CLOSE-017 with JF-CLOSE-020; D-LIFE-OQ-7 (functional) CANCEL_MUST_NOTIFY_HOLDERS, JF-CLOSE-024 (notifications). REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part); venue media production rollout gates G1-G5 for migrations 140-141 (R22S-2 production part); authority/revocation production rollout gates G1-G6 for migrations 142-143; lifecycle / audience production rollout gates G1-G6 for migrations 144-147.
- Gates (migrations 144-147, PRODUCTION NOT_APPLIED for migrations 121-147; gates, NOT done): G1 preflights tools/jf028l-lifecycle-audience/RELEASE_PREFLIGHT_028L.sql, RELEASE_PREFLIGHT_028L2.sql, RELEASE_PREFLIGHT_028L3.sql, RELEASE_PREFLIGHT_028L4.sql and the full tools/jf028l-lifecycle-audience/CANARY_PROBE_028L.mjs (no --only; R28-2 limits) run read-only on a restored production clone (production-only functions classified before apply) and on production, before and after 144-147; G2 tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql and tools/jf028r-authority-revocation/RELEASE_PREFLIGHT_028R.sql rows re-checked after 147 (expected rows as recorded by passes 1-4 and reviews 25-28); G3 the status x event_state DISAGREE inventory (preflight 028L section 4) reviewed by the Owner before rollout; G4 minimum clients Web 81df32b5, Mobile c1ab35c1, Platform apps/web 14372f33; G5 runbook modes 144, 145, 146, 147 in order, after 143 (tools/jf022-apply-runbook/apply_022s_migration.sh); G6 OQ-LIFE-6 / OQ-LIFE-7 functional items (D-LIFE-OQ-6 check-in grace window, D-LIFE-OQ-7 cancel notifies holders) done before release candidate.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-lifecycle-audience-20261010/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-10T10:23:24.000Z JF-CLOSE-028 P2 privacy of social data (implementer; migration 148): REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW

- Heads: Platform `1eae18919dbcff0341064ce3ac2f8eb32a6f85e1` (parent `14372f33`), Web `81df32b533aea84c2eb6759ac9c2a70e5145b021` (unchanged), Mobile `9746a69d2472691d283b3a9d4cd5d10728a3ac72` (parent `c1ab35c1`).
- Manifest 148; 148 `20261227120000_social_data_follows_visibility_and_audience_relics_server_awarded_reviewer_projection_v1.sql`, LF SHA-256 `109D1C8BBFC9D26DFD59A09098ED7D1C14118CF1FB7875A5AC985FDDF8CAD935`; 1-147 unchanged (147 `7B2BF686…98C0C7`).
- Owner decisions recorded verbatim: D-PRIV-1, D-PRIV-2, D-PRIV-3, D-PRIV-4, the R28-1 disposition (D-PRIV-R28-1-DISPOSITION).
- Repair: _viewer_may_see_user_social_v1 helper; no client SELECT USING (true) on a social table (relics self-only, RSVPs / reactions helper + Event audience, follows / host_follows both ends visible, host_reviews reviewer or Host team); v2 readers (relics, prestige, host stats, likers, standalone photos, participant feed, user media) and get_host_reviews_v1, v1 revoked; relics server-awarded (event_media / poll-vote triggers, sync_my_relics_v1; client grants and table writes revoked); _media_read_access_v1 friend branch needs the Event audience; like counts and recent reviews follow the rule; R28-1 events policies; D-LIFE-5A audit v3; runbook mode 148; preflight 028P; privacy canary probe. Mobile switched.
- Executed: PRE / POST over PostgREST (18 / 51 PASS), privacy canary PRE and POST (see the task record), A (first apply, catalog-level no-op reapply, 12 refusals), relic forgery refused for every client role and verb and the award path on its triggers, R28-1 matrix (40 Events x anon / stranger / participant), runbook 148 under load, preflights, suites 51/51 identical, AC5 sample unchanged, contracts / pins (exactly 148) / validator, Web and Mobile tests.
- Next: a fresh independent JF028 delta review of this pass (the privacy canary probe is the primary instrument); Owner questions OQ-PRIV-1..10. Gates: preflight 028P and the privacy canary on a restored production clone before 148; minimum Mobile build `9746a69d`.
- Nothing closed; JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-148. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-privacy-20261010/TASK_RECORD_JF028_P2_PRIVACY.md

## 2026-10-10T11:05:14.000Z JF-CLOSE-028 independent delta review 29 (P2 privacy of social data, migration 148): CLOSED

- Bound: Platform 1eae18919dbcff0341064ce3ac2f8eb32a6f85e1, Web 81df32b533aea84c2eb6759ac9c2a70e5145b021, Mobile 9746a69d2472691d283b3a9d4cd5d10728a3ac72; manifest 148 (147 LF 7B2BF686E5E6CFFEC12FE007FD28CF24D064C2F43C2DF35F68F932EA9598C0C7, 148 LF 109D1C8BBFC9D26DFD59A09098ED7D1C14118CF1FB7875A5AC985FDDF8CAD935).
- Committed privacy probe on the reviewer's 148 DB: 0 exposures, 535 functions, 222 positive controls (147 sensitivity: 158). Reviewer world: 147 1,475 exposures -> 148 0 outside the pre-existing gallery categories (R29-1 / R29-2); AD3 attacks 0; R28-1 matrix: only anon / stranger lose the public divergent-draft row; awards to the uploader only, sync idempotent; forgery 39/39 refused.
- F028-09, F028-16, R19-3, R25-5, F028P-1, R28-1 INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE; new R29-1 (P3), R29-2 (P3), R29-3 (P4); counters 0/0/4/44/32.
- Next: Owner security-delta re-acceptance of the privacy cluster; OQ-PRIV-1..10 (OQ-PRIV-1 with R29-1 / R29-2), R29-3 scope, relic backfill OQ-PRIV-5; preflight 028P + CANARY_PROBE_028P / 028L on a restored production clone before / after 148. PRODUCTION NOT_APPLIED for 121-148. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-privacy-review29-20261010/INDEPENDENT_DELTA_REVIEW_29.md

# HANDOFF - JF-CLOSE-028 security delta owner reacceptance for the privacy-of-social-data cluster (2026-10-10)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-PRIVACY OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 1eae1891 / Web 81df32b5 / Mobile 9746a69d (migration 148, Mobile 9746a69d, privacy preflight and canary tools). F028-09, F028-16, R19-3, R25-5, F028P-1, R28-1 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. Nothing VERIFIED.
- Confirmed present: D-PRIV-1, D-PRIV-2, D-PRIV-3, D-PRIV-4, D-PRIV-R28-1-DISPOSITION.
- Owner decisions: D-PRIV-5 = AGGREGATE_COUNTS_ARE_PUBLIC_TOTALS_LISTS_FOLLOW_VISIBILITY; D-PRIV-OQ-1 = BLOCK_AND_PENDING_DELETION_HIDE_EVERYWHERE; D-PRIV-OQ-5 = RELIC_BACKFILL_COUNT_ON_CLONE_THEN_DECIDE; D-012S-OQ4 / F028D-02 = ATTENDANCE_PROOF_RULE (F028D-02 DECIDED_AWAITING_IMPLEMENTATION); WORK-ITEM-REFUND-ON-CANCEL -> JF-CLOSE-014 with -023, REQUIRED_BEFORE_PUBLIC_LAUNCH.
- Interim states (Owner to confirm in JF027 surface review): D-PRIV-OQ-4 (OQ-PRIV-4), D-PRIV-OQ-6 (OQ-PRIV-6), D-PRIV-OQ-7 (OQ-PRIV-7), D-PRIV-OQ-8 (OQ-PRIV-8), D-PRIV-OQ-9 (OQ-PRIV-9), D-PRIV-OQ-10 (OQ-PRIV-10).
- Next P2 packet (edge cluster plus privacy residuals), NOT started: F028-10, F028-11, R29-1, R29-2, R29-3, F028D-02.
- Counters recomputed: P0 0, P1 0, P2 4 (F028-10, F028-11, F028D-02, R9-3), P3 44, P4 32 (unchanged).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019; ORPHAN-CLEANUP-022 (P3) orphan objects F019S-1 + RC-G (sweep never-referenced objects older than signed-upload TTL plus grace), JF-CLOSE-022; D-LIFE-OQ-6 (functional) CHECKIN_GRACE_WINDOW_4H_AFTER_ENDS_AT, JF-CLOSE-017 with JF-CLOSE-020; D-LIFE-OQ-7 (functional) CANCEL_MUST_NOTIFY_HOLDERS, JF-CLOSE-024 (notifications); D-PRIV-5 (functional) AGGREGATE_COUNTS_ARE_PUBLIC_TOTALS_LISTS_FOLLOW_VISIBILITY, JF-CLOSE-021 with JF-CLOSE-027; R29-1 (P3), R29-2 (P3), R29-3 (P4) BLOCK_AND_PENDING_DELETION_HIDE_EVERYWHERE (D-PRIV-OQ-1), next P2 packet (edge cluster plus privacy residuals). REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part); venue media production rollout gates G1-G5 for migrations 140-141 (R22S-2 production part); authority/revocation production rollout gates G1-G6 for migrations 142-143; lifecycle / audience production rollout gates G1-G6 for migrations 144-147; privacy production rollout gates G1-G6 for migration 148. REQUIRED_BEFORE_PUBLIC_LAUNCH: WORK-ITEM-REFUND-ON-CANCEL owner JF-CLOSE-014 with JF-CLOSE-023, REQUIRED_BEFORE_PUBLIC_LAUNCH (paid tickets on a cancelled Event are refunded per the commerce provider flow; exact mechanics are a product/finance decision to be recorded before implementation)..
- Gates (migration 148, PRODUCTION NOT_APPLIED for migrations 121-148; gates, NOT done): G1 tools/jf028p-privacy/RELEASE_PREFLIGHT_028P.sql and the privacy canary tools/jf028p-privacy/CANARY_PROBE_028P.mjs (with tools/jf028l-lifecycle-audience/CANARY_PROBE_028L.mjs) run read-only on a restored production clone, and the preflight on production, before and after 148: only MATCH / POST_148 after; exposures 0, positive controls > 0, remaining_canary_rows 0; production-only UNLISTED_HIT classed before 148; G2 the probe world on the restored clone extended with the three additions review 29 named: a city-memory (system-managed) Event, a pending-account-deletion subject and a Staff caller; G3 after 148: tools/jf017c-rpc-contract/RELEASE_PREFLIGHT_017C_ACL.sql +12 MISMATCH rows (82 -> 94, the 12 functions 148 takes from the client roles) and tools/jf028l-lifecycle-audience/RELEASE_PREFLIGHT_028L4.sql 6 UNLISTED_HIT / 4 LISTED_NOT_HIT rows expected; G4 apply only through runbook mode 148, after 147 (tools/jf022-apply-runbook/apply_022s_migration.sh); G5 minimum Mobile build >= 9746a69d; Web unchanged (81df32b5); G6 relic backfill decision (D-PRIV-OQ-5 RELIC_BACKFILL_COUNT_ON_CLONE_THEN_DECIDE): preflight 028P section 5 counted on a restored clone, then the Owner decides; no automatic rewrite.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-privacy-20261010/OWNER_REACCEPTANCE_RECORD.md

### 2026-10-10T14:49:28.000Z JF-CLOSE-028 P2 edge authority / privacy residuals / attendance proof (implementer; migration 149): REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW

- Heads: Platform `a00defdf8f95de8f1994a58b8de8ea19c4f417d3` (parent `1eae1891`), Web `81df32b533aea84c2eb6759ac9c2a70e5145b021` (unchanged), Mobile `f352dc20be4b2a43313933d30f79ca44fecbb94b` (parent `9746a69d`).
- Manifest 149; 149 `20261228120000_attendance_proof_media_access_v2_public_totals_and_edge_dispatch_outcomes_v1.sql`, LF SHA-256 `3B89837C20A79EE3366372754B11907CC721EFCB1A6C13A4CDE4CD1DA44A01CB`; 1-148 unchanged (148 `109D1C8B…CAD935`).
- Owner decisions recorded verbatim: D-EDGE-1, D-EDGE-2, D-PRIV-6; the F028D-02 release class REQUIRED_BEFORE_RELEASE_CANDIDATE (D-012S-OQ4-RELEASE-CLASS); D-PRIV-OQ-1, D-012S-OQ4, D-PRIV-5 confirmed present.
- Repair: one attendance predicate (_user_attended_event_v1) and new consumer versions (reviews, Host ratings, memory comments, relic / profile attendance counts); media helper v2 (block, pending deletion, lifecycle in every branch; D-PRIV-6), v1 delegates; lifecycle-aware audience helper (R29-3); one event_media policy; gallery v3 / user media v3; highlights and the dashboard gallery v1 in place; pending-deletion counterparts hidden in reviews and follow edges; public-total counters (v2 / host stats v3); edge dispatch outcome table + sweep; account-deletion recover through ops_get_session_authority_v1; a verify_jwt entry for every function directory; loud secret-auth refusals; runbook mode 149; preflight 028E. Mobile switched (no follower-count "—").
- Executed: PRE on 1eae1891 (edge 20/20 incl. the silent 401 and the legacy-flag recover; HTTP 47/47); POST (edge 27/27 end to end through GoTrue -> trigger -> pg_net -> Kong -> edge runtime; HTTP 97/97 incl. the attendance matrix and the counters; client flows 9/9); privacy canary (extended world) and the committed tool on 149; A (fresh chains on a second stack, reapply, refusals); runbook 149; contracts (14 earlier tests widened, pin mutation exactly 149); Mobile / Edge tests. Details: the task record.
- Next: a fresh independent JF028 delta review of this pass (privacy canary with the review-29 world; edge runtime proofs); Owner questions in the record. Gates: deploy every changed Edge function and config.toml together with 149; Vault secrets present; preflight 028E; minimum Mobile build `f352dc20`.
- Nothing closed; JF-CLOSE-028 NOT VERIFIED. PRODUCTION NOT_APPLIED for 121-149. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-edge-residuals-attendance-20261010/TASK_RECORD_JF028_P2_EDGE_RESIDUALS_ATTENDANCE.md

## 2026-10-10T15:31:41.000Z JF-CLOSE-028 independent delta review 30 (P2 edge authority, privacy residuals, attendance proof, migration 149): REOPENED

- Bound: Platform a00defdf8f95de8f1994a58b8de8ea19c4f417d3 (parent 1eae1891), Web 81df32b533aea84c2eb6759ac9c2a70e5145b021, Mobile f352dc20be4b2a43313933d30f79ca44fecbb94b (parent 9746a69d); manifest 149 (148 LF 109D1C8BBFC9D26DFD59A09098ED7D1C14118CF1FB7875A5AC985FDDF8CAD935, 149 LF 3B89837C20A79EE3366372754B11907CC721EFCB1A6C13A4CDE4CD1DA44A01CB).
- Failing case R30-1 (P3): get_participant_photos_feed_v2 hides a private-profile uploader's photo on a public Event from that Event's participants (gallery v3 shows it): a D-PRIV-6 denial. Repro: scripts/feed_dpriv6.mjs, out/ae3_ae5_ae6/FEED_DPRIV6.txt.
- Passed: edge 62/62 + end-to-end dispatch (delivered / HTTP_401 / HTTP_404 / TRANSPORT_ERROR / NO_RESPONSE recorded); residuals 616/616; attendance 260/260; counters 12/12; canary 0 exposures (reviewer derivative on 149; 87 on 148), committed tool 15 ORACLE public-total hits (by design); own 30-function sample 0 hits; contracts / pins / validator / Mobile 593/593 / edge 256+2 pre-existing / three states / runbook under load 1,568 ms 0 deadlocks / preflight 028E.
- F028-10, F028-11, R29-1, R29-2, R29-3, F028D-02, D-PRIV-5 item: REOPENED (own check PASSED; stays counted); new R30-1 (P3), R30-2..R30-5 (P4); counters 0/0/4/44/32 -> 0/0/4/45/36.
- Next: repair R30-1 (home feed follows D-PRIV-6) or an Owner change of D-PRIV-6, then a fresh delta review; R30-2..R30-5 routed. PRODUCTION NOT_APPLIED for 121-149. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-edge-residuals-review30-20261010/INDEPENDENT_DELTA_REVIEW_30.md

## 2026-10-10T16:23:23.000Z - JF-CLOSE-028 P2 edge / residuals / attendance pass 2 (implementer): R30-1, R30-2, R30-4

- Heads: Platform 3c9f677a959ddefd4f08ecd2af98f2f0ddca1976 (parent a00defdf), Mobile cf257dc601e9af83e7af3a9e6e6e047c108ea994 (parent f352dc20), Web 81df32b533aea84c2eb6759ac9c2a70e5145b021 unchanged. Manifest 150; migration 150 `20261229120000_event_photos_in_the_feed_follow_the_event_audience_and_checkin_proof_needs_a_live_ticket_v1.sql` LF SHA-256 80571ADF96D203AC97A3AC49317EA8C755E4C5DF684B6B1C512DFD95D590FA97; 1-149 unchanged.
- Repair: get_participant_photos_feed_v3 (D-PRIV-6: Event photos to the Event audience; block / pending deletion / lifecycle through _media_read_access_v2; v2 revoked); _user_attended_event_v1 proof query (revoked / rejected ticket's proof does not count); D-LIFE-5A audit v5; preflight 028E reads cron.job (MANUAL only without pg_cron) and has the 150 rows; Mobile home feed + photos feed on v3.
- Executed: PRE on 149 (R30-1 and R30-2 reproduced; feed matrix 3 D-PRIV-6 denials); POST on 150 (feed matrix 399/399; review 30's AE3 616/616, AE5 260/260, AE6 12/12; canary derivative 0 exposures, committed tool 15 ORACLE public-total hits as on 149; R30-2 probe); fresh 1..150 = c149 + 150; reapply no-op; 150 refuses a 148 chain and 14 drifts; 028E with / without pg_cron; contracts / pins / validator / behaviour suites / Mobile tsc + tests. Details in the record.
- Not done here: runbook mode 150 (runbook outside the allowed set; measured lock set ACCESS SHARE on user_profiles only) - routed; R30-3, R30-5 routed; production.
- Next: a fresh independent JF028 delta review of this pass (review-30 set + R30-1 / R30-2 / R30-4). PRODUCTION NOT_APPLIED for migrations 121-150. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/p2-edge-residuals-pass2-20261010/TASK_RECORD_JF028_P2_EDGE_RESIDUALS_PASS2.md

## 2026-10-10T17:03:04.000Z JF-CLOSE-028 independent delta review 31 (P2 edge / residuals / attendance pass 2, migration 150): CLOSED

- Bound: Platform 3c9f677a959ddefd4f08ecd2af98f2f0ddca1976 (parent a00defdf), Web 81df32b533aea84c2eb6759ac9c2a70e5145b021, Mobile cf257dc601e9af83e7af3a9e6e6e047c108ea994 (parent f352dc20); manifest 150 (149 LF 3B89837C20A79EE3366372754B11907CC721EFCB1A6C13A4CDE4CD1DA44A01CB, 150 LF 80571ADF96D203AC97A3AC49317EA8C755E4C5DF684B6B1C512DFD95D590FA97).
- Catalog 149 -> 150: +feed v3 / -feed v2 for authenticated only; attendance change is the proof query only; guards 8/8. Own feed matrix 281/281 (149 sensitivity: 10 R30-1 cells fail); Mobile call shapes 36/36; other readers 890/891 (1 stricter model note); R30-2 73/73 (149: 33 fail); preflight 028E cron rows MANUAL / FAIL / PASS as specified; review-30 AE3 616, AE5 260, AE6 12 pass on 150; canary derivative 0 exposures; suites 124-127 PASS; pins admit exactly 150; Mobile tsc 0, 594/594; 150 under load 1,299 ms (AccessShare on user_profiles only).
- Ten items INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE; new R31-1 (P4); counters 0/0/1/42/34.
- Next: Owner security-delta re-acceptance of the edge / residuals / attendance cluster; runbook mode 150; preflight 028E and the privacy canary on a restored production clone after 150; Mobile cf257dc6 with 150. PRODUCTION NOT_APPLIED for 121-150. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-P2-edge-residuals-review31-20261010/INDEPENDENT_DELTA_REVIEW_31.md

# HANDOFF - JF-CLOSE-028 security delta owner reacceptance for the P2 edge / residuals / attendance cluster; checkpoint JF028_LOCAL_P2_QUEUE_COMPLETE (2026-10-10)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-EDGE-RESIDUALS-ATTENDANCE OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 3c9f677a / Web 81df32b5 / Mobile cf257dc6 (migrations 149-150, Edge functions + config.toml, preflight 028E). F028-10, F028-11, R29-1, R29-2, R29-3, D-PRIV-5 (functional item), R30-1, R30-2, R30-4 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED; F028D-02 = IMPLEMENTED_AND_VERIFIED (D-012S-OQ4). Nothing VERIFIED.
- Confirmed present: D-EDGE-1, D-EDGE-2, D-PRIV-6, D-012S-OQ4-RELEASE-CLASS. Added: D-ATT-R31-1 = ONLY_FINALISED_TICKETS_PROVE_ATTENDANCE; D-PRODUCT-1 = SEMI_PRO_ON_PREMISE_ORDERING_IS_V1_1_NOT_V1.
- Owner questions: interim (INTERIM_AS_IMPLEMENTED_OWNER_TO_CONFIRM_IN_JF027_SURFACE_REVIEW): OQ-ATT-2, OQ-EDGE-3; tool update: OQ-CANARY-1; OWNER_ATTENTION (not decided): OQ-ATT-1, OQ-ATT-3, OQ-ATT-4, OQ-PRIV-OQ1-A, OQ-PRIV-OQ1-B, OQ-PRIV5-A, OQ-PRIV6-A, OQ-PRIV6-B, OQ-EDGE-1, OQ-EDGE-2.
- Routed: R30-3 (tooling, with OQ-CANARY-1), R30-5 (JF-CLOSE-014 / -020), R31-1 (pre-Ring-3 hardening packet), R31-AF3-NOTE (JF-CLOSE-008).
- Phase: JF028_LOCAL_P2_QUEUE_COMPLETE; open P1 0, open P2 = R9-3 only. Next (NOT started): pre-Ring-3 packet (simplification + test debt + tooling + small hardening); then Ring 3 consolidated JF028 review; then JF027.
- Counters recomputed: P0 0, P1 0, P2 1 (R9-3), P3 42, P4 35 (review 31 held 0/0/1/42/34; +1 P4 R31-AF3-NOTE).
- REQUIRED_BEFORE_RELEASE_CANDIDATE: F017C-4 (P3) one visibility rule for the canonical public venue reads (archived venues), JF-CLOSE-019; ORPHAN-CLEANUP-022 (P3) orphan objects F019S-1 + RC-G (sweep never-referenced objects older than signed-upload TTL plus grace), JF-CLOSE-022; D-LIFE-OQ-6 (functional) CHECKIN_GRACE_WINDOW_4H_AFTER_ENDS_AT, JF-CLOSE-017 with JF-CLOSE-020; D-LIFE-OQ-7 (functional) CANCEL_MUST_NOTIFY_HOLDERS, JF-CLOSE-024 (notifications). REQUIRED_BEFORE_PRODUCTION: R9-3 account deletion on a legacy out-of-shape row, JF-CLOSE-008 + production preflight; D-022S-8 production rollout gates G1-G12 for migrations 133-137 (worker verified in production before public launch); RPC contract production rollout gates G1-G3 for migrations 138-139 (incl. the F028-17 production ACL part); venue media production rollout gates G1-G5 for migrations 140-141 (R22S-2 production part); authority/revocation production rollout gates G1-G6 for migrations 142-143; lifecycle / audience production rollout gates G1-G6 for migrations 144-147; privacy production rollout gates G1-G6 for migration 148; edge / residuals / attendance production rollout gates G1-G6 for migrations 149-150. REQUIRED_BEFORE_PUBLIC_LAUNCH: WORK-ITEM-REFUND-ON-CANCEL owner JF-CLOSE-014 with JF-CLOSE-023, REQUIRED_BEFORE_PUBLIC_LAUNCH (paid tickets on a cancelled Event are refunded per the commerce provider flow; exact mechanics are a product/finance decision to be recorded before implementation)..
- Gates (migrations 149-150, PRODUCTION NOT_APPLIED for migrations 121-150; gates, NOT done): G1 deploy the changed Edge functions together with supabase/config.toml with migration 149 (explicit verify_jwt per function, D-EDGE-2; modes as recorded by review 30); G2 Vault secrets present and equal to the function secrets (database-dispatched functions: transactional-email, push-dispatch, shared-media-deletion-worker, payments-reconcile); G3 tools/jf028e-edge/RELEASE_PREFLIGHT_028E.sql and the privacy canary with the review-29 world additions (city-memory Event, pending-deletion subject, Staff caller) on a restored production clone, before / after 149 and 150 (preflight also on production): 0 exposures, cron rows checked (MANUAL = pg_cron missing); G4 runbook mode 150 to be added in the pre-Ring-3 tooling packet; meanwhile apply 150 right after 149 by psql -v ON_ERROR_STOP=1 -f (149 through runbook mode 149 after 148); G5 hosted gateway behaviour verified (review 30 covered an emulation only); G6 minimum Mobile build >= cf257dc6 shipped with or after 150 (older builds call the revoked feed v2); Web unchanged (81df32b5).
- Next-phase data (read-only) and record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-edge-residuals-20261010/OWNER_REACCEPTANCE_RECORD.md

# HANDOFF - JF-CLOSE-028 Owner decisions on the attendance / privacy / edge Owner questions (2026-10-10)

- Recorded: D-ATT-OQ1, D-ATT-OQ3, D-ATT-OQ4, D-ATT-PROOF-ORDER, D-PRIV-OQ1-A, D-PRIV-OQ1-B, D-PRIV5-A, D-PRIV6-A, D-PRIV6-B, D-EDGE-OQ1, D-EDGE-OQ2; D-PRODUCT-1 addendum (V1.1 scoping deferred until after public launch). OWNER_ATTENTION pending: none.
- Hardening packet adds D-ATT-OQ1, D-ATT-OQ4, D-ATT-PROOF-ORDER, D-PRIV-OQ1-A, D-PRIV-OQ1-B (P4); 149-150 gate G7 (notify-transfer-* source).
- Counters: P0 0, P1 0, P2 1 (R9-3), P3 42, P4 36. Checkpoint JF028_LOCAL_P2_QUEUE_COMPLETE unchanged. PRODUCTION NOT_APPLIED for migrations 121-150. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-oq-attendance-privacy-edge-20261010/OWNER_DECISIONS_RECORD.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D1 (2026-10-10)

- Recorded: D-F028-32, D-RES-1, D-RES-2, D-RES-3, D-ATT-OQ4-A, D-ATT-Q4, D-ATT-Q5, D-ATT-Q6, D-ATT-Q7, D-ATT-Q8, D-ATT-Q9, D-PRIV-Q10, D-LIFE-Q11, D-PRIV-Q12, D-SEC-Q13, D-022-Q14, D-TEST-Q15, D-SIMP-Q16. F028-32 Owner-rated P2 REQUIRED_BEFORE_RELEASE_CANDIDATE (owner JF-CLOSE-028 D1).
- R9-3 production preflight gains the F028-32 exposure query (reservation_only Events with approved reservations; Events checked in by reservation).
- Counters: P0 0, P1 0, P2 2, P3 42, P4 36. Checkpoint JF028_LOCAL_P2_QUEUE_COMPLETE unchanged. PRODUCTION NOT_APPLIED for migrations 121-150. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d1-20261010/OWNER_DECISIONS_RECORD_D1.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D1 pass 1 (implementer, 2026-10-10)

- Platform 090aca9e (one packet commit, parent 3c9f677a): 151 audit v6 operator_only; 152 F028-32 reservation check-in proof; 153 one attendance predicate + venue path. Web / Mobile unchanged.
- Proofs: three states; F028-32 end to end; attendance matrix 1,114 / 0 failures; AE3 616 / AE6 12 unchanged, AE5 21 expected deltas; canary 0 exposures; lock sets + under load.
- New OPEN: F028D1-1 (P3), F028D1-2 (P4), F028D1-3 (P3), F028D1-4 (P4); OQ-D1-1. Counters P0 0, P1 0, P2 2, P3 44, P4 38.
- Next: fresh independent JF028 delta review of D1. PRODUCTION NOT_APPLIED for migrations 121-153. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d1-hardening-pass1-20261010/TASK_RECORD_JF028_D1_HARDENING_PASS1.md

### 2026-10-10T20:31:50.000Z JF-CLOSE-028 independent delta review 32 (pre-Ring-3 packet D1, migrations 151-153): CLOSED

- Bound: Platform 090aca9e (parent 3c9f677a), Web 81df32b5, Mobile cf257dc6; manifest 153, 0 of 153 LF hash mismatches. AG1-AG6 executed.
- F028-32, R31-1, D-ATT-OQ1 / D-ATT-OQ4 (with D-ATT-OQ4-A) / D-ATT-PROOF-ORDER functional items, D-LIFE-OQ-13 functional item: INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE.
- New R32-1 (P4, JF-CLOSE-028 with F028D1-2): a Host status change away from checked_in leaves reservations.checked_in_at and the proof row; the guest's check-in truth keeps has_checkin_proof true; a re-check-in sends a second notification. Attendance consumers are correct (status-based).
- Counters 0/0/2/44/38 -> 0/0/1/44/38. Next: Owner security-delta re-acceptance of the D1 closed set. PRODUCTION NOT_APPLIED for migrations 121-153. Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D1-hardening-review32-20261010/INDEPENDENT_DELTA_REVIEW_32.md

# HANDOFF - JF-CLOSE-028 Owner security-delta reacceptance of pre-Ring-3 packet D1 (2026-10-10)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-D1-HARDENING OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 090aca9e / Web 81df32b5 / Mobile cf257dc6 (migrations 151-153). F028-32, R31-1, D-ATT-OQ1 / OQ4 / PROOF-ORDER = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED; D-LIFE-OQ-13 = IMPLEMENTED_AND_VERIFIED (finding state). Nothing VERIFIED.
- D-EDGE-OQ-D1-1 = OPS_LOOKUP_STAYS_AUTHENTICATED_WITH_CANONICAL_OPS_AUTHORITY. D-ATT-Q8 wording confirmed. R32-1 P4 + F028D1-2 + F028D1-4 -> D3; F028D1-1 / F028D1-3 -> JF027.
- Gates 151-153 (NOT done): G1 151 -> 152 -> 153 only through runbook modes after 150; G2 before 152: RELEASE_PREFLIGHT_022S6.sql section A8b on production; F028-32 hotfix decided from its counts (D-F028-32) (A8b production count query = the F028-32 hotfix decision input); G3 preflight 028E before / after each on the restored clone and production (PRE_15x -> PASS, no FAIL); G4 152 ACCESS EXCLUSIVE on reservations and checkin_proofs until COMMIT (881 ms locally under load; time on the restored clone); G5 canary derivative on the restored clone after 153: 0 exposures; G6 no client minimum-build change (Mobile >= cf257dc6, Web 81df32b5); G7 the 149-150 gates G1-G7 remain.
- Counters: P0 0, P1 0, P2 1 (R9-3), P3 44, P4 38. PRODUCTION NOT_APPLIED for migrations 121-153. Next: D2 pass 1.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-d1-20261010/OWNER_REACCEPTANCE_RECORD_D1.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D2 pass 1 (implementer, 2026-10-10/11)

- Platform 922fab5e (one packet commit, parent 090aca9e): 154 Host-team moderation reads; 155 pending deletion hides comments and their counts; canary CANARY_PROBE_028P.mjs version 2. Web e2260371: the dashboard Gallery reads the moderation read. Mobile unchanged.
- Proofs: A three states / 23 refusals; B 980/980; C 100/100 (4 undecided -> OQ-D2-1); D R28-1 sweep 0 on 153 and 155 (no 156); E AE / AG3 0 D2 deltas, canary 0 exposures (15 public-total hits 0 by key); F under load 0 deadlocks.
- New OPEN: F028P-2 (P4). Owner questions OQ-D2-1, OQ-D2-2. Counters P0 0, P1 0, P2 1, P3 44, P4 39.
- Next: fresh independent JF028 delta review of D2. PRODUCTION NOT_APPLIED for migrations 121-155. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d2-privacy-pass1-20261010/TASK_RECORD_JF028_D2_PRIVACY_PASS1.md

# HANDOFF - JF-CLOSE-028 independent delta review 33, pre-Ring-3 packet D2 (privacy): REOPENED (2026-10-11T01:52:23.000Z)

- Verdict REOPENED at Platform 922fab5e, Web e2260371, Mobile cf257dc6 (migrations 154-155 NOT_APPLIED in production). Failing case R33-1 (P4 proposed): the dashboard Analytics screen calls the Host-team moderation read (AnalyticsPage.tsx:34 -> hooks.ts:460 -> api.ts:885 get_event_media_for_moderation_v1).
- Passed in review 33: 154 / 155 catalog delta, guards, lock sets and load; moderation matrix (authority, scope, lifecycle, removals under lock); pending-deletion comment rule (with D-PRIV-Q12-A); canary v2 (exact-key mask, the 15, mask-off control, 0 on 155); R28-1 sweep 0; regression (AE, AG3, suites, contracts, pins, Web / Mobile suites); ledger.
- Next (selection only, NOT started): pre-Ring-3 packet D2 pass 2 (implementer) for R33-1 (Analytics off the moderation read; Gallery keeps it), then a fresh independent JF028 delta review of D2. Owner rulings D-PRIV-Q12-A and D-PRIV-Q10-A applied by review 33 (hidden_by_user in moderation reads: packet D3).
- Counters 0/0/1/44/39 -> 0/0/1/44/40 (+R33-1). Nothing closed, nothing VERIFIED, no Owner acceptance recorded.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D2-privacy-review33-20261011/INDEPENDENT_DELTA_REVIEW_33.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D2 pass 2 (2026-10-11)

- Recorded: D-PRIV-Q10-B, D-R33-1, D-R33-O1, D-R33-O2, D-PRIV-Q12-A, D-PRIV-Q10-A. R33-1 Owner-rated P4 (Web, this pass); O1 accepted as disclosed; O2 -> R33-O2 (P4, packet D3).
- D-PRIV-Q10-B: Analytics uses the social gallery read; only the Gallery moderation screen calls the moderation reads; analytics team totals RPC = JF027 P4 product item.
- Counters: P0 0, P1 0, P2 1, P3 44, P4 41. PRODUCTION NOT_APPLIED for migrations 121-155. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d2-pass2-20261011/OWNER_DECISIONS_RECORD_D2_PASS2.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D2 pass 2 (implementer, 2026-10-11)

- Web 3d6deb22eea3c19389fcc4764adb79faff4e21eb (one commit, parent e2260371): Analytics on the social gallery read, Gallery on the moderation read (R33-1, D-PRIV-Q10-B). Platform / Mobile unchanged.
- D-PRIV-OQ1-A functional item and R33-1 = REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. Counters P0 0, P1 0, P2 1, P3 44, P4 41.
- Next: fresh independent JF028 delta review of D2. PRODUCTION NOT_APPLIED for migrations 121-155. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d2-privacy-pass2-20261011/TASK_RECORD_JF028_D2_PRIVACY_PASS2.md

# HANDOFF - JF-CLOSE-028 independent delta review 34, pre-Ring-3 packet D2 pass 2 (Web R33-1 repair): CLOSED (2026-10-11T06:48:43.000Z)

- Verdict CLOSED at Platform 922fab5e (unchanged), Web 3d6deb22 (parent e2260371), Mobile cf257dc6 (unchanged); migrations 154-155 NOT_APPLIED in production.
- Verified: Web diff (8 files; Analytics / types / eventGalleryMedia / fetchEventGallery / useEventGallery byte-equal to 81df32b5; moderation fetcher + hook used by GalleryPage only); Analytics -> get_event_gallery_v1 only (owner card 2 / 2), Gallery -> moderation read (5 rows incl. block-hidden and pending-deletion) for owner / manager, refused for Staff / crew / participant / stranger / friend / other Host / Ops / pending-deletion user / anon (HTTP, server-side render); new test fails on e2260371 sources and on 4 mutants; Web suites green; Platform / Mobile unchanged, review-33 AH2 / AH3 re-run 2,832 / 0 fail, identical to review 33.
- D2 items INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE: D-PRIV-OQ1-A (functional), R33-1, D-PRIV-OQ1-B, R30-3 / OQ-CANARY-1, D-PRIV-5 masking, R28-1 (D2).
- Next (selection only, NOT started): Owner security-delta re-acceptance of packet D2 (Platform 922fab5e, Web >= 3d6deb22, Mobile cf257dc6). Rollout: Web minimum 3d6deb22; review-33 Platform gates G1-G4, G6 stand.
- Counters 0/0/1/44/41 -> 0/0/1/44/38 (R33-1, D-PRIV-OQ1-B, R30-3 removed from open_p4). No new findings. Nothing VERIFIED, no Owner acceptance recorded.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D2-pass2-review34-20261011/INDEPENDENT_DELTA_REVIEW_34.md

# HANDOFF - JF-CLOSE-028 Owner security-delta reacceptance of pre-Ring-3 packet D2 (2026-10-11)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-D2-PRIVACY OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 922fab5e / Web 3d6deb22 / Mobile cf257dc6 (migrations 154-155, canary v2). D-PRIV-OQ1-A, R33-1, D-PRIV-OQ1-B, R30-3 / OQ-CANARY-1, D-PRIV-5 masking, R28-1 (D2) = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. Web minimum 3d6deb22 (e2260371 must not ship). Nothing VERIFIED.
- R34-O1 (P4, Owner rating) OPEN -> JF027 (Manager authority scope for ticket metrics), counted.
- D3a: D-LIFE-OQ-6, D-LIFE-OQ-7 / D-LIFE-Q11, D-PRIV-Q10-A, R32-1 + F028D1-2 + F028D1-4, D-R33-O2. D3b: F017C-4, ORPHAN-CLEANUP-022, R-A, R-C, R13-6, F028D7-02, ops_mfa_only audit class, F028P-2 preflight.
- Gates 154-155 (NOT done): G1 Web minimum 3d6deb22 (e2260371 must not ship); G2 Mobile >= cf257dc6 (no change); G3 154 -> 155 only through runbook modes 154 / 155 after 153 (no prelude; measured ACCESS SHARE only); 154 cannot run after 155 (review-33 G1); G4 preflight 028E before / after each on the restored clone and production: PRE_154 / PRE_155 -> PASS, 0 FAIL (review-33 G2); G5 canary v2 on the restored clone after 155: 0 exposures (review-33 G3); G6 read the 155 NOTICE (comments by pending-deletion authors that become hidden) on the restored clone before production (review-33 G4); G7 the 151-153 gates G1-G7 and every earlier gate remain; F028P-2: the release preflight reads the pg_net grants (review-33 G6).
- Counters: P0 0, P1 0, P2 1 (R9-3), P3 44, P4 39. PRODUCTION NOT_APPLIED for migrations 121-155. Next: D3a pass 1.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-d2-20261011/OWNER_REACCEPTANCE_RECORD_D2.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3a pass 1 (implementer, 2026-10-11)

- Platform 887055f9 (one packet commit, parent 922fab5e): 156 check-in window (ends_at + 4 h); 157 cancel notifies holders and cancels Event reservations through a deferred fan-out (queue + pg_cron worker; Owner decision D-028-D3A-M157-DEFERRED-FANOUT); 158 reservation check-in undo, proof retirement, badge stats; 159 moderation reads list uploader-hidden items and deleted-Event memory comments. Web ab3ee1c2: Gallery uploader-hidden flag. Mobile unchanged.
- Proofs: A fresh = main, 40 refusals; B / C / D 1,025 checks 0 fail; E 2,794 0 fail; F AE / AG3 0 deltas, canary 0, suites, contracts, Mobile, Web green; G 0 deadlocks under load, 4,800-holder cancel 45 ms + worker 3 runs.
- New OPEN: F028D3A-1..3 (P4). Owner question OQ-D3A-1. Counters P0 0, P1 0, P2 1, P3 44, P4 42. Gate G3: schedule the worker after 157.
- Next: fresh independent JF028 delta review of D3a; then D3b. PRODUCTION NOT_APPLIED for migrations 121-159. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3a-lifecycle-pass1-20261011/TASK_RECORD_JF028_D3A_LIFECYCLE_PASS1.md

# HANDOFF - JF-CLOSE-028 independent delta review 35, pre-Ring-3 packet D3a (migrations 156-159): CLOSED (2026-10-11T10:27:30.000Z)

- Verdict CLOSED at Platform 887055f9 (manifest 159), Web ab3ee1c2, Mobile cf257dc6 (unchanged); migrations 156-159 NOT_APPLIED in production.
- Verified on an own stack and own fixtures: catalog 155 -> 159 (authenticated +undo_checkin_reservation_v1 only; anon / PUBLIC 0; queue service-only); cancel = events + queue rows only; worker exact (5k / 20k holders, cancel via PostgREST 56 / 159 ms, kill mid-batch + concurrent re-run: 0 duplicates); pg_cron scheduled run delivered; grace matrix 1,372 cells x 2 (140 deltas, all decided); undo matrix (proof retired, fresh proof on re-check-in, F028D3A-1 symmetric); moderation 4,834 checks 0 fail + Web flag over HTTP; regressions (AE, AG3, canary v2 0, suites, contracts, pins, Mobile, Web) green.
- Items INDEPENDENTLY_CLOSED_AWAITING_OWNER_SECURITY_DELTA_REACCEPTANCE: D-LIFE-OQ-6, D-LIFE-OQ-7 / D-LIFE-Q11, R32-1, F028D1-2, F028D1-4, D-PRIV-Q10-A (functional), R33-O2.
- Owner rulings applied: D-LIFE-OQ-7-A (= D-028-D3A-M157-DEFERRED-FANOUT), D-LIFE-Q11-A (gap measured: 4 cells / 3 users + 2 / 1), F028D3A-1 ruling (symmetric).
- New: R35-1 (P4, proposed): fan-out drains 2,000 items / minute; a 20k-holder cancel takes ~12 minutes; ~30k items trip preflight 028E state:157 (15 min).
- Gates: G1 runbook modes 156-159 after 155 (157 prelude, Event writes wait <= ~0.6 s); G2 preflight 028E PRE -> PASS; G3 schedule the worker after 157 (pg_cron; MANUAL otherwise), cron + state:157 PASS; G4 canary v2 0 after 159; G5 Web >= ab3ee1c2, Mobile >= cf257dc6; G6 earlier gates.
- Next (selection only, NOT started): Owner security-delta re-acceptance of packet D3a; then packet D3b (incl. OQ-D3A-1 / D-LIFE-Q11-A, F028D3A-3, R35-1).
- Counters 0/0/1/44/42 -> 0/0/1/44/39. Nothing VERIFIED, no Owner acceptance recorded.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3a-lifecycle-review35-20261011/INDEPENDENT_DELTA_REVIEW_35.md

# HANDOFF - JF-CLOSE-028 Owner security-delta reacceptance of pre-Ring-3 packet D3a (2026-10-11)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-D3A-LIFECYCLE OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform 887055f9 / Web ab3ee1c2 / Mobile cf257dc6 (migrations 156-159, tools/jf028-d3a-lifecycle). D-LIFE-OQ-6, D-LIFE-OQ-7 / D-LIFE-Q11, R32-1, F028D1-2, F028D1-4, D-PRIV-Q10-A, R33-O2 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. Nothing VERIFIED.
- Decisions recorded: D-LIFE-OQ-7-A (alias D-028-D3A-M157-DEFERRED-FANOUT), D-LIFE-Q11-A (D3b), D-LIFE-OQ-7-B (worker time budget, D3b).
- F028D3A-1 CLOSED_BY_OWNER_ACCEPTANCE; F028D3A-2 P4 -> JF-CLOSE-024 / JF-CLOSE-027; F028D3A-3, R35-1 (P4) and review-35 O1 -> D3b.
- Gates 156-159 (NOT done): G1 156 -> 159 only through runbook modes 156-159 after 155 (157 prelude; Event writes wait up to ~0.6 s measured); a mode run early is refused; G2 preflight 028E before / after each on the restored clone and production: PRE_156..159 -> PASS, no FAIL in the D3a rows; G3 after 157: SCHEDULE_EVENT_CANCEL_FANOUT_WORKER.sql as the database owner (pg_cron; MANUAL row without it); cron:joinfolk-event-cancel-fanout-v1 PASS and state:157 PASS; consider R35-1 for large Events; G4 canary v2 on the restored clone after 159: 0 exposures; G5 Web minimum ab3ee1c2 (3d6deb22 works without the flag; e2260371 must not ship); Mobile >= cf257dc6; G6 the 154-155 gates and every earlier gate remain.
- Counters: P0 0, P1 0, P2 1 (R9-3), P3 44, P4 38. PRODUCTION NOT_APPLIED for migrations 121-159. Next: D3b pass 1.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-security-delta-reacceptance-d3a-20261011/OWNER_REACCEPTANCE_RECORD_D3A.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 1 (implementer, 2026-10-11)

- Platform fd9200e4 (one packet commit, parent 887055f9): 160 one venue visibility predicate; 161 orphan shared media unreadable after 24 h + hourly sweep to the deletion queue; 162 client TRUNCATE / TRIGGER / REFERENCES revoked + R-C; 163 video service functions check the JWT role; 164 host_member_invites SELECT-only for clients; 165 cancel notifies every live holder, worker under a 45 s budget; 166 merged proof keeps its reservation side; 167 ops_mfa_only audit class. Web, Mobile unchanged.
- Proofs: A 80 refusals, fresh = main; B 392 cells; C 828 cells; D privileges 274 rows; E 64 cells; F 20k in 39.5 s, 60k in two runs, crash re-run exact; G canary 0, AE / AG3 / AH 0 deltas, suites / AJ deltas decided, contracts, Mobile, Web green, 0 deadlocks under load.
- New OPEN: F028D3B-1 (P3, client MAINTAIN), F028D3B-2 (P4), F028D3B-3 (P4). Counters P0 0, P1 0, P2 1, P3 45, P4 40. Gate G3: schedule the orphan sweep after 161.
- Next: fresh independent JF028 delta review of D3b. PRODUCTION NOT_APPLIED for migrations 121-167. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass1-20261011/TASK_RECORD_JF028_D3B_RESIDUALS_PASS1.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 2 (2026-10-11)

- Recorded: D-SEC-Q13-A, D-SEC-Q13-B, D-F028D3B-3, D-LIFE-OQ-7-B-CRITERION. F028D3B-1 Owner-rated P3 (D-SEC-Q13-A: client MAINTAIN revoked, 168); F028D3B-2 Owner-rated P4 (D-SEC-Q13-B: no default client DML on future tables, 168, 028E row); F028D3B-3 P4 -> JF027.
- D-LIFE-OQ-7-B stands with the 20k-in-one-run criterion; 60k-in-two-runs withdrawn.
- Counters: P0 0, P1 0, P2 1, P3 45, P4 40. PRODUCTION NOT_APPLIED for migrations 121-167. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass2-20261011/OWNER_DECISIONS_RECORD_D3B_PASS2.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 2 (implementer, 2026-10-11)

- Platform f84f007d (one commit, parent fd9200e4): 168 client MAINTAIN revoked (114 role x table rows) and default privileges of postgres (public, storage) and supabase_admin (public) give clients nothing on future tables; 028E state:168 row and section 8 (public tables: RLS or no client grant). Web, Mobile unchanged.
- Proofs: A c167 -> m168 apply (114 MAINTAIN + 6 default revokes) and no-op reapply (catalog unchanged); m168 = s168 (DDL block alone) by fingerprint 2279ccb4; 15 / 15 refusals by 168s guard, catalog unchanged; runbook 168 refused on 166 (exit 2), applied after 167 on the main DB (= m168), no-op again and REAPPLY=1; B VACUUM / ANALYZE / REINDEX / TRUNCATE / TRIGGER / REFERENCES x 148 relations x anon / authenticated = 1,776 attempts per state; m168: 0 client MAINTAIN operation succeeds (c167: 51 / 63 = the MAINTAIN holders); TRUNCATE / TRIGGER unchanged (3 views 42809); privilege list 3,552 cells, diff c167 -> m168 = 114 client MAINTAIN rows only, service_role 0; 6 tables created afterwards by supabase_admin / postgres / supabase_storage_admin / dashboard_user: clients 0 privileges, service_role unchanged; C contracts 120 files: same 3 pre-existing failures as fd9200e4 (119 files); 8 / 8 pin and 10 / 10 content mutations caught; validator PASS (last 168); canary v2 0 exposures on 167 and 168 (11 callers); suites 51: 49 identical + 2 cosmetic, 124-127 PASS 79 / 107 / 182 / 140 both; AJ2 / AJ4 1,477 cells 0 differ; AJ3 570 lines, 5 cosmetic; Mobile tsc 0 + 594 / 594; Web typecheck 0, 522, 544 + 11 skipped, 104; G lock set: own temp tables + its temp schema object lock only, no lock on any public / storage table; 837 ms on data; under 6 load workers committed attempt 1 in 1,330 ms (4.2 s end to end), 0 client errors, 0 deadlocks, = m168; 028E state:168 PRE_168 -> PASS, section 8 PASS on 166 / 167 / 168, FAIL on the negative control
- F028D3B-1, F028D3B-2: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. F028D3B-3 OPEN (JF027). Counters P0 0, P1 0, P2 1, P3 45, P4 40.
- Next: fresh independent JF028 delta review of D3b (160-168). PRODUCTION NOT_APPLIED for migrations 121-168. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass2-20261011/TASK_RECORD_JF028_D3B_RESIDUALS_PASS2.md

## JF-CLOSE-028 independent delta review 36: pre-Ring-3 packet D3b (migrations 160-168) REOPENED (2026-10-11T19:40:18.000Z)

- VERDICT: REOPENED. Review C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-residuals-review36-20261011/INDEPENDENT_DELTA_REVIEW_36.md. Platform f84f007d, Web ab3ee1c2, Mobile cf257dc6; manifest 168. Procedural AI-session independence, not an external professional audit.
- Failing cases: T1 N3 public-bucket orphan fetchable by name (R36-1); T2 referenced object enqueued under a concurrent attach (R36-2); T3 gate newly executable by anon / authenticated (R36-3); T4 028E rows PASS on 10 planted violations (R36-4); AK4 LOCK TABLE ACCESS EXCLUSIVE not refused for clients (R36-5).
- Items REOPENED: ORPHAN-CLEANUP-022, R-A, R13-6, F028D7-02, F028D3A-3, ops_mfa_only audit class. Passed but not closed (packet REOPENED): F017C-4, R-C, D-LIFE-Q11-A (functional item), R35-1 (D-LIFE-OQ-7-B), F028P-2 (preflight part), F028D3B-1 (D-SEC-Q13-A), F028D3B-2 (D-SEC-Q13-B).
- New findings: R36-1 P3, R36-2 P4, R36-3 P4, R36-4 P3, R36-5 P3, R36-6 P3, R36-7 P4, R36-8 P3, R36-9 P4. Counters 0/0/1/50/44.
- Next: Owner decisions on R36-1, R36-5, R36-6 (gate G7); then D3b pass 3 (R36-2 (lock or re-check the object row in the sweep), R36-3 (no Data-API reach for the gate), R36-4 (028E rows: bodies / windows / column-level / anon writes / trigger function / class), R36-8 (gate cost), R36-9 (166 content pin); R36-1 / R36-5 / R36-6 per the Owner decisions; the runbook / README LOCK TABLE wording.); then a fresh independent delta review.
- Rollout gates (not done): G1 runbook modes 160..168 after 159 (161 / 166 preludes; writers wait <= 0.7-0.9 s) | G2 028E PRE_16x -> PASS, section 8 PASS (after R36-4) | G3 orphan sweep schedule as the database owner (pg_cron) after 161; R36-1 decided | G4 F028P-2: 028E s7 on production | G5 canary v2 after 168: 0 exposures | G6 Web >= ab3ee1c2, Mobile >= cf257dc6 | G7 162 / 168 apply role (R36-6) or an Owner decision on the residual rows.
- Not recorded: Owner acceptance, VERIFIED, task status change, commit. PRODUCTION NOT_APPLIED for migrations 121-168.

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 3 (2026-10-11)

- Recorded: D-022-Q14-A, D-022-Q14-B, D-022-Q14-C, D-022-Q14-D, D-SEC-Q13-C, D-SEC-Q13-D, D-R36-7-GRAPHQL, D-R36-4-9-TOOLING, D-R36-RATINGS.
- R36-1/-4/-5/-6/-8 Owner-rated P3; R36-2/-3/-7/-9 Owner-rated P4. Implementation: 169 (Q14-A..D), 170 (Q13-C, R36-7 if GraphQL unused), 028E / runbook / 166 test (Q13-D, R36-4, R36-9).
- Counters: P0 0, P1 0, P2 1, P3 50, P4 44. PRODUCTION NOT_APPLIED for migrations 121-168. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass3-20261011/OWNER_DECISIONS_RECORD_D3B_PASS3.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 3 (implementer, 2026-10-11)

- Platform 21bac9bcde7968083b8cee2eaec6893578bd8c03 (one commit, parent f84f007d): 169 quarantine at enqueue, sweep under the attach lock, inlined flag gate in jf_rls (161 gate dropped); 170 EXCEPTED record, graphql_public USAGE revoked; 028E monotone states, exact pins, negative control; hosted variants 162-168.
- R36-1..9 and the six review-36 REOPENED items: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. Seven review-36 passed items unchanged. New OPEN: F028D3B-4 (P3), F028D3B-5 (P3). Counters P0 0, P1 0, P2 1, P3 52, P4 44.
- Next: fresh independent JF028 delta review of D3b pass 3; Owner decisions on F028D3B-4 / F028D3B-5. PRODUCTION NOT_APPLIED for migrations 121-170. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass3-20261011/TASK_RECORD_JF028_D3B_RESIDUALS_PASS3.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 4 (2026-10-12)

- Recorded: D-022-Q14-E, D-022-Q14-D-AMENDED, D-F028D3B-4-PACKET-C, D-D3B-PASS4-RESIDUALS.
- F028D3B-5 Owner-rated P3 (171, D-022-Q14-E); F028D3B-4 Owner-rated P3 (packet C tooling; G13 stands); latency target = database share (D-022-Q14-D-AMENDED).
- New: F028D3B-6 / F028D3B-7 (P4, review 37 to measure); R-D3B3-Q404 (171) and R-D3B3-168-REAPPLY (packet C) not counted.
- Counters: P0 0, P1 0, P2 1, P3 52, P4 46. PRODUCTION NOT_APPLIED for migrations 121-170. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass4-20261012/OWNER_DECISIONS_RECORD_D3B_PASS4.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 4 (implementer, 2026-10-12)

- Platform dc65a444e2a14d7ec881766c4eff8ec79b478707 (one commit, parent 21bac9bc): 171 flags a dereferenced object unreadable in the writer's transaction (archived_at + version NULL; restore inside the 133 grace; refused after it) and archives quarantined rows (quarantine name not-found); 028E rows state:171 (two), negative-control plants, runbook mode 171, contract test.
- F028D3B-5 and R-D3B3-Q404: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. Pass-3 items unchanged. Counters P0 0, P1 0, P2 1, P3 52, P4 46.
- Next: fresh independent JF028 delta review 37 of D3b passes 3 and 4 (measure F028D3B-6 / F028D3B-7); packet C (F028D3B-4, tooling notes). PRODUCTION NOT_APPLIED for migrations 121-171. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass4-20261012/TASK_RECORD_JF028_D3B_RESIDUALS_PASS4.md

## 2026-10-12T07:35:14.000Z - JF-CLOSE-028 independent delta review 37 (D3b passes 3-4, migrations 169-171): REOPENED

Review C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass34-review37-20261012/INDEPENDENT_DELTA_REVIEW_37.md. Bound Platform dc65a444 (<- 21bac9bc <- f84f007d), Web ab3ee1c2, Mobile cf257dc6; manifest 171, 0 hash mismatches; 171 LF SHA-256 DD1C30EFE181B8FD2D347A78547154A135D0DB8B827B703881004A7743B853C9.
Failing cases: F1 noncurrent listing shows dereferenced objects (metadata incl. eTag, no bytes) on Storage v1.77 and v1.81 -> F028D3B-5 REOPENED; F2 dynamic LOCK in a client-executable function passes the D-SEC-Q13-D row -> R36-5, R36-4 REOPENED; F3 state:171 / state:169 rows pass on planted narrowed trigger / extra SELECT policy -> R36-4.
Passed, state unchanged (REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW): F017C-4, ORPHAN-CLEANUP-022, R-A, R-C, R13-6, F028D7-02, F028D3A-3, R35-1, R36-1, R36-2, R36-3, R36-6, R36-7, R36-8, R36-9, F028D3B-1, F028D3B-2, R-D3B3-Q404; F028P-2 OPEN (preflight part passes).
New: R37-1 P3 (40P01 on concurrent re-attach, Owner ruling; pass 5), R37-2 P4 (028E section 8 does not cover views). Counters 0/0/1/52/46 -> 0/0/1/53/47.
Next: D3b pass 5 (F1 listing, F2 / F3 028E rows, R37-1 lock order, R37-2), then a fresh independent JF028 delta review. PRODUCTION NOT_APPLIED for migrations 121-171.

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 5 (2026-10-12)

- Recorded: D-022-Q14-F, D-SEC-Q13-D-AMENDED, D-028E-169-171-EXACT-SETS, D-R37-1-LOCK-ORDER, D-R37-2-SECTION8-VIEWS.
- F028D3B-5 stays P3 (172, D-022-Q14-F); R36-5 (D-SEC-Q13-D-AMENDED) and R36-4 (exact-set 028E rows) stay P3, REOPENED until the pass-5 repair is recorded.
- R37-1 Owner-rated P3 (one lock order, 172); R37-2 Owner-rated P4 (028E section 8 views).
- Counters: P0 0, P1 0, P2 1, P3 53, P4 47 (unchanged). PRODUCTION NOT_APPLIED for migrations 121-171. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass5-20261012/OWNER_DECISIONS_RECORD_D3B_PASS5.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 5 (implementer, 2026-10-12)

- Platform a427fa02b0b6372fdc1521505ac0243e4224e99b (one commit, parent dc65a444): 172 moves a dereferenced object row to a quarantine name through the 169 path (restore inside the grace moves it back), one lock order for re-attach / swap (0 x 40P01); 028E LOCK row on the token LOCK + runtime LOCK probe, exact-set rows 169 / 171, section 8 views, state:172 rows, negative controls 103/103, runbook mode 172, contract test.
- F028D3B-5, R36-4, R36-5, R37-1, R37-2: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. Other D3b items unchanged. Counters P0 0, P1 0, P2 1, P3 53, P4 47.
- Next: fresh independent JF028 delta review 38 of D3b pass 5; packet C (F028D3B-4, tooling notes incl. the 133 / 134 behaviour-suite fixtures). PRODUCTION NOT_APPLIED for migrations 121-172. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass5-20261012/TASK_RECORD_JF028_D3B_RESIDUALS_PASS5.md

## JF-CLOSE-028 independent delta review 38 (pre-Ring-3 packet D3b pass 5, migration 172) - REOPENED (2026-10-12T12:13:01.000Z)

- Bound: Platform a427fa02 (parent dc65a444), Web ab3ee1c2, Mobile cf257dc6; manifest 172; 172 LF D580399976862D7669D9DD1348ED4391DEA5B2E8E876D5A400B130FFFA3DB7A7.
- Passed: 172 catalog delta (15 in-place bodies, executable set unchanged); F1 on fresh dereferences (v1.77 and v1.81: 0 client hits on every channel, review-37 repro 24/96 -> 0/96); widening differential (no other client answer changed); R37-1 (0 x 40P01 on 172 vs 108 on 171, 0 wrong states); negative controls 103/103; runtime LOCK probe clean 0 hits; regression sample (decided deltas named); ledger chain.
- Failing: G1 (worker-held 171-form row listed to anon through noncurrentVersions after 172; F028D3B-5), G2 (028E LOCK row and escape sequences; R36-5), G3 (028E with storage.objects RLS disabled; R36-4).
- New: R38-1 (028E section 8 role membership), R38-2 (LOCK on non-NULL paths unseen by static + runtime), R38-3 (server-side multi-object re-attach deadlock), all P4 reviewer-proposed. Counters 0/0/1/53/47 -> 0/0/1/53/50.
- Next: D3b pass 6 (implementer), then a fresh delta review. Until G1 is repaired: no deletion-worker lease held at the 172 apply. Nothing closed, nothing VERIFIED, no Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-172. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass5-review38-20261012/INDEPENDENT_DELTA_REVIEW_38.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 6 (2026-10-12)

- Recorded: D-022-Q14-G, D-SEC-Q13-E, D-028E-RLS-PINS, D-R37-1-LOCK-ORDER-B, D-R38-RATINGS.
- F028D3B-5 (173, D-022-Q14-G), R36-5 (D-SEC-Q13-E) and R36-4 (D-028E-RLS-PINS) stay P3, REOPENED until an independent delta review.
- R38-1 P4 (028E section 8, repaired in pass 6), R38-2 P4 (tooling debt, Packet C), R38-3 P4 (173 global lock order): Owner-rated.
- Counters: P0 0, P1 0, P2 1, P3 53, P4 50 (unchanged). PRODUCTION NOT_APPLIED for migrations 121-172. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass6-20261012/OWNER_DECISIONS_RECORD_D3B_PASS6.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 6 (implementer, 2026-10-12)

- Platform ecc59668ab3186a5690818a8bfb2cac244da9cc8 (one commit, parent a427fa02): 173 moves every own-name registered object to the 172 form, worker-held rows included (lease kept), removes the 171 branches, one global object lock order per transaction; 028E section 9 default-deny, RLS pins, section 8 storage + role membership, state:173 rows, section 10 noncurrent probe; canary v2 --storage; negative controls; runbook mode 173; contract test.
- F028D3B-5, R36-4, R36-5, R38-1, R38-3: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; R38-2: ROUTED. Other D3b items unchanged. Counters P0 0, P1 0, P2 1, P3 53, P4 50.
- Next: fresh independent JF028 delta review 39 of D3b pass 6; packet C (F028D3B-4, R38-2, tooling notes). G16 replaces the review-38 interim rule once 173 is applied after 172. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass6-20261012/TASK_RECORD_JF028_D3B_RESIDUALS_PASS6.md

## JF-CLOSE-028 independent delta review 39 (pre-Ring-3 packet D3b pass 6, migration 173) - REOPENED (2026-10-12T21:57:53.000Z)

- Bound: Platform ecc59668 (parent a427fa02), Web ab3ee1c2, Mobile cf257dc6; manifest 173; 173 LF 3AA8AF768DACED53746D9DDD3CC0210082E15302AB8D35545F8227AB9806DC1C.
- Passed: 173 catalog delta (4 in-place bodies, executable set unchanged, release_v5 = pin, try-only BUSY in <= 8 ms); G1 on v1.77 and v1.81 (held rows 0 after 173, 0 archived rows listed, 12/12 deleted exactly once, restore in grace, after-grace DELETED; refusal with a held lease row rc 3 / runbook refused, unchanged, rerun commits); RLS pins + two-level role grants 10/10 FAIL; R38-3 0 x 40P01 on 173 (172: 224) incl. 3- and 5-object rings; 35/35 refusals; runbook 160..173 under load; hosted-like chain; regression sample; contracts (same 3 pre-existing fails).
- Failing: R36-5 - reviewer plants q8 (LOCK ... IN SHARE MODE in a non-client callee) and q10 (EXECUTE 'LO' || 'CK ... IN SHARE MODE') pass 028E section 9 and the runtime probe (AccessExclusive only).
- New: R39-1 (section 9 code / literal checks unpinned by tests), R39-2 (lock-taking statements without the LOCK token unseen), P4 reviewer-proposed. Counters 0/0/1/53/50 -> 0/0/1/53/52.
- Gates G1-G16 carried; G16 + "if 173 refuses on held leases, stop the workers (no lease), rerun mode 173 in the same window". Packet C: remove the LOCK-row test tolerance after closure.
- Next: D3b pass 7 (implementer) for R36-5 as rated by the Owner, then a fresh delta review. Nothing closed, nothing VERIFIED, no Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-173. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass6-review39-20261012/INDEPENDENT_DELTA_REVIEW_39.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 7 (2026-10-13)

- Recorded: D-SEC-Q13-F, D-R39-1-TEST-PINS, D-R39-RATINGS.
- R36-5 stays P3, REOPENED until an independent delta review (repair direction D-SEC-Q13-F).
- R39-1 P4 (D-R39-1-TEST-PINS) and R39-2 P4 (scope answered by D-SEC-Q13-F): Owner-rated; both repaired in pass 7, still counted.
- G16 wording addition (D-R39-RATINGS): the runbook reports a held-lease refusal of 173 as exit 2, direct psql as rc 3; both are refusals with the catalog unchanged. The 172->173 chain runs inside one grace window, or restore-in-grace is proven on a fresh object (review-39 workaround, accepted as the standard).
- Counters: P0 0, P1 0, P2 1, P3 53, P4 52 (unchanged). PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass7-20261013/OWNER_DECISIONS_RECORD_D3B_PASS7.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 7 (implementer, 2026-10-13)

- Platform 1e4ffc187f6a97117c2ecd02b8b45bce6645dc5b (one commit, parent ecc59668; tooling and tests only): RUNTIME_LOCK_PROBE_028E.sh v2 (SHARE and stronger on any non-temporary relation, --sentinel), 028E section 9 v2 (call graph, DDL / LOCK tokens, call paths, SECTION9_ALLOWLIST_028E.json empty), lock_check_pins_028e.mjs + mutation test, 21 negative-control plants, G16 wording.
- R36-5, R39-1, R39-2: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. F028D3B-5, R36-4, R38-1, R38-3 unchanged (REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW); R38-2 ROUTED. Counters P0 0, P1 0, P2 1, P3 53, P4 52.
- Next: fresh independent JF028 delta review 40 of D3b pass 7; packet C (F028D3B-4, R38-2 split token on a non-NULL path, tooling notes). PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass7-20261013/TASK_RECORD_JF028_D3B_RESIDUALS_PASS7.md

## JF-CLOSE-028 independent delta review 40 (pre-Ring-3 packet D3b pass 7, tooling only) - REOPENED (2026-10-13T07:29:01.000Z)

- Bound: Platform 1e4ffc18 (parent ecc59668), Web ab3ee1c2, Mobile cf257dc6; manifest 173 (no migration in the diff); 173 LF 3AA8AF768DACED53746D9DDD3CC0210082E15302AB8D35545F8227AB9806DC1C.
- Passed:
  - Step 1 diff audit (asserts never drop; tolerant tests pin the new text only; every byte of the section 9 block and the probe body is pinned).
  - AO1 (651 calls 0 hits, sentinel control seen; 426 / 558; 6 known FAILs).
  - Plants (a)-(g) (e1 = class e).
  - Implementer mutants 40/40; DB threshold mutants lose q8 / q10.
  - AO4 (the probe covers triggers / TRUNCATE / run-time text on directly callable functions).
  - AO5 regression (catalog EQUAL, contracts with the same 3 pre-existing fails, validator 0, canary, Mobile, Web; section 9 3.8 s).
- Failing:
  - R36-5: reviewer plant x1 (a run-time-built LOCK in a client-EXECUTE function in a schema without client USAGE, reached through a security_invoker-off view) passes section 9 and probe --sentinel (rc 0).
  - AO3: reviewer mutant r40_o1 (probe header ON_ERROR_STOP=0) fails no test.
- New: R40-1 (probe header unpinned), R40-2 (TIMEOUT does not fail the probe), R40-3 (sentinel does not hold materialized views / catalogs), P4 reviewer-proposed. Counters 0/0/1/53/52 -> 0/0/1/53/55.
- Next: D3b pass 8 (implementer) for R36-5 as rated by the Owner (the probe must reach client-EXECUTE functions regardless of schema USAGE) and R40-1..3 as rated, then a fresh delta review. Nothing closed, nothing VERIFIED, no Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-173. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass7-review40-20261013/INDEPENDENT_DELTA_REVIEW_40.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 8 (2026-10-13)

- Recorded: D-SEC-Q13-G, D-R40-RATINGS.
- R36-5 stays P3, REOPENED until an independent delta review (repair direction D-SEC-Q13-G; pass 8 is the last tooling pass for R36-5).
- R40-1 P4 and R40-2 P4 (repaired in pass 8), R40-3 P4 (Packet C documented limit): Owner-rated, still counted.
- documented limits in Packet C (D-SEC-Q13-G), not reopen triggers unless a real catalog object of that shape is found: R38-2 (split token on a non-NULL path) and R40-3 (swallowed REFRESH on a materialized view; the static token check covers REFRESH).
- Review-41 note (D-R40-RATINGS): seed at least one archived object so the canary storage step has targets.
- Counters: P0 0, P1 0, P2 1, P3 53, P4 55 (unchanged). PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass8-20261013/OWNER_DECISIONS_RECORD_D3B_PASS8.md

# HANDOFF - JF-CLOSE-028 D3b pass 8 STOPPED at Step 2D (2026-10-13)

- 028E section 9 v3 (draft, D-SEC-Q13-G trigger edges) FAILs the clean 173 clone: trigger trg_09_events_shared_media_reference_release_v1 on public.events -> public._shared_media_reference_release_v5() [literal naive]; the word lock in a DETAIL literal; no table lock observed.
- Proposed F028D3B-8: ROUTED_AWAITING_OWNER_DECISION (unrated, not counted). Options: exact allowlist entry, a rewording migration, another rule.
- OQ-D3B8-1 (for the Owner): under the literal D-SEC-Q13-G rule the draft probe v3 exits 3 on the clean 173 catalog: 69 roots of (i)-(iii) end in an error (58 triggers raise inside on a NULL row; 4 storage DELETE refused by the storage statement trigger; 4 SELECT and 3 policy roots refused for lack of EXECUTE on a policy function, among them authenticated SELECT on event_sessions_v1 -> _can_view_event_content) and 2 TIMEOUTs (net._await_response, the local pg_net grant). What counts as exercised (e.g. root code entered, an error inside it reported) and whether a refusal by missing EXECUTE is a root need an Owner decision.
- No Platform commit (draft: out/stop/DRAFT_TOOLING_NOT_COMMITTED.patch). R36-5 REOPENED, R40-1 / R40-2 / R40-3 OPEN, R39-1 / R39-2 unchanged.
- Counters: P0 0, P1 0, P2 1, P3 53, P4 55 (unchanged). PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass8-20261013/TASK_RECORD_JF028_D3B_RESIDUALS_PASS8.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 8 resume (2026-10-13)

- Recorded: D-F028D3B-8, D-SEC-Q13-G-EXERCISED, D-R40-PROBE-V2-NOTE; F028D3B-9 (Owner-proposed P3, ROUTED_AWAITING_INVESTIGATION).
- F028D3B-8 Owner-rated P4 (false positive; naive-literal reading limited to dynamic-SQL literals), OWNER_DECIDED_AWAITING_TOOLING.
- R40-4 P3 added (probe v2 never evaluated STABLE functions); OQ-D3B8-1 answered by D-SEC-Q13-G-EXERCISED.
- Counters: P0 0, P1 0, P2 1, P3 55, P4 56. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass8-20261013/OWNER_DECISIONS_RECORD_D3B_PASS8_RESUME.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 8 resume (implementer, 2026-10-13)

- Platform 2db96c907dcc8dfbe0247bd7d465efd75bd46000 (one commit, parent 1e4ffc18; tooling and tests only): RUNTIME_LOCK_PROBE_028E.sh v3 (fixtures, (i)-(iv), exercised rule, error classes, TIMEOUT = FAIL, net.* exclusion), 028E section 9 v3 (relation roots, D-F028D3B-8 literal rule), whole-file pins, mutation tests, 8 [p8] negative controls.
- R36-5, R40-1, R40-2, R40-4: REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. F028D3B-8: CLOSED_BY_TOOLING_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW. F028D3B-9: ROUTED_AWAITING_OWNER_DECISION (investigation attached). R40-3 ROUTED (Packet C). R39-1 / R39-2 unchanged. Counters P0 0, P1 0, P2 1, P3 55, P4 56.
- Next: fresh independent JF028 delta review 41 of D3b pass 8; Owner decision on F028D3B-9 (fix shape); Packet C. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass8-20261013/TASK_RECORD_JF028_D3B_RESIDUALS_PASS8_RESUME.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 8 addendum (2026-10-13)

- Recorded: D-F028D3B-9, D-PASS8-WIDER.
- F028D3B-9 Owner-rated P4, ROUTED_PACKET_C_OWNER_RATED_P4: no EXECUTE grant; Packet C revokes the direct client SELECT grants; until then 028E pins the 7 REFUSED_POLICY_FUNCTION rows.
- Pass-8 resume wider-than-brief items accepted; the "variable named raise" static limit joins Packet C (beside R38-2, R40-3; uncounted).
- Counters: P0 0, P1 0, P2 1, P3 54, P4 57. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass8-20261013/OWNER_DECISIONS_RECORD_D3B_PASS8_ADDENDUM.md

# HANDOFF - JF-CLOSE-028 pre-Ring-3 packet D3b pass 8 addendum (implementer, 2026-10-13)

- Platform e1b0453246839eb75994aa37bd93f0794c55cac7 (one commit, parent 2db96c90; tooling only): RUNTIME_LOCK_PROBE_028E.sh REFUSED_PINS = exactly the 7 REFUSED_POLICY_FUNCTION rows of the clean 173 baseline; a refusal not pinned or a pinned row not seen prints REFUSED_PIN_MISMATCH and exits 3 (plain and sentinel pass); lock_check_pins_028e.mjs component "refused pins" (exact list) + 4 mutants.
- F028D3B-9 ROUTED_PACKET_C_OWNER_RATED_P4 (P4). Counters P0 0, P1 0, P2 1, P3 54, P4 57. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-pass8-addendum-20261013/TASK_RECORD_JF028_D3B_PASS8_ADDENDUM.md

## JF-CLOSE-028 independent delta review 41 (pre-Ring-3 packet D3b pass 8 + addendum, tooling only) - REOPENED (2026-10-13T11:02:04.000Z)

- Bound: Platform e1b04532 (parents 2db96c90 <- 1e4ffc18), Web ab3ee1c2, Mobile cf257dc6; manifest 173, 0 LF mismatches; #173 3AA8AF768DACED53746D9DDD3CC0210082E15302AB8D35545F8227AB9806DC1C; no migration in 1e4ffc18..e1b04532.
- Passed:
  - Step 1: tooling and tests only; no assert drops; whole-file pins hold every byte, header included; allowlist empty and mirrored; net exclusion = net._await_response(bigint) only, and --hosted empties it.
  - AP1: clean 173 probe v3 plain and sentinel rc 0, hits 0, blocked 0, unexercised 0; UNREACHED_DIRECT 109, all STRICT with NULL arguments; REFUSED 7 = pinned; NOT_A_ROOT 124, with 6 sampled rows unreachable by 8 direct client command shapes; 028E with only the 6 known FAILs, 6 s.
  - AP2: STABLE plants caught by v3 and missed by the pass-7 probe.
  - AP3: plants (h)-(n) caught, (l) correctly not flagged, (o) report only.
  - AP4: implementer mutants 61/61, reviewer mutants 5/5; o1 exits 5 and x3 exits 3.
  - AP5: pin FAILs on a row added or removed, on the list side and on the catalog side; Web and Mobile read the 4 relations via RPC only.
  - AP6: catalog EQUAL; contracts with the same 3 failures; validator 0; canary --storage 0 exposures with 2 seeded archived objects; Mobile and Web suites.
- Failing: R36-5, through reviewer plants (p) and (q). Both are rc 0 under every control while the client path takes ShareLock on events:
  - (p): NOT_A_ROOT misclassifies a trigger reached through a client-updatable security_invoker-off view.
  - (q): fixture-queued deferred trigger events fire again in each call's setup step and count as exercised.
- New: none. Counters 0/0/1/54/57 unchanged.
- Next: D3b pass 9 (implementer) for the two probe defects, or an Owner routing of these classes; then a fresh delta review. Nothing closed, nothing VERIFIED, no Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-173. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass8-review41-20261013/INDEPENDENT_DELTA_REVIEW_41.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 9 (2026-10-13)

- Recorded: D-SEC-Q13-H, D-G5-CANARY-SEED, D-PACKET-C-ROUTING.
- D-SEC-Q13-H: the probe reaches triggers behind client-writable security_invoker-off views as the view owner; fixture-queued deferred events are drained once before the first client call; two new 028E pin rows; pass 9 is the final tooling pass for R36-5.
- G5: canary --storage valid only with archived targets made by _shared_media_dereference_hide_v1; pass-8 canary INVALID_SEED (no finding).
- F028D3B-6 / -7 -> ROUTED Packet C (applied in pass-9 Step 4); component-pin weakness -> Packet C note (uncounted).
- Counters: P0 0, P1 0, P2 1, P3 54, P4 57. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass9-20261013/OWNER_DECISIONS_RECORD_D3B_PASS9.md

# HANDOFF - JF-CLOSE-028 D3b pass 9 (implementer, 2026-10-13)

- Platform 7801ff18: probe v3 view-owner reachability + one-time deferred-event drain (+ policy variants), 028E shape-pin rows, pins and mutants. No migration.
- R36-5 REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; F028D3B-6 / -7 ROUTED (Packet C). Counters P0 0, P1 0, P2 1, P3 54, P4 57.
- Next: fresh independent JF028 delta review 42. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass9-20261013/TASK_RECORD_JF028_D3B_RESIDUALS_PASS9.md

## JF-CLOSE-028 independent delta review 42 (pre-Ring-3 packet D3b pass 9, tooling only) - REOPENED on R42-1 (2026-10-13T16:41:49.000Z)

- **Bound:**
  - Platform 7801ff18 (parents e1b04532 <- 2db96c90), Web ab3ee1c2, Mobile cf257dc6.
  - Manifest 173, 0 LF mismatches; #173 3AA8AF768DACED53746D9DDD3CC0210082E15302AB8D35545F8227AB9806DC1C.
  - No migration in e1b04532..7801ff18 (7 tooling and test files).
- **Passed:**
  - Step 1: no test or assert drop; mutation suite 65/65; whole-file pins reject every byte; [p9] controls present.
  - AQ1: plant p HITs through the view, plant q through the policy variant; both plain and sentinel.
  - AQ2: the owner-removed, drain-removed and variant-removed mutants each fail as expected.
  - AQ3: clean 173 is 0/0/0; drained 4 runs (2 functions), 0 refires; NOT_A_ROOT 124; 2 variants; 028E has the 6 known FAILs, 8.9 s; probe 21 s / 42 s; the pin rows hold.
  - AQ4 plants caught: a, b, b2 and d; c and h fail loud.
  - AQ5: valid seed, 0 exposures.
  - AQ6: catalog EQUAL 9381; contracts with the same 3 fails; validator 0; Mobile 594/594; Web 522 / 544 (+11) / 104.
- **Failing:** D-SEC-Q13-H-VARIANT condition 3 (R42-1). An ENABLE ALWAYS trigger fired by the variant setup counts as client exercise, giving rc 0 (rc 3 without the variant).
- **Also found (P4, classes absent from 173, Packet C by default):**
  - R42-2 (plants g, a2): probe rc 0, but 028E FAILs.
  - R42-3 (plant e): silent in both controls.
- **Counters:** 0/0/1/54/57 -> 0/0/1/54/60.
- **Earlier-passed, never moved** (Owner may move by decision): see delta_review_42_20261013.passed_earlier_never_moved.
- **Next:** Owner decision on R42-1 (repair the exercised rule for variant setups, or route / pin the class) and on R42-2 / R42-3; then a fresh delta review of any repair.
- Nothing closed, nothing VERIFIED, no Owner acceptance. PRODUCTION NOT_APPLIED for migrations 121-173. Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass9-review42-20261013/INDEPENDENT_DELTA_REVIEW_42.md

# HANDOFF - JF-CLOSE-028 Owner decisions for pre-Ring-3 packet D3b pass 10 (2026-10-13)

- Recorded: D-SEC-Q13-H-VARIANT-FIX, D-R42-RATINGS, D-REVIEW-43-SCOPE.
- D-SEC-Q13-H-VARIANT-FIX: R42-1 P4, repaired in pass 10: trigger runs count as exercised only after the switch to the client role (SETUP_RUNS reported); 028E pins ENABLE ALWAYS / REPLICA triggers on client-writable relations to the exact 173 set (empty).
- D-R42-RATINGS: R42-2 P4 and R42-3 P4 -> Packet C (applied in pass-10 Step 4); section 9 token list gains SET CONSTRAINTS.
- D-REVIEW-43-SCOPE: review 43 judges only the R42-1 repair, the two additions and regression.
- Counters: P0 0, P1 0, P2 1, P3 54, P4 60. PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-pass10-20261013/OWNER_DECISIONS_RECORD_D3B_PASS10.md

# HANDOFF - JF-CLOSE-028 D3b pass 10 (implementer, 2026-10-13)

- Platform b11b9979: probe counts runs as exercised only after the switch to the client role (SETUP_RUNS); 028E ENABLE ALWAYS / REPLICA pin row (173: empty); section 9 token SET CONSTRAINTS; pins and mutants. No migration.
- R42-1 REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_JF028_DELTA_REVIEW; R42-2 / R42-3 ROUTED (Packet C); D-SEC-Q13-H-VARIANT REPAIRED_AWAITING_REVIEW. Counters P0 0, P1 0, P2 1, P3 54, P4 60.
- Next: fresh independent JF028 delta review 43 (D-REVIEW-43-SCOPE). PRODUCTION NOT_APPLIED for migrations 121-173. Nothing VERIFIED.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/d3b-residuals-pass10-20261013/TASK_RECORD_JF028_D3B_RESIDUALS_PASS10.md

## JF-CLOSE-028 independent delta review 43 (pre-Ring-3 packet D3b pass 10, tooling only) - CLOSED (2026-10-13T18:20:27.000Z)

- **Bound:** Platform b11b9979 (<- 7801ff18 <- e1b04532), Web ab3ee1c2, Mobile cf257dc6; manifest 173, 0 LF mismatches, #173 3AA8AF76...DC1C; no migration in 7801ff18..b11b9979 (8 tooling / test files).
- **Passed:** STEP 1 (no drop, 73/73, 18 rotation guards caught, whole-file pins reject every byte); AR1 plant f rc 3 (setup-runs mutant rc 0); AR2 p q a b b2 d HIT + BLOCKED, e / g / a2 FAIL 028E, RAISE-literal control PASS; AR3 clean 173 0/0/0, SETUP_RUNS 151 (147 / 4 / 0), 028E 52 PASS + 6 known, pin row empty on 173; AR4 own plants s r c h caught; AR5 canary 0 exposures (valid) / exit 2 (in-place control); AR6 regression equal.
- **Ledger:** R42-1, R36-5, R39-1, R39-2, R40-1, R40-2, R40-4 -> VERIFIED_BY_INDEPENDENT_DELTA_REVIEW_AWAITING_OWNER_REACCEPTANCE; F028D3B-8 -> CLOSED_BY_TOOLING_VERIFIED; D-SEC-Q13-H-VARIANT VERIFIED; counters 0/0/1/54/60.
- **Next:** Owner reacceptance packet for D3b (bridge lists the VERIFIED_..._AWAITING items, the items passed by reviews 37-39 never moved, and the routed items). Review: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-D3b-pass10-review43-20261013/INDEPENDENT_DELTA_REVIEW_43.md. PRODUCTION NOT_APPLIED for migrations 121-173.

# HANDOFF - JF-CLOSE-028 Owner security-delta reacceptance of the D3b residuals delta (2026-10-13)

- D-028-SECURITY-DELTA-OWNER-REACCEPTANCE-D3B OWNER_APPROVED (OWNER_APPROVED_LOCAL_SECURITY_REPAIR_DELTA_ONLY, local only) at Platform b11b9979 / Web ab3ee1c2 / Mobile cf257dc6 (migrations 160-173, 028E / probe v3 / canary v2 tooling) on reviews 36-43 (review 43 CLOSED, SHA 201CE09A27E7E281BAC663B4111A5AD4C3F2C098C34EDAA6BDFDBF9D13D7AAD3). Nothing VERIFIED.
- D-D3B-MOVE-BY-OWNER: R42-1, R36-5, R39-1, R39-2, R40-1, R40-2, R40-4, F028D3B-8, F017C-4, ORPHAN-CLEANUP-022, R-A, R-C, R13-6, F028D7-02, F028D3A-3, R35-1, R36-1, R36-2, R36-3, R36-6, R36-7, R36-8, R36-9, F028D3B-1, F028D3B-2, R-D3B3-Q404, R37-1, R37-2, F028D3B-5, R36-4, R38-1, R38-3 = CLOSED_BY_INDEPENDENT_DELTA_REVIEW + OWNER_REACCEPTED. Exceptions: none.
- Counters: 0/0/1/54/60 -> 0/0/1/40/43 (P3 54 - 14 = 40; P4 60 - 17 = 43; P0 / P1 / P2 unchanged (0 / 0 / 1); uncounted moved: R-D3B3-Q404).

## Packet C index (single index; D-PACKET-C-CONSOLIDATED)

Tooling and documented limits, pre-Ring-3, not production-gating unless a gate says so (G13 names F028D3B-4).

1. F028D3B-4 - relacl owner pins (P3) [ledger: P3 OPEN, unchanged]
2. F028D3B-6 [ledger: P4 ROUTED, unchanged]
3. F028D3B-7 [ledger: P4 ROUTED, unchanged]
4. F028D3B-9 - RPC-only ACL alignment [ledger: P4 ROUTED_PACKET_C_OWNER_RATED_P4, unchanged]
5. R38-2 [ledger: P4 ROUTED, unchanged]
6. R40-3 [ledger: P4 ROUTED, unchanged]
7. R42-2 [ledger: P4 ROUTED, unchanged]
8. R42-3 [ledger: P4 ROUTED, unchanged]
9. LOCK-row test tolerance note - note, not a counted finding
10. component-pin weakness note - note, not a counted finding
11. "variable named raise" limit - documented limit
12. two-word token split limit - documented limit
13. RAISE-literal-with-semicolon over-flag - documented limit (fail-closed)
14. README/runbook token lists (SET CONSTRAINTS) - documentation
15. 169-171 REAPPLY-after-172 tooling note - note
16. 133/134 suite fixtures - tooling
17. OQ-CANARY-1 remainder - tooling
18. 028x preflight consolidation - tooling
19. runbook modes doc - documentation

## Production gates G1-G16 for migrations 121-173 (consolidated; D-GATES-G1-G16-CONSOLIDATED)

**None is done.** G1-G16 as numbered in D3b name migrations 160-173; every gate recorded for migrations 121-159 remains in force through G6. Also required: R9-3 production preflight (P2, open; account-deletion evaluability scan, JF-CLOSE-008) - NOT_DONE.

| Gate | Migrations | Proving script / runbook mode | Owner wording amendment (D3b) | Status |
|---|---|---|---|---|
| G1 | 160-167 | runbook modes 160..167 (tools/jf022-apply-runbook/apply_022s_migration.sh) after 159; 161 prelude (storage.objects, then shared_media_deletion_queue_v1, ACCESS EXCLUSIVE), 166 prelude (checkin_proofs SHARE ROW EXCLUSIVE), others none; a mode run early is refused; modes 156 / 157 refuse unless update_reservation_status_v3 is the pinned pre-158 body | - | NOT_DONE |
| G2 | 160-167 | tools/jf028e-edge/RELEASE_PREFLIGHT_028E.sql before / after each on the restored clone and production: PRE_160..PRE_167 before, PASS after, no FAIL in the D3b rows | - | NOT_DONE |
| G3 | 161; 169 / 170 | tools/jf028-d3b-residuals/SCHEDULE_SHARED_MEDIA_ORPHAN_SWEEP.sql as the database owner (pg_cron, hourly); 028E cron:joinfolk-shared-media-orphan-sweep-v1 PASS | Owner (D3b pass 3): orphan sweep scheduled only after 169 / 170 | NOT_DONE |
| G4 | release (F028P-2, pg_net; 121-173 release) | 028E row s7 (pg_net functions not executable by anon / authenticated) read on production before release (FAIL locally) | - | NOT_DONE |
| G5 | 160-173 (after 167, 169, 170, 171, 172, 173) | tools/jf028p-privacy/CANARY_PROBE_028P.mjs v2 on the restored clone (--storage after 173): 0 exposures | D-G5-CANARY-SEED: a --storage run is valid only when its archived targets were produced through _shared_media_dereference_hide_v1 (the 173 quarantine form); an in-place archived seed is a positive control, never a product measurement | NOT_DONE |
| G6 | client minimums; every earlier gate for 121-159 | Web >= ab3ee1c2, Mobile >= cf257dc6; every gate recorded for migrations 121-159 remains (incl. the 157 event-cancel fan-out worker schedule) | D-D3B-REACCEPTANCE-SCOPE-NOTE: minimums unchanged; F027-WEB-P1 (EventDetailPage.tsx:298) is not part of this reacceptance, routed to a separate Web pass before Ring 3 | NOT_DONE |
| G7 | 168 | runbook mode 168 after 167 (no prelude); a mode run early is refused; the apply role acts as every grantor and default-privilege role (the guard names missing roles) | - | NOT_DONE |
| G8 | 168 | 028E state:168 PRE_168 -> PASS; section 8 (public tables: RLS or no client grant) PASS on the restored clone and production before and after | - | NOT_DONE |
| G9 | 168 and every later migration creating a client-reachable table | explicit grants + RLS (D-SEC-Q13-B); checked by 028E section 8 | - | NOT_DONE |
| G10 | 169-172 | runbook modes 169 / 170 after 168 in a quiet window (169 storage.objects ACCESS EXCLUSIVE ~4 s); 171 after 170; 172 after 171; no prelude | - | NOT_DONE |
| G11 | 169-173 | 028E before / after each (PRE_17x -> PASS; section 9 v2 PASS; section 10), NEGATIVE_CONTROLS_028E.sh and RUNTIME_LOCK_PROBE_028E.sh (probe v3) --sentinel (0 hits, 0 blocked, 0 unexercised) on the restored clone; review the RLS pin set there | Owner: 028E + negative controls + probe v3 --sentinel | NOT_DONE |
| G12 | 162-170 | hosted apply role: 162-168 with HOSTED=1, then 169 / 170; EXCEPTED list reviewed | Owner: HOSTED=1 | NOT_DONE |
| G13 | 152-166 (owner-dependent pins) | owner-dependent pins resolved by an Owner decision before a hosted apply (F028D3B-4, Packet C) | stands (F028D3B-4 in Packet C) | NOT_DONE |
| G14 | 169 / 170 (schema jf_rls) | schema jf_rls stays out of the Data API schema list (hosted config check) | - | NOT_DONE |
| G15 | 171-172 | target Storage schema has object-versioning-core (171 refuses otherwise); noncurrent-listing probe re-run on the production Storage version after 172 | Owner: noncurrent probe after 172 on production Storage | NOT_DONE |
| G16 | 173 | runbook mode 173 after 172 in the same window (no prelude); after apply 028E state:173 zero flagged rows PASS (flagged rows proven 0) and the noncurrent probe clean on the production Storage version (028E section 10, canary v2 --storage); the 172 -> 173 chain runs inside one grace window or restore-in-grace is proven on a fresh object | Owner (D-R39-RATINGS and this record): mode 173 in the same window; flagged rows proven 0; a held-lease refusal is exit 2 (runbook) / rc 3 (psql) with the catalog unchanged: stop the workers (no lease) and rerun mode 173 in the same window | NOT_DONE |

## Scope note (D-D3B-REACCEPTANCE-SCOPE-NOTE)

- Client minimums (G6): Web ab3ee1c2, Mobile cf257dc6.
- F027-WEB-P1 (P1, Owner): Web ab3ee1c2 dashboard/src/pages/EventDetailPage.tsx:298 (`(products?.products || [])`) - products?.products on an array RPC; reserved-seating ticket Events cannot publish from the Event page. NOT part of this reacceptance; separate small Web pass before Ring 3 (JF-CLOSE-027).

- Next: Pre-Ring-3, Owner to sequence: (a) F027-WEB-P1 small Web pass (JF-CLOSE-027; EventDetailPage.tsx:298); (b) Packet C tooling / documented-limits pass (index in HANDOFF.md, 20261013_d3b_reacceptance). Production: G1-G16 and the R9-3 preflight, none done. PRODUCTION NOT_APPLIED for migrations 121-173.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-d3b-reacceptance-20261013/OWNER_REACCEPTANCE_RECORD_D3B.md

# HANDOFF - JF-CLOSE-027 F027-WEB-P1 Web repair (2026-10-13)

- F027-WEB-P1 (P1, Owner): OPEN_ROUTED -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW at Web cb4b9cb88cd878d22635124c63393d67a61ff5e9 (parent ab3ee1c2). EventDetailPage read get_event_ticket_products_v1 (Platform 20261116120000 :775, RETURNS TABLE) as { products }; now one typed reader + resolveReservedPublishReadiness. Other call sites already read an array.
- Proof: typecheck 0; node 522/522; vitest 556 (544 + 12 new) + 11 skipped; web 104/104; reverting the page fails 2 new tests, reverting the reader fails 4 (incl. (a)).
- G6 Web minimum stays ab3ee1c2; it moves to cb4b9cb8 (or its successor) only after Ring 3 confirms it. Pass is not closure: independent review NOT_DONE. JF-CLOSE-027 status unchanged; JF-CLOSE-028 counters unchanged.
- Evidence: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/f027-web-p1-20261013

# HANDOFF - Pre-Ring-3 Packet A2 simplification removals (2026-10-13)

- Packet A -> A2_IMPLEMENTED_AWAITING_RING3_REVIEW. Platform 353a0b2e82e070d272ab62f33dfd2e44638c5ed5 (parent b11b9979), Web 51a05cc0fc2108ef2a5c21320abac34fb2380914 (parent cb4b9cb8), Mobile ae43f3771892ab59bfe86b879e4e370f0cad810a (parent cf257dc6).
- Removed (files / committed bytes): Platform 16 / 167,997; Web 238 / 41,632,443 (Expo-root tree 201, logs/ 16); Mobile 115 / 39,290,817 (logs/ 16) + 13 wrappers. logs/ git-ignored in Web and Mobile.
- Left: frameSlotDefinitions.ts (D-SIMP-A2-1 a); every DEFER_TO_JF027 / PROTECTED / NEEDS_HUMAN / VERIFY row; Web root package.json + lock; 6 referenced wrappers (rule d); Mobile notify-transfer-* (g).
- Proof: Platform contracts 1066/3 (same 3) + validator PASS; Web typecheck 0, node 522, vitest 556 + 11 skipped, web 104; Mobile tsc 0, 594; identical after every batch; builds green. Rule (c): only the 3 Web-root tree tests went with the tree.
- SEC-A1-1: 2 keys (anon JWT, sb_publishable_; project nufwrcqjiwbtydgcsukv), 12 occurrences deleted, 1 still committed (Mobile supabase/.temp/phase2_classify.mjs); history not purged; rotation = Owner. No values recorded.
- G6 client minimums unchanged (Web ab3ee1c2, Mobile cf257dc6) until Ring 3 confirms the A2 HEADs. Pass is not closure: Ring 3 review NOT_DONE. JF-CLOSE-028 status and counters unchanged.
- Evidence: C:/dev/joinfolk-audits/simplification/packet-a2-20261013

# HANDOFF - JF-CLOSE-028 Ring 3 consolidated independent review, pre-JF027 (2026-10-13)

- Verdict **CLOSED** (reviewer only; procedural AI-session independence, not an external professional audit). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/delta-ring3-20261013/INDEPENDENT_RING3_REVIEW.md
- Bound: Platform 353a0b2e (from b11b9979), Web 51a05cc0 (from cb4b9cb8, from ab3ee1c2), Mobile ae43f377 (from cf257dc6). Manifest 173, #173 3AA8AF76...DC1C.
- STEP 1, diff audits:
  - 1a Platform: deletions only (16, equal to the A2 batches, hashes match); PROTECTED 7 unchanged.
  - 1b F027-WEB-P1: diagnosis holds (RETURNS TABLE at 20261116120000:775-776). One typed reader, no `as any`. Reverts re-run: full revert fails the suite; page 2, reader 4, gate 2, error 1 test(s) fail.
  - 1c A2 Web / Mobile: deletions + .gitignore; package.json / lock unchanged; rules (a) (b) (d) (g) items kept. The 15 known prose hits; 6 new doc-prose mentions of removed wrapper names (Mobile docs/control-plane-phase11.md).
- STEP 2, execution on own jf028ring3 stack (PG 17.6.1.167, Storage v1.77):
  - 2a full chain: 129-173 through the runbook, 160-173 under 6 load workers, all attempt 1, deadlocks 0 -> 0. Catalog == w173 reference (9,381). Reapply 173 no-op. Hosted-like HOSTED=1 162-168 + native 169-173 OK.
  - 2b gate battery: 028E 52 PASS + 6 local FAILs; probe v3 plain / --sentinel 0/0/0 (SETUP_RUNS 151); negative controls 177/177 (176 CAUGHT + 1 silence); canary valid 0 exposures (6 targets), in-place exit 2; contracts 1066 / same 3 fails; validator 0; spot check 5/5.
  - 2c clients: Web 0 / 522 / 556 + 11 / 104, builds 0; Mobile 0 / 594 / export 0; dashboard scripts the same 7 of 8 failing as the A2 baseline.
  - 2d reserved-seating publish e2e: (A) publishes; (B) NO_ACTIVE_TICKET_PRODUCT; (C) TICKET_PRODUCTS_UNREADABLE; ab3ee1c2 control reproduces the defect; GA path untouched.
- Moves:
  - F027-WEB-P1 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
  - Packet A -> A2_VERIFIED_AWAITING_OWNER_ACCEPTANCE.
- New findings: none. Counters 0/0/1/40/43 unchanged.
- PROPOSED to the Owner (not applied; G6 stays Web ab3ee1c2 / Mobile cf257dc6 until the Owner accepts):
  - G6 client minimums Web 51a05cc0 / Mobile ae43f377;
  - Platform pin 353a0b2e for the production gate run;
  - "RING3_CLOSED: JF027 may start".
- Next: Owner acceptance of the Ring 3 proposals; then JF027.
- Production: G1-G16 and the R9-3 preflight, none done. No Owner acceptance; JF-CLOSE-028 not VERIFIED; no commit. PRODUCTION NOT_APPLIED for migrations 121-173.

# HANDOFF - JF-CLOSE-028 Ring 3 Owner acceptance (2026-10-13)

- D-RING3-OWNER-ACCEPTANCE OWNER_APPROVED: Ring 3 CLOSED accepted (review SHA 419A02A5AD32DE87693B28B6809B4D0012BFE8FEFB35A26F1DCA17DA638F7A95; procedural AI-session independence, not an external professional audit). Nothing VERIFIED.
- F027-WEB-P1 (JF-CLOSE-027) = CLOSED_BY_INDEPENDENT_REVIEW + OWNER_ACCEPTED. TICKET_PRODUCTS_UNREADABLE is a kept blocker; definition v1.1 section 7 code names (TICKET_PRODUCTS_REQUIRED etc.) map to existing codes in JF027-P0, not renamed.
- Packet A = A2_CLOSED_OWNER_ACCEPTED.
- SEC-A1-1 resolved: K1 (anon JWT) and K2 (sb_publishable_) are public-by-design client keys for project nufwrcqjiwbtydgcsukv; no rotation; no service_role key found; history not purged (accepted).
- Counters 0/0/1/40/43 unchanged (no counted item closed).

## G6 client minimums and Platform pin (D-G6-CLIENT-MINIMUMS-2; supersedes the D3b G6 row)

- **G6 client minimums: Web >= 51a05cc0, Mobile >= ae43f377** (were Web ab3ee1c2, Mobile cf257dc6). Every gate recorded for migrations 121-159 remains (incl. the 157 event-cancel fan-out worker schedule). Status NOT_DONE.
- **Platform pin for the production gate run: 353a0b2e82e070d272ab62f33dfd2e44638c5ed5** (manifest 173, #173 3AA8AF768DACED53746D9DDD3CC0210082E15302AB8D35545F8227AB9806DC1C).
- G1-G5 and G7-G16: unchanged from the D3b consolidated table above. **None is done.** Also required: R9-3 production preflight (P2, open; account-deletion evaluability scan, JF-CLOSE-008) - NOT_DONE.

## Packet A3 (D-PACKET-A-ACCEPTED; OPEN, post-JF027 unless JF027 touches them (then handled inside JF027))

1. 44 NEEDS_HUMAN rows (Packet A1 inventory KEEP_NEEDS_HUMAN)
2. 15 known prose / doc / output-path hits (11 Platform docs/audits + CONFIG_SCHEMA.md prose lines, Platform .gitignore:18, 3 phase2_classify.mjs output writes)
3. 6 new prose mentions of removed wrappers (Mobile docs/control-plane-phase11.md lines 70, 73, 78, 158, 199, 203)
4. Mobile supabase/.temp/phase2_classify.mjs
5. Mobile notify-transfer-* Edge Functions (notify-transfer-invite, notify-transfer-review; deploy source unknown)

## JF027-P0 may start (D-JF027-START; read-only planning)

- Definition: C:/dev/joinfolk-audits/event-area-editor/EVENT_AREA_EDITOR_DEFINITION_V1_1_20261012.md (SHA-256 D4E903515B00D99C8B57235CFE04231BD29AF477DE791D60D1BB80A0753B53F7); AE-OD-1..19; AE-UX-1 (C:/dev/joinfolk-audits/event-area-editor/design-v1/SHA256.txt, SHA-256 7D99F9B69ED5110BC1C5B0C9296423D5609F934B4246C6B44DC09E11CC6CA54E).
- Surface inventory: C:/dev/joinfolk-audits/event-editor/EVENT_EDITOR_SURFACE_INVENTORY_20261012.md (SHA-256 6777B560587F9A12F28C5BEB74B1DE87AA7F80FE5C8CC7DE0683EB4EFCBA1466; form OD-1..15).
- Routed items: F028D3B-3, form OD-3, form OD-6, form OD-14, form OD-10, form OD-13, AE-OD-1, AE-OD-12, AE-OD-13, D-RES-1 UI check, D-RES-2 UI check, D-RES-3 UI check, R34-O1, F028D1-1, F028D1-3, F028R-4, F028D3A-2.

- Next: JF027-P0 (read-only planning) under D-JF027-START: inputs EVENT_AREA_EDITOR_DEFINITION_V1_1_20261012.md (d4e90351...53f7), AE-OD-1..19, AE-UX-1 (design-v1/SHA256.txt 7d99f9b6...), EVENT_EDITOR_SURFACE_INVENTORY_20261012 (form OD-1..15) and the JF027 routed items; map the definition v1.1 section 7 code names to existing codes (no rename). Packet A3 after JF027. Production: G1-G16 and the R9-3 preflight, none done; Platform pin 353a0b2e; PRODUCTION NOT_APPLIED for migrations 121-173.
- Production: PRODUCTION NOT_APPLIED for migrations 121-173.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-028/owner-decisions-ring3-acceptance-20261013/OWNER_ACCEPTANCE_RECORD_RING3.md (SHA-256 9E2BEEB39BF947F777D4B15C13076B896FE54A8FE51C455B48AB02DBD1E2613A)

# HANDOFF - JF-CLOSE-027 JF027-P0 Owner decisions (2026-10-14)

- Recorded: D-OQ027-1, D-OQ027-2, D-OQ027-3, D-OQ027-4, D-OQ027-9, D-OQ027-14, D-OQ027-15, D-OQ027-7-8, D-OQ027-REST, D-JF027-P1-SPLIT (verbatim in DECISIONS.md and the record).
- D-OQ027-REST: 19 accepted as recommended, OQ-027-26 routed to JF-CLOSE-021, OQ-027-6 / -25 / -30 NOT recorded (each contradicts D-OQ027-4; Owner to decide).
- D-JF027-P1-SPLIT: P1a = migrations 174-176, P1b = 177-179; each has its own independent review and Owner acceptance.
- Next: JF027-P1a (Platform migrations 174-176: Event-owned Area Plan, per-element freeze, product rules after a sale) under D-OQ027-1/-2/-3/-9/-14/-15 and D-JF027-P1-SPLIT; independent review and Owner acceptance of P1a before P1b (177-179). PRODUCTION NOT_APPLIED for migrations 121-173.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p0-20261014/OWNER_DECISIONS_RECORD_JF027_P0.md (SHA-256 2427BF126C7564A24EFF28922261149394775384D0818298358F9BE50CBB4535)

# HANDOFF - JF-CLOSE-027 JF027-P1a implemented (2026-10-14; PASS IS NOT CLOSURE)

- Platform 337cb5ef48e4d3d2f5a8746bd97811a4fd901f0a (parent 353a0b2e): migrations 174-176, manifest 176: 174 20270122120000_event_owned_area_plan_edited_element_by_element_from_one_template_catalogue_v1.sql 275C1B431726A024CC58FDC43EEA6CE3144EB1BF4AA9CBF0F51BBED04BED33C0; 175 20270123120000_area_plan_freezes_per_element_on_live_commitments_v1.sql 7D0651E23F30AC473F65B2ACF15B75930C802ED5264DC6DF9D6BC52748213948; 176 20270124120000_ticket_products_lock_price_and_category_after_sale_and_archive_instead_of_delete_v1.sql C92317CC0FB4AE2AE1777293CAE0E980E437372F14FC0E517FD7232D5AF8F4FC.
- State: IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. WORK_ITEMS implemented: WI-014, WI-015, WI-016, WI-017, WI-018, WI-071, WI-371, WI-380, WI-282, WI-284, WI-286, WI-288, WI-078, WI-084, WI-092, WI-100, WI-106, WI-114, WI-122, WI-130, WI-138, WI-146, WI-154, WI-162, WI-170, WI-178, WI-280, WI-007, WI-013, WI-035, WI-372, WI-373, WI-385, WI-410, WI-080, WI-088, WI-096, WI-104, WI-110, WI-118, WI-126, WI-134, WI-142, WI-150, WI-158, WI-166, WI-174, WI-182, WI-082, WI-090, WI-098, WI-112, WI-120, WI-128, WI-136, WI-144, WI-152, WI-160, WI-168, WI-176, WI-184, WI-276, WI-024, WI-025, WI-027, WI-036, WI-382, WI-383, WI-411, WI-420, WI-190, WI-192, WI-198, WI-200, WI-208, WI-216, WI-224, WI-250, WI-252, WI-254. Partial: WI-005, WI-416, WI-020, WI-021, WI-022, WI-023, WI-028, WI-278, WI-186, WI-194, WI-202, WI-210, WI-218, WI-226, WI-234, WI-240, WI-248, WI-256, WI-264.
- Owner to decide (D-OQ027-REST, not recorded: conflict with D-OQ027-4): OQ-027-6; OQ-027-25; OQ-027-30.
- Next: JF027-P1a independent review (another session; procedural AI-session independence) of Platform 337cb5ef (migrations 174-176, the tooling and tests), then Owner acceptance of P1a; P1b (177-179) after that (D-JF027-P1-SPLIT). The Owner also decides OQ-027-6 / -25 / -30 (not recorded: conflict with D-OQ027-4). PRODUCTION NOT_APPLIED for migrations 121-176.
- Production: PRODUCTION NOT_APPLIED for migrations 121-176.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1a-20261014/TASK_RECORD_JF027_P1A.md (SHA-256 B9F90FA4E0598E3609EC44CFD7FAF47F41720D368E486160A7A0693B98BDEF29)

# HANDOFF - JF-CLOSE-027 JF027-P1a records addendum (2026-10-14)

- Recorded verbatim: D-OQ027-6, D-OQ027-25, D-OQ027-30, D-OQ027-33, D-P1A-INTERPRETATIONS, D-P1A-LOCK-WINDOWS, R-P1A-1, D-P1A-NOT-DONE-ROUTING.
- OQ-027-6 accepted in the Owner form (P2 UI item); OQ-027-25 / -30 rejected. No P0 OQ remains open.
- Routing: P1b: S-3 order-time area capacity (WI-034 / WI-412); Pro gate on legacy layout writes (WI-005 / WI-416); Ended refusal on the existing product upsert (WI-194 .. WI-264 .E cells, WI-186); product description / picture columns (FM-20); 176 header lock-window text (D-P1A-LOCK-WINDOWS; no content change to 174-176); R-P1A-1 probe time-of-day fixture repair. P2: save plan as saved design (E-3); template illustration (D-OQ027-6); inspector requires a product-area mapping before publish (D-OQ027-33).
- G-gate note (D-P1A-LOCK-WINDOWS): migrations 174 (about 1 s: plan tables and Event writes wait) and 176 (1.3-2.4 s under load: product reads / writes and order creation wait) are applied once, in a quiet window; a reapply takes the same locks again.
- P1a stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (Platform 337cb5ef). PRODUCTION NOT_APPLIED for migrations 121-176.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p0-20261014/OWNER_DECISIONS_RECORD_JF027_P0_P1A_ADDENDUM.md (SHA-256 2F7BC8BB023905DF6112A6C43B0553DAF9D6F8894A3D757E252999C4B5BC5D5B)

# HANDOFF - JF-CLOSE-027 independent review 44 of JF027-P1a (2026-10-14)

- Verdict: REOPENED (R44-1). P1a: IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW -> REOPENED_BY_INDEPENDENT_REVIEW. AS1, AS2, AS5, AS6 and Step 1 passed; AS3 failed one decision path (D-OQ027-33 through the plan edit); every reviewer plant of AS4 was caught.
- R44-1 (proposed P3): the last-area rule of D-OQ027-33 is bypassed through the plan edit: save_event_area_plan_v1 deletes an area (or converts it to a venue feature) that is a product's only Sold-here area, leaving the product mapped to no live sellable area with its key dangling. Repro: out/as3/run6.txt rows O2.obs / O1.obs (scripts/as3/as3_tests2.sql, block O2): Event e3 published; p34 Sold here only in Z1; set_event_area_products_v1(Z1, []) -> PRODUCT_SECTION_MAPPING_ORPHANED; save_event_area_plan_v1 [area_delete Z1] -> ok; p34 allowed_section_keys = [k1f7e7632bd9f], 0 live areas; p35 Sold here only in Z2; [area_update Z2 type feature] -> ok; p35 0 sellable areas
- R44-2 (proposed P4): the plan write token jf027.plan_write is a transaction-local setting any session can set; from a raw SQL session holding the authenticated role a forged token lets the legacy resnapshot_event_layout_v2 overwrite an Event-owned plan. Repro: out/as3/run6.txt row P8.obs: SELECT resnapshot_event_layout_v2(e9, <new hash>) FROM (SELECT set_config('jf027.plan_write', e9 || ':' || pg_current_xact_id(), true)) as the e9 Owner -> plan rows replaced (plan_changed true); without the token the same call is refused EVENT_LAYOUT_SOURCE_MISMATCH (P4)
- R44-3 (proposed P4): delete_event_ticket_product_v1 and archive_event_ticket_product_v1 are not Pro ticket-sales gated (ticket_mode false): a Semi-Pro Host deleted and archived products of its Event. Repro: out/as3/run6.txt row PRO.obs (Host C semi_pro, Event e6: archive p61 ok, delete p62 ok)
- R44-4 (proposed question): implementer interpretation 'an area counts only allocations in that area' is not named in D-P1A-INTERPRETATIONS; definition 6.2 ('committed = the element (or a seat inside it, or a product sold in it) has a live allocation or active hold') admits the broader reading. Repro: out/as3/run6.txt row O1.obs
- Next: JF027-P1a repair pass for R44-1 (the D-OQ027-33 last-area rule reached through save_event_area_plan_v1: area delete / conversion to a venue feature leaves a product mapped to no live sellable area, with its key dangling), then a delta independent review, then Owner acceptance of P1a; the Owner also rules on R44-2 / R44-3 / R44-4 (P4 / questions). P1b (177-179) after P1a acceptance (D-JF027-P1-SPLIT). PRODUCTION NOT_APPLIED for migrations 121-176.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review44-20261014/INDEPENDENT_REVIEW_44.md (SHA-256 C915AB8FFB16DFA4050FB0EE412504C301A8316D6B02E30321E17F41D90BF94F); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review44-20261014.

# HANDOFF - JF-CLOSE-027 JF027-P1a-R Owner decisions (2026-10-14)

- Recorded verbatim: D-R44-1, D-R44-2, D-R44-3, D-OQ027-34, D-P1B-RENUMBER.
- R44-1 -> D-R44-1 (Owner-rated P3); repair in P1a-R (migration 177).
- R44-2 -> D-R44-2 (Owner-rated P4); documented limit; P1b if small, otherwise Packet C.
- R44-3 -> D-R44-3 (Owner-rated P4); P1b (joins the Pro gate on legacy writes item).
- R44-4 -> D-OQ027-34; answered by D-OQ027-34 (implementer reading confirmed).
- P1b migrations are 178-180 (D-P1B-RENUMBER). PRODUCTION NOT_APPLIED for migrations 121-176.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1a-r-20261014/OWNER_DECISIONS_RECORD_JF027_P1A_R.md (SHA-256 ECF1F613EDF0484F1E0D0294DA331109ADD5D9860CF93E5939C762151C544737)

# HANDOFF - JF-CLOSE-027 JF027-P1a-R (review-44 R44-1 repair; migration 177) (2026-10-14)

- Platform 9ec5c102 (parent 337cb5ef, one commit): migration 177 20270125120000_area_plan_save_unmaps_products_of_a_removed_area_under_the_sold_here_orphan_rule_v1.sql (LF SHA-256 3EC7E81F50E93F6E7BA1BAECD0A8C5B0AF3B6A5DDB702614AD158360F97A7171); manifest 177.
- R44-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R44-1): migration 177 (save_event_area_plan_v1 applies the Sold-here orphan rule; mapping and area-price cleanup).
- R44-2 -> ROUTED (D-R44-2): P1b (transaction-local check if small) or Packet C; documented limit.
- R44-3 -> ROUTED (D-R44-3): P1b (joins the Pro gate on legacy writes item).
- R44-4 -> CLOSED_BY_DECISION (D-OQ027-34): implementer reading confirmed; freeze matrix 6.2 read that way.
- R-P1A-1 -> REPAIR_IMPLEMENTED (R-P1A-1): probe fixture fixed times of day; contract test; window run (TimeZone) with the 337cb5ef positive control.
- P1a stays REOPENED_BY_INDEPENDENT_REVIEW until review 45. Next: Independent review 45 (delta review of JF027-P1a-R: Platform 9ec5c102, migration 177, the R-P1A-1 tooling) in another session; then Owner acceptance of P1a. P1b migrations are 178-180 (D-P1B-RENUMBER) after P1a acceptance. PRODUCTION NOT_APPLIED for migrations 121-177.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1a-r-20261014/TASK_RECORD_JF027_P1A_R.md (SHA-256 409DA34F195367D732293ECBCB9EC38BB4B1E71FF2E264656A11115EB5B9D973).

# HANDOFF - JF-CLOSE-027 independent review 45 of JF027-P1a-R (2026-10-14)

- Verdict: REOPENED (R45-1, R45-2). STEP 0 / STEP 1 / AT1 / AT3 / AT4 / AT5 passed; AT2 failed on R45-1 and found R45-2. R44-1 -> REOPENED_BY_INDEPENDENT_REVIEW; R-P1A-1 checks passed (stays REPAIR_IMPLEMENTED); P1a stays REOPENED_BY_INDEPENDENT_REVIEW.
- R45-1 (proposed P4, reopens): save_event_area_plan_v1 refuses (PRODUCT_PRICE_LOCKED) the feature conversion of a priced area for a product sold everywhere (NULL keys) that has a sale in another area; D-R44-1 and the 177 record say the save removes that area price. Repro: review45-20261014/scripts/as3/r45_at.sql block P6 (Event f9: product f0 NULL keys, area price on Z4, valid ticket in Z5; save area_update Z4 -> feature) -> out/at/r45_at_on_w177.txt row 13: PRODUCT_PRICE_LOCKED (field section_price_overrides, committed 1); Z4 still standing, price kept
- R45-2 (proposed P3, reopens): The D-R44-1 invariant (no mapping references a missing area) is broken through the legacy upsert_event_ticket_product_v3, which the Web / Mobile clients call: on a venue-bound Event whose plan became Event-owned, it maps a product to (and prices) the key of an area deleted from the plan. Repro: review45-20261014/scripts/as3/r45_at.sql blocks P9 / P9b (world Event e9, venue layout ...e000...0001, section FLOOR made sellable in P9b) -> out/at/r45_at_on_w177.txt rows 20 (price {FLOOR: 0} accepted) and 21 (keys [FLOOR] accepted; dangling map + price; orphans [9a]); same rows on w176
- R45-3 (proposed P4): The Sold-here path and the plan save count a feature key differently: set_event_area_products_v1 accepts removing Z1 from [Z1, BAR(feature)], leaving the product mapped only to a feature key (no live sellable area); the plan save refuses the same outcome. Repro: r45_at.sql block P3c -> out/at/r45_at_on_w177.txt row 19: soldhere_removal ok, dd keys [BAR], orphans_f6 [dd]
- Next: JF027-P1a repair pass for review 45: R45-1 (the plan save refuses, PRODUCT_PRICE_LOCKED, the feature conversion of a priced area of a sold product sold everywhere; D-R44-1 says the price is removed) and R45-2 (the legacy upsert_event_ticket_product_v3 writes a mapping / area-price key that names no area of an Event-owned plan; pre-existing at 176; the Owner may route it with the P1b legacy-write items); then a delta independent review, then Owner acceptance of P1a (174-177 + repair). The Owner also rates R45-1..3. P1b (178-180, D-P1B-RENUMBER) after P1a acceptance; D-OQ027-35 (archived products) lands in P1b. PRODUCTION NOT_APPLIED for migrations 121-177.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review45-20261014/INDEPENDENT_REVIEW_45.md (SHA-256 098CEB9D98C569E2EE6106509ABBC1F7F0686C52547B7288C6E04467BF5ECCF6); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review45-20261014.

# HANDOFF - JF-CLOSE-027 JF027-P1b Owner decisions (2026-10-14)

- Recorded verbatim: D-R45-1, D-R45-2, D-R45-3, D-OQ027-35, D-P1B-SCOPE, D-P1-MERGED-REVIEW.
- R45-1 -> D-R45-1 (Owner-rated P4); repair in P1b (migration 178).
- R45-2 -> D-R45-2 (Owner-rated P3); repair in P1b (migration 178).
- R45-3 -> D-R45-3; P1b (migration 178): one mapped-area helper used by Sold here, the plan save and the legacy upsert.
- P1b = 178 product rules v2, 179 readiness + publish v4, 180 buyer projection + S-3 + modules/authority (D-P1B-SCOPE); review 46 covers 174-180 (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-177.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1b-20261014/OWNER_DECISIONS_RECORD_JF027_P1B.md (SHA-256 33173EB762F213F8B307837D37CF498EF912395B9A97967E26F92C4BCEBF95D4)

# HANDOFF - JF-CLOSE-027 JF027-P1b (migrations 178-180) (2026-10-14)

- Platform ac4543fc (parent 9ec5c102, one commit): manifest 180.
- #178 20270126120000_ticket_product_rules_v2_validate_every_write_against_the_event_plan_v1.sql (LF SHA-256 5C505A4F0B9456F2DB88AD7CF06CF147B6F9D5FB09C9A062C0CE33629FC91728).
- #179 20270127120000_one_server_readiness_list_and_publish_v4_on_the_event_plan_v1.sql (LF SHA-256 40787477500A977687FC1B1D64E716FFF9884DBF95733EA8BB58EC09F2594E69).
- #180 20270128120000_one_buyer_projection_area_capacity_at_order_time_and_commerce_mode_lock_v1.sql (LF SHA-256 07373AFEC911EBC785CA93A9355A3B3F80E5ABF71153CCB376800960024C1AA2).
- R45-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R45-1): migration 178: the rules trigger admits removing the area price of a key that is no longer a sellable area (feature conversion).
- R45-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R45-2): migration 178: upsert_event_ticket_product_v3 (same signature) validates keys and area prices against the Event plan, orphan rule, Pro gate, Ended refusal; EVENT_LAYOUT_SNAPSHOT_NOT_FOUND on a venue-bound Event without a plan.
- R45-3 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R45-3): migration 178: one mapped-area helper used by Sold here, the plan save, the legacy upsert and the rules trigger.
- R44-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R44-2 / D-P1B-SCOPE): migration 178: the plan write token is a private table row of the current transaction (42 lines <= 80); no function reads jf027.plan_write.
- R44-3 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R44-3 / D-P1B-SCOPE): migration 178: archive / delete, the legacy upsert and the legacy Event layout writes take the Pro ticket-sales gate.
- P1b -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW; P1a stays REOPENED_BY_INDEPENDENT_REVIEW; review 46 covers 174-180 (D-P1-MERGED-REVIEW).
- Open for the Owner: OQ-027-36 (Owner + active Manager for modules (as the plan editor predicate), trash Owner-only; one-line change in a later migration); OQ-027-37 (P3, before Mobile moves to get_event_seat_availability_v5: validate section keys against the Event plan in create_commerce_order_v2, keeping v1 untouched); OQ-027-38 (P4 (after Mobile reads v5): revoke get_buyer_venue_zones_v1 / get_venue_layout_v1, drop the counts from the buyer branch of get_event_ticket_products_v1); OQ-027-39 (yes: governed RPC in P2, column revoke in P4 when G6 moves).
- Next: Independent review 46 of JF027-P1 (174-180 together, D-P1-MERGED-REVIEW): Platform ac4543fc (migrations 178-180 + the 174-177 base), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict. Open for the Owner: OQ-027-36..39. PRODUCTION NOT_APPLIED for migrations 121-180.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1b-20261014/TASK_RECORD_JF027_P1B.md (SHA-256 95862AA97309EEEB8EEDBF5CC10F6ECAEF720E495F3EA4B9895481BC6E533575).

# HANDOFF - JF-CLOSE-027 independent review 46 of JF027-P1 (2026-10-14)

- Verdict: REOPENED (R46-1). STEP 0 / STEP 1 / AU1 / AU2 / AU4 / AU5 / AU6 passed; AU3 failed on R46-1 only (103 of 104 own rows PASS). P1b -> REOPENED_BY_INDEPENDENT_REVIEW; P1a stays REOPENED_BY_INDEPENDENT_REVIEW.
- R46-1 (proposed P4, reopens): get_event_seat_availability_v5 returns the stored area geometry unfiltered; on a plan copied from a venue layout that geometry is the venue section row, so buyers read the area capacity, the section key, layout_id and the whole topology_meta (PP-4: not exposed; the 180 header says capacities, short codes and topology are not exposed). Repro: scripts/au/r46_au.sql row V5-12 (out/au/AU_on_w180.txt); scripts/au/probe_pp4_legacy.sql -> out/PROBE_R46_1_PP4_LEGACY.txt (v5 and v4 key lists, before and after an Event-owned edit); scripts/au/probe_pp4_legacy_seats.sql -> out/PROBE_R46_1_PP4_LEGACY_SEATS.txt (seat geometry = the venue row and seat records)
- R46-2 (proposed P4, observation): the legacy upsert_event_ticket_product_v3 rewrites the area mapping of an archived product, which Sold here refuses (PRODUCT_NOT_FOUND, D-OQ027-35). Repro: scripts/au/r46_au.sql row PL-03 (OBSERVED detail)
- Next: JF027-P1 repair pass for review 46: R46-1 (get_event_seat_availability_v5 returns the stored area / seat geometry unfiltered; on plans copied from a venue layout it carries the area capacity, the section key, layout_id and topology_meta: PP-4; build the buyer geometry from an allow-list; add a venue-sourced plan to the 180 proof V10 and the [p1b] plants); the Owner rates R46-1 / R46-2 (R46-2: the legacy upsert rewrites an archived product's keys, observation); then a delta independent review of the repair (174-180 with the repair), then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). Pre-rulings recorded: OQ-027-36 (modules: Owner + active Manager; at 180 Owner-only, to implement), OQ-027-37 known limit (P3 / 181), OQ-027-38 P4, OQ-027-39 P2 / P4. PRODUCTION NOT_APPLIED for migrations 121-180.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review46-20261014/INDEPENDENT_REVIEW_46.md (SHA-256 5C9B0594B163E86AC44031B5784CBF08B49497FEBAB73735DA8B58EAE14ACE43); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review46-20261014.

# HANDOFF - JF-CLOSE-027 JF027-P1-R2 Owner decisions (2026-10-14)

- Recorded verbatim: D-R46-1, D-R46-2, D-OQ027-36-IMPL, D-P1A-LOCK-WINDOWS-2, D-P3-RENUMBER.
- R46-1 -> D-R46-1 (Owner-rated P4); repair in P1-R2 (migration 181), before any client moves to the buyer projection.
- R46-2 -> D-R46-2 (Owner-rated P4); repair in P1-R2 (migration 181).
- OQ-027-36 -> D-OQ027-36-IMPL; set_event_modules_v1: Owner and active Manager; trash Owner-only; migration 181.
- 178 product-table lock window joins D-P1A-LOCK-WINDOWS; P3 Platform migrations are 182 (OQ-027-37) and 183 (OQ-AE-20a). PRODUCTION NOT_APPLIED for migrations 121-180.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-r2-20261014/OWNER_DECISIONS_RECORD_JF027_P1_R2.md (SHA-256 08AED5496B5A3C58B98A4DAA9809EC39D8A58C6AF3AC649467AF5F48291A11A7)

# HANDOFF - JF-CLOSE-027 S0 Owner decisions: track map and S track (2026-10-14)

- Recorded verbatim: D-027S-OQ-ALL, D-027S-F031-FIRST, D-027S-ORDER, D-LEDGER-TRACKS, D-027-TRACKS. JF-CLOSE-027 = umbrella of AE / S / D; it closes when all three close.

| Track | Scope | Packets / next | Closes when |
|---|---|---|---|
| AE | Event area editor + Event form (P0-P4) | next: JF027-P1-R46-REPAIR-THEN-DELTA-REVIEW (P1-R2 implementation exists at Platform 7821282b with no ledger record as found) | P4 closed |
| S | Surface convergence: S0 + 8 S packets | next: JF027-S-F031-RUNTIME-PROOF, then S-IO -> S-WT -> S-PM -> S-HM -> S-DB -> S-PW -> S-DE -> S-OPS | all 8 S packets closed |
| D | Design per surface by artboard (AE-UX-1 method) | 66 D-ONLY surfaces + 12 foundation findings; last in order | every D surface accepted by artboard |

- S order (D-027S-ORDER): JF027-S-F031-RUNTIME-PROOF -> S-IO -> S-WT -> S-PM -> S-HM -> S-DB -> S-PW(+184) -> S-DE -> S-OPS -> D. AE P2/P3 may run in parallel with S-PM.
- Ledger writes are serialized; reviews bind to their own track's latest after-copies (D-LEDGER-TRACKS). CAP-25 corrected; LG-LEGAL-TEXTS-LOADED on JF-CLOSE-035.
- Repository HEADs as found: Platform 7821282b (P1-R2, not yet recorded), Web 51a05cc0, Mobile ae43f377. PRODUCTION NOT_APPLIED for migrations 121-180.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-s0-20261014/OWNER_DECISIONS_RECORD_JF027_S0.md (SHA-256 FB25ABF686FD4170E5361F3EB19E45C6F8F2CBA608600FEEFC3FD00C6F287A84)

# HANDOFF - JF-CLOSE-027 JF027-P1-R2 (migration 181) (2026-10-14)

- Platform 7821282b (parent ac4543fc, one commit): manifest 181.
- #181 20270129120000_buyer_projection_geometry_allow_list_archived_product_keys_and_manager_module_settings_v1.sql (LF SHA-256 3C2C697D2BDB9D262A507CB7A2146468DF1E50B8EBB120CC9E646BFC87109290).
- R46-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R46-1): migration 181: _event_buyer_shape_v1 (allow-list, no role may execute it); get_event_seat_availability_v5 in place builds area / seat geometry, focal object and boundary through it on every plan origin.
- R46-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R46-2): migration 181: the legacy upsert refuses a change of an archived product's mapping keys or area prices (PRODUCT_NOT_FOUND, as Sold here).
- OQ-027-36 -> IMPLEMENTED (D-OQ027-36-IMPL): migration 181: set_event_modules_v1 admits the Owner or an active Manager of the Event's business; trash_draft_event_v2 unchanged (Owner-only, pinned).
- P1a / P1b stay REOPENED_BY_INDEPENDENT_REVIEW until review 47 (D-P1-MERGED-REVIEW). P3 Platform migrations are 182 / 183 (D-P3-RENUMBER).
- Next: Independent review 47 of JF027-P1 (174-181; the review-46 repairs R46-1 / R46-2 and OQ-027-36 in migration 181 at Platform 7821282b), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1-r2-20261014/TASK_RECORD_JF027_P1_R2.md (SHA-256 5175311084B3BFFD97E2C350ECB0036E46F847162B4618996D087283E7C4171D).

# HANDOFF - JF-CLOSE-027 S track: F-031 runtime proof (2026-10-14)

- Verdict UI_ONLY: 440 cells (44 client-path actions x 10 actors: Owner / Manager / Staff all keys / Staff no key of Host A; Owner / Staff of Host B; exact-Event Manager / Staff / Scanner; Personal). Violations 0; 315 of 330 DENY cells refused (the rest not testable on the chain / dead client path). F-031 -> UI_ONLY_ROUTED_S-HM/S-DB.
- UI items: U1 / U2 (Web Reservations / Analytics tabs shown to Managers, server refuses) -> S-DB; U3 (Mobile reservation-manage links) / U4 (Mobile product switch calls a non-executable RPC) -> S-HM; U5 (/messages unguarded) -> S-DB.
- Server over-refusals (no exposure): Manager Event reservations + Staff reservation_check_in -> F028D1-1 / JF-CLOSE-017; Manager ticket metrics -> JF-CLOSE-014. Owner questions OQ-F031-1..3.
- No repair pass precedes S-IO. S next: JF027-S-IO (A-05 login route first). Global next_checkpoint unchanged (JF027-P1-REVIEW47, AE track). Disposable stack removed. PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-f031-proof-20261014/PROOF_REPORT_F031.md (SHA-256 7307F69BBBBC4E5C61027EE9EC92C88C2542302C317BDFB976958503F80FFD0C)

# HANDOFF - JF-CLOSE-027 F-031 Owner decisions (2026-10-14)

- Recorded verbatim: D-F031-1, D-F031-2, D-F031-3, D-F031-UI, D-TESTCHAIN-SKIP10. F-031 -> UI_ONLY_CLOSED_BY_PROOF.
- Manager = Owner minus money, roles and trash: Manager analytics, Event reservations and keyed Staff reservation check-in are to be allowed (repair in S-DB Platform part after a re-proof on a chain with the 10 skipped migrations); Manager payment / order reads stay refused.
- U1-U5 accepted UI_ONLY and routed (S-DB: U1, U2, U5; S-HM: U3, U4). Packet C gains the TEST_ONLY chain for the 10 skipped migrations. PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-s-f031-20261014/OWNER_DECISIONS_RECORD_JF027_S_F031.md (SHA-256 3BF7D4AED8220F06B4900FEEDFE5E85118B81B3F696223CDAABAEB265819E76E)

# HANDOFF - JF-CLOSE-027 S track: S-IO implemented (2026-10-14)

- JF027-S-IO -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Web 652e38fb (parent 51a05cc0), Mobile 7e67c669 (parent ae43f377); Platform 7821282b unchanged; RPC surface and authority unchanged.
- Checklist 31 rows: PASS 18, OQ 13. A-05 login route fixed with a typed transfer intent; sign-in failure classes (Mobile + Web); professional entry / screens error vs not-found + i18n; hub Web password + app-absent fallback; /personal intent; Public Web AASA valid.
- Suites: dash typecheck exit=0 | dash node ℹ tests 522 ℹ pass 522 ℹ fail 0 ℹ skipped 0  exit=0 | dash vitest       Tests  567 passed | 11 skipped (578)  Test Files  46 passed | 1 skipped (47) exit=0 | tsc exit=0 errors=0 | node files=64 ℹ tests 603 ℹ pass 603 ℹ fail 0  exit=0. Builds: web build exit=0 | dashboard build exit=0 | mobile expo export exit=0 › android bundles (1): › ios bundl. Mutants 5/5 killed.
- OQ-027S-IO-1..7 (assetlinks fingerprint; Platform apps/web verified page + K-001/K-012/K-015; legal texts; M-049 offline proof; email template; Android /claim intent filter).
- Next S check: JF027-S-IO-INDEPENDENT-REVIEW. G6 client minimums unchanged until review. PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-io-20261014/TASK_RECORD_S_IO.md (SHA-256 506E6F236E298BD47B22291EEED7FD61AE9EA5E476AF31013CA624CA4063FDE8)

# HANDOFF - JF-CLOSE-027 independent review 47 of JF027-P1-R2 / P1 174-181 (2026-10-14)

- Verdict: REOPENED (R47-1). STEP 0 / STEP 1 / AV2-AV6 passed; AV1 failed on R47-1 only (the leak repair holds: 0 PP-4 keys / 0 host markers everywhere). P1-R2 and R46-1 -> REOPENED_BY_INDEPENDENT_REVIEW.
- R47-1 (proposed P4, reopens): v5 drops the focal point and the boundary of a saved-design copy: a buyer gets no focal shape and an empty boundary (over-reach of the D-R46-1 allow-list). Repro: review47-20261014/scripts/au/r47_av.sql on a clone of w181 (fixture origin SVD = e181('a3')): rows AV1_SVD_{buyer31,owner01,staff03}_focal_shape and _boundary_shape fail (6 rows); out/av/AV_SUMMARY.txt plan block SVD 180 vs 181.
- R47-2 (proposed P4, observation): The focal / anchor flag that D-R46-1 allow-lists is not returned: v5 areas carry no anchored_to_focal on any plan origin (180 and 181 alike). Repro: r47_av.sql rows AV1_<origin>_<caller>_anchor_flag_present (15 rows fail on w180 and on w181).
- R47-3 (proposed P4, observation): Venue-copied seats come back with geometry {} and legacy snapshot / resnapshot plans have no focal object or boundary at all: a buyer cannot place venue seats or orient on a legacy plan. Repro: r47_av.sql rows AV1_{SVD,SNP,RSN}_*_seat_shape (A1..A3 = {}); AV1_SNP_stored / AV1_RSN_stored (focal NULL, boundary NULL).
- R47-4 (proposed P4, observation): set_event_modules_v1 has no lifecycle gate: the Owner and now an active Manager can switch the commerce mode of an Ended Event (parity holds; pre-existing for the Owner). Repro: r47_av.sql rows AV4_P5_ended_event_manager_parity_with_owner (PASS) and AV4_P5_REPORT_ended_event_commerce_switch.
- R47-5 (proposed P4, observation): Behaviour row M181_04_event_assignment_only_refused runs on an Event where actor 04 has no assignment. Repro: out/mut_r47/MUTANTS_RESULT.txt m6 (equivalent); out/mut_r47/PROBE_M6_on_w181.txt and PROBE_M6_on_mutant.txt.
- R47-6 (proposed P4, observation): 178's product-table window measured 2,083 ms under 6 load workers (P1-R2: 1,895 ms; the decision cites ~1.6 s). Repro: out/b/LOCK_WINDOWS.txt; out/b/load/LOCKWAIT_event_ticket_products.txt (20:38:26.575 2083 ms inside MODE 178 20:38:23.969-20:38:30.782).
- R47-7 (proposed P4, observation): Host-authored text channels remain in the allow-list: a lower-case shape word (<= 32 chars) and path data over the SVG alphabet pass. Repro: r47_av.sql rows AV4_P6_REPORT_shape_word_channel / _path_alphabet_channel.
- Next: JF027-P1 repair pass for review 47: R47-1 (get_event_seat_availability_v5 drops a saved-design copy's focal point and frame: focal_object = {kind:saved_design} with no shape, boundary = {geometry:{}}; read focal_object.point x / y and boundary.frame_def w / h through the allow-list or normalise them at seed time; flip behaviour row S_SVD_focal_kind_only_boundary_empty) and R47-2 (the D-R46-1 allow-listed focal / anchor flag: add anchored_to_focal to the v5 area payload or have the Owner rule its meaning); the Owner rates R47-1..7 (R47-3..7 observations: venue seat placement / legacy focal for P2, modules lifecycle gate, M181_04 fixture, 178 window 2,083 ms, host text channels); then a delta independent review of the repair (174-181 with the repair), then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-181.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review47-20261014/INDEPENDENT_REVIEW_47.md (SHA-256 091074ACF19236C6CF9BDACC2D50EDEAC65F2BA6BB5E5E72354CB5773544BC9D); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review47-20261014.

# HANDOFF - JF-CLOSE-027 JF027-P1-R3 Owner decisions (2026-10-14)

- Recorded verbatim: D-R47-1, D-R47-2, D-R47-3, D-R47-4, D-R47-7, D-R47-5, D-P1A-LOCK-WINDOWS-3, D-P3-RENUMBER-2.
- R47-1 -> D-R47-1 (Owner-rated P4); repair in P1-R3 (migration 182): the allow-list reads every stored geometry form; the 181 row S_SVD_focal_kind_only_boundary_empty and its contract pin are superseded.
- R47-2 -> D-R47-2 (Owner-rated P4); repair in P1-R3 (migration 182): areas return anchored_to_focal (AE-OD-16).
- R47-3 -> D-R47-3 (Owner-rated P4); repair in P1-R3 (migration 182: venue seat placement allow-listed; readiness MISSING_FOCAL_ANCHOR warning) + P2 input (complete the plan).
- R47-4 -> D-R47-4 (Owner-rated P4); repair in P1-R3 (migration 182): module settings join the freeze matrix.
- R47-7 -> D-R47-7 (Owner-rated P4); repair in P1-R3 (migration 182 server refusal) + P2 (client prevention).
- R47-5 -> D-R47-5 (Owner-rated tooling); P1-R3 tooling: behaviour row M181_04 targets the assigned Event.
- R47-6 -> D-P1A-LOCK-WINDOWS-3 (Owner-rated accepted); 178's ~2.1 s window accepted (closed by decision in P1-R3 Step 4).
- 178's ~2.1 s window accepted (D-P1A-LOCK-WINDOWS-3); P3 Platform migrations are 183 (order-body check), 184 (atomic split), 185 (public-button field, S-PW) (D-P3-RENUMBER-2). PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-r3-20261014/OWNER_DECISIONS_RECORD_JF027_P1_R3.md (SHA-256 0539129021561D1BE128BB5A936B450795E24BF59210B146EC057DD2910A6672)

# HANDOFF - JF-CLOSE-027 S-IO addendum (2026-10-14)

- D-S-IO-ADDENDUM recorded. Platform 2aa4e718 (parent 7821282b): marketing app only (verified page success only when confirmed; exact auth callback routing; localized login errors; deletion next step). Manifest 181 unchanged; 0 supabase/ paths.
- Checklist: K-001, K-010, K-012, K-014 PASS. STOPPED: F-024 / X-001 e-mail template (supabase/functions) -> OQ-027S-IO-ADD-1. K-015 unchanged (OQ-027S-IO-5).
- Launch gates: LG-ANDROID-FINGERPRINT (new), LG-LEGAL-TEXTS-LOADED (M-002 / M-006 / K-005 / K-007). IO-4 / IO-7 -> S-PM; M-063 -> S-WT.
- S-IO stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (Web 652e38fb, Mobile 7e67c669, Platform 2aa4e718). PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-io-addendum-20261014/TASK_RECORD_S_IO_ADDENDUM.md (SHA-256 B8688658946096575000203F40A70603A01D8B3167B00834E248F85DA12F4FFF)

# HANDOFF - JF-CLOSE-027 S-IO addendum 2 (2026-10-14)

- D-S-IO-ADDENDUM-2 recorded. Platform f2cfdb71 (parent 2aa4e718): supabase/functions only (4 files); password-changed mail in tr / en / de / es from user_profiles.preferred_language, fallback en. Manifest 181 unchanged; 0 paths outside supabase/functions.
- F-024 / X-001 PASS (Deno 17 / 17; rendered per locale). K-015 -> S-PM (OQ-027S-IO-5). Supabase Auth templates (signup / recovery) are outside this scope.
- S-IO stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (Web 652e38fb, Mobile 7e67c669, Platform f2cfdb71). PRODUCTION NOT_APPLIED for migrations 121-181.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-io-addendum2-20261014/TASK_RECORD_S_IO_ADDENDUM_2.md (SHA-256 F15E9D08780BD41A881AB374A9999E43686FA2B2769FD521353E5521DC8367C4)

# HANDOFF - JF-CLOSE-027 independent review 49 of S-IO (+ addenda 1 and 2) (2026-10-14)

- Verdict: REOPENED (R49-1, R49-2). STEP 0 / STEP 1 / AW1-AW4 / AW6-AW8 / AW10 passed; AW5 and AW9 fail on pre-existing missing locale keys on S-IO surfaces. S-IO -> REOPENED_BY_INDEPENDENT_REVIEW.
- R49-1 (proposed P4, reopens): M-063 transfer screen (A-05 path) shows the raw key 'transfer_not_ready' in every language: t("transfer_not_ready") has no entry in transfer.json for tr / en / de / es and no defaultValue; the S-IO checklist row M-063 records the 'not ready' state and one language = YES. Repro: Mobile 7e67c669 screens/control/TransferAcceptScreen.tsx:176 (Accept on a transfer in status approved / pending_review); locales/*/transfer.json has no transfer_not_ready; out/AW5_KEYS.txt + out/AW9_LANGUAGE_SCAN.txt (RAW-KEY rows). Pre-existing at ae43f377; on the screen S-IO edited.
- R49-2 (proposed P4, reopens): M-004 Mobile sign-in is not one language on tr / de / es: the Event-link intent hint t("events:deep_link.sign_in_context") exists in no locale (English defaultValue everywhere), and the touched auth namespace lacks 12 forgot_password.* keys in tr / de / es (plus error_message in all four), so the forgot-password screen linked from sign-in is English on tr / de / es; checklist M-004 records one language = YES. Repro: Mobile 7e67c669 app/(auth)/sign-in.tsx:192 and app/(auth)/forgot-password.tsx; out/AW5_KEYS.txt (mobile/auth tr/de/es missing 12) and out/AW9_LANGUAGE_SCAN.txt (15 flags, 52 fallback rows). Pre-existing at ae43f377; the sign-in branch sits next to the new host_transfer branch.
- R49-3 (proposed P4, observation): Dashboard locale files (touched by S-IO) are not key-complete outside the S-IO namespaces: en lacks 20 and de / es lack 27 venueLayout.* keys that tr has (fallbackLng tr: Turkish copy in the venue layout editor for en / de / es); all S-IO keys are complete. Repro: Web 652e38fb dashboard/src/i18n/locales/*.json; out/AW5_KEYS.txt. Pre-existing at 51a05cc0; not an S-IO surface (AE / S-DE input).
- R49-4 (proposed P4, observation): Document language does not follow the UI language: the Dashboard index.html is fixed lang="tr", so CSS upper-case renders Turkish dotted I in German / Spanish headings ('IHR PERSÖNLİCHER BEREİCH', 'SU ESPACİO PERSONAL', badge 'LİNK ZUR MOBİLE-APP'); the marketing /auth/* layout is lang="en" with the English title 'JoinFolk Account Access' for every locale (screen readers read tr / de / es with an English voice). Repro: out/render/BROWSER_RESULTS.md (AW6, AW2) and out/aw9/DASHBOARD_COPY.json; dashboard/index.html:2, apps/web/app/auth/layout.tsx. Pre-existing.
- R49-5 (proposed P4, observation): The same provider failure gets different classes on the two Web clients: a 500 from the auth server shows 'No connection. Check your internet...' on the Dashboard (auth-js 2.109.0 retries it as AuthRetryableFetchError, 3 requests about 5 s apart) and 'Sign-in failed. Try again.' on the marketing login (auth-js 2.105.4); raw text is never shown on either. Repro: out/render/BROWSER_RESULTS.md (AW3) + out/render/STUB_LOG.txt (raw@r49.test).
- R49-6 (proposed P4, observation): Copy register is mixed on S-IO surfaces: the new German keys use 'du' ('Deine Tickets werden geprüft…', 'Bestätige zuerst deine E-Mail-Adresse') next to existing 'Sie' copy on the same card / page ('Verwalten Sie…', 'Melden Sie sich an… Ihren'); Turkish uses 'Şifre' on the Dashboard login and 'Parola' on the password page. Repro: out/aw9/DASHBOARD_COPY.json (de_workspace, de_login, tr_login, tr_password); out/aw9/MARKETING_COPY.json (de_login).
- R49-7 (proposed P4, observation): The marketing app/page.tsx (the K-014 root router) has no root layout: `next build --webpack` and `next dev --webpack` fail with "page.tsx doesn't have a root layout"; the default Turbopack build passes and exports /index.html. Separately, a recovery-type callback (expired) lands on /auth/reset-password whose error titles are hard-coded English. Repro: out/render/NEXT_BUILD_LOG.txt (Turbopack exit 0), out/render/NEXT_DEV_LOG.txt (webpack root-layout error); apps/web/app/auth/reset-password/page.tsx:361-367. Both pre-existing at 7821282b.
- Next (S track): JF027-S-IO repair pass for review 49: R49-1 (Mobile transfer.transfer_not_ready missing in tr / en / de / es: the M-063 not-ready alert shows the raw key) and R49-2 (Mobile sign-in one language: events:deep_link.sign_in_context in tr / en / de / es; auth.forgot_password.* in tr / de / es and error_message in all four); the Owner rates R49-1..7 (R49-3..7 observations: Dashboard venueLayout keys en / de / es, document lang attribute, 5xx class on the Dashboard, du / Sie and Şifre / Parola register, marketing root layout + English reset-password titles); then a delta independent review of the repair; then Owner acceptance of S-IO (G6 client minimums proposed only on a CLOSED verdict); then S-WT per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-181.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review49-20261014/INDEPENDENT_REVIEW_49.md (SHA-256 B5A7CA5A9C5A9603409FF08DCD7CCE6785B4B935495B7A46DE647EDE72106DA7); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review49-20261014.

# HANDOFF - JF-CLOSE-027 JF027-P1-R3 (migration 182) (2026-10-15)

- Platform fb14f0fa (parent f2cfdb71, one commit): manifest 182.
- #182 20270130120000_buyer_geometry_every_stored_form_anchor_flag_seat_placement_module_freeze_and_shape_path_validation_v1.sql (LF SHA-256 E3B62C18D93AAE272380D4189F40669B13E7E2959027D5B93D755B1D504C3B20).
- R47-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-1): migration 182: the buyer allow-list reads every stored form (geometry, point, frame_def, venue section); a saved-design copy returns its point and frame; the 181 row S_SVD_focal_kind_only_boundary_empty and its contract pin replaced.
- R47-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-2): migration 182: get_event_seat_availability_v5 returns anchored_to_focal on every area.
- R47-3 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-3): migration 182: venue seat placement derived from the row record (row_index, row_offset, row_seat_count, seat_index, numbering_direction, aisle_after); readiness MISSING_FOCAL_ANCHOR is a warning naming focal_object / boundary; P2 input: "complete the plan".
- R47-4 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-4): migration 182: set_event_modules_v1 refuses an Ended Event (ended / cancelled / deleted; EVENT_LAYOUT_FROZEN, reason EVENT_ENDED) for the Owner and a Manager alike; the commerce-mode lock unchanged on an On-sale Event.
- R47-5 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-5): tooling: behaviour row M181_04 runs on the Event where actor 04 holds the assignment (0a) and asserts it; the explicit can_manage_host_content clause stays redundant (can_manage_event_row_v1 delegates to it for Host Events), so mutant m6 stays equivalent (probe recorded).
- R47-6 -> CLOSED_BY_DECISION (D-P1A-LOCK-WINDOWS-3): 178's ~2.1 s window accepted (this run: 1,761 ms under 6 load workers).
- R47-7 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R47-7): migration 182: save_event_area_plan_v1 refuses a shape kind outside the closed enum and path data outside the SVG path grammar (INVALID_EVENT_LAYOUT_AREA, SHAPE_KIND_NOT_ALLOWED / PATH_DATA_INVALID); the builder keeps only enum kinds and grammar paths; client prevention is P2.
- P1 stays REOPENED_BY_INDEPENDENT_REVIEW until review 48 (D-P1-MERGED-REVIEW). P3 Platform migrations are 183 / 184 / 185 (D-P3-RENUMBER-2).
- Open questions: OQ-027-P1R3-1: should venue seat placement also carry canvas coordinates (needs a seat-pitch / row-spacing convention for venue sections), or is the row / slot form the decided position?; OQ-027-P1R3-2: close focal_object.kind to an enum (e.g. stage, pitch, court, screen, field, saved_design, none) and refuse other words at save, as D-R47-7 does for shape kinds?; OQ-027-P1R3-3: confirm the 14-value shape enum (rect and rectangle both kept; no half_circle; P2 must emit only these).
- Next: Independent review 48 of JF027-P1 (174-182; the review-47 repairs in migration 182 at Platform fb14f0fa), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-182.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1-r3-20261014/TASK_RECORD_JF027_P1_R3.md (SHA-256 14D21F4B6B3BEE122B670C3D6D107FACF39C523D09563D16D9494E18AD9FAA9E).

# HANDOFF - JF-CLOSE-027 S-IO-R repair of review 49 (2026-10-15)

- D-R49 recorded (Owner): R49-1 / R49-2 / R49-4 / R49-7 P4 repaired here; R49-3 -> AE P2; R49-5 / R49-6 -> D-track copy foundation (TR "şifre", DE "du", one error vocabulary per client).
- Heads: Web ee2b11fb00251348ea125254e935e12ad26ac327, Mobile 69a51c16a473cfa00f637d7bc5d6631ea7cb9666, Platform 8831de6150619160faa0cdd2c3b8b4aba1633a3d. S-IO -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW.
- Results: step0_bind: 26 checks / 0 fails (Web 652e38fb, Mobile 7e67c669, Platform fb14f0fa tracked clean; manifest 182, #182 E3B62C18...3B20; review 49 report B5A7CA5A / hash file E9D9FD4F, 111 entries 0 mismatches; S-track nodes live == review-49 after-copies; live == p1-r3 after-copies); key_completeness_test_mobile: lib/s-io-locale-completeness.test.mjs 9/9 (fails 5/9 at 7e67c669: auth, events, transfer, venue, R49 keys); aw5_rerun: 151 checks / 0 fails; Dashboard gap identical to 652e38fb reported ROUTED R49-3 (3 lines); venue *_trade empties intentional (empty in English too); aw9_rerun: 1,372 segments, 0 flagged; Mobile fallback rows 4 = transfer:accept_explainer (returnObjects array, present in all locales; scanner artifact, also listed by review 49); dashboard: typecheck 0; node 522/522; vitest 571 passed + 11 skipped (567 + 4 new); build 0; web: typecheck 0; suite 109/109; build 0; mobile: tsc 0; node 612/612 (65 files; 603 + 9 new); expo export android + ios 0; marketing: tests 18/18 (sIoR 6, authCallback 5, safeReturnPath 3, public-identity 4); next build Turbopack 0 and webpack 0; / exports <html lang="tr">; browser: Chrome on the webpack static export: 22/22 loads lang == requested language, copy and title in that language (reset-password, forgot-password, verified, login, download x tr/en/de/es); post_commit: tracked clean x3; 0 .rpc( / functions.invoke( / .from( lines; 0 deleted tests; supabase/ untouched; manifest blob identical
- Next (S track): JF027-S-IO delta independent review of the S-IO-R repair (Web ee2b11fb, Mobile 69a51c16, Platform 8831de61; review-49 R49-1 / R49-2 / R49-4 / R49-7 repaired, R49-3 -> AE P2, R49-5 / R49-6 -> D-track copy foundation per D-R49); then Owner acceptance of S-IO (G6 client minimums proposed only on a CLOSED verdict); then S-WT per D-027S-ORDER. No Platform schema change (manifest 182 untouched). PRODUCTION NOT_APPLIED for migrations 121-182.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-io-r-20261015/TASK_RECORD_S_IO_R.md (SHA-256 11040F26A6341938333F0C0F8B6A4BB58FF72B54203CAD452E9588E6A20F8C6F); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-io-r-20261015.

# HANDOFF - JF-CLOSE-027 independent review 48 of JF027-P1-R3 / P1 174-182 (2026-10-15)

- Verdict: REOPENED (R48-1). STEP 0 / STEP 1 / AX1 / AX3 / AX5 / AX6 passed; AX2 passed for set_event_modules_v1; AX4 failed on R48-1 only. P1-R3 and R47-4 -> REOPENED_BY_INDEPENDENT_REVIEW.
- R48-1 (proposed P4, reopens): clear_event_module_v1 (the second client RPC that writes module settings; Owner only; called by Web dashboard api.ts:697 and Mobile lib/event-modules.v1.ts:127) has no Ended gate and no COMMERCE_MODE_COMMITTED check: the Owner removes ticketSales on an ended / archived / cancelled / deleted Event, and on an On-sale Event with a live ticket. D-R47-4 (module settings join the freeze matrix; commerce-mode change on On-sale follows COMMERCE_MODE_COMMITTED) is enforced in set_event_modules_v1 only. Body unchanged since 166 (md5 dbed30c6... at 181 and 182). Manager is refused NOT_HOST (no wider-than-Owner path). Repro: scripts/r48/r48_ax.sql on a clone of w182: rows AX4_P4b_{ended,archived,cancelled,deleted}_owner_clear_commerce_key_refused_on_ended and AX4_P4b_on_sale_committed_owner_clear_ticketSales_COMMERCE_MODE_COMMITTED fail (modules {ticketSales:true,reservation:false} -> {reservation:false}; live tickets 1). Out: out/ax/r48_ax_on_w182.txt.
- R48-2 (proposed P4, observation): Readiness MISSING_FOCAL_ANCHOR and the buyer projection disagree on degenerate stored forms: a boundary stored as a radius-only circle {shape:circle,r} or as a point {x,y}, and a focal object stored as a frame {w,h}, return a shape to the buyer but are reported missing. A warning only; never blocks. Repro: r48_ax.sql rows AX1b_f3_REPORT_readiness_degenerate_form (missing [boundary]) and AX1b_f4_REPORT_readiness_degenerate_form (missing [focal_object, boundary]); the buyer rows AX1b_f3/f4_buyer_* pass.
- R48-3 (proposed P4, observation): The 182 guard and 028E both pass a state carrying a pre-existing same-name overload public._event_buyer_shape_v1(text) created with Supabase default EXECUTE: 182 applies rc 0 and 028E stays 61 PASS + the 6 local FAILs. v5's typed jsonb calls still resolve to the jsonb builder, so no projection is hijacked; reported for the guard / gate coverage of new client-executable functions (tooling, not P1 behaviour). Repro: scripts/r48/refuse_r48.sh case r48_squatter_builder_overload (out/refusals_r48/REFUSALS.txt); 028E on that clone: out/refusals_r48/SQUATTER_028E_SUMMARY.txt.
- R48-4 (proposed P4, observation): Observation: the SVG grammar admits numbers of any exponent (M1e999999 0 ...), which a client parser reads as Infinity; harmless as a text channel. Also: anon / authenticated keep INSERT / UPDATE / DELETE privileges on public.event_modules (RLS on, only a SELECT policy: a direct write reaches 0 rows; pre-existing). Repro: r48_ax.sql rows AX4_P6_REPORT_huge_exponent_path, AX4_P4_REPORT_client_table_privileges_event_modules, AX4_P4_owner_direct_table_update_on_ended_no_row (rows=0).
- Next: JF027-P1 repair pass for review 48: R48-1 (clear_event_module_v1, the second client RPC that writes module settings (Owner only; Web dashboard api.ts and Mobile event-modules.v1.ts call it), has no Ended gate and no COMMERCE_MODE_COMMITTED check: give it the D-R47-4 freeze and the commerce lock, or route it through set_event_modules_v1, and add rows for it); the Owner rates R48-1..4 (R48-2..4 observations: readiness vs projection on degenerate forms, guard / 028E coverage of a same-name overload, exponent / event_modules table privileges); then a delta independent review of the repair (174-182 with the repair), then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). P3 183-185 (D-P3-RENUMBER-2) carry OQ-027-P1R3-1 / -2 (KNOWN_PENDING_183: the 9 AV1 seat_shape rows, the focal-kind word). PRODUCTION NOT_APPLIED for migrations 121-182.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review48-20261015/INDEPENDENT_REVIEW_48.md (SHA-256 2C0A6F18CF32BD2A2D5F28AE75EEAEB007076BD8BE571A7E23CAC934CA0EE14B); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review48-20261015.

# HANDOFF - JF-CLOSE-027 independent delta review 50 of S-IO-R (2026-10-15)

- Verdict: CLOSED. STEP 0 / STEP 1 / AY1-AY6 pass. S-IO -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- Proposed G6 client minimums: Web ee2b11fb / Mobile 69a51c16 (Owner to accept).
- R50-1 (proposed P4, observation): Marketing /personal and /personal/tickets (signed in) still show English literals on tr / de / es; since S-IO-R the title and html lang are localized, so the page mixes a localized title with English buttons. Route: S-PM (K-015, OQ-027S-IO-5); keep in that packet's scope
- R50-2 (proposed P4, observation): German register still mixed on the repaired auth pages: resetPassword.subtitle 'Geben Sie unten Ihr neues Passwort ein.' sits above the new du copy; login body uses Sie; de login.title is the English 'JoinFolk Login'. Mobile M-004 mixes 'Versuch es' / 'Versuche es'; tr M-063 'Bu transfer' next to the sign-in hint 'işletme devri'.. Route: D-track copy foundation (glossary: DE du, one vocabulary)
- R50-3 (proposed P4, observation): Dashboard: a stored region tag (jf-dashboard-lang = de-AT) resolves the UI to Turkish, not German; html lang follows the UI (tr), so R49-4 holds, but documentLanguageFor('de-AT') = 'de' in the unit test describes a state the app does not reach. Route: observation only (D-track or AE if region tags matter)
- Next (S track): JF027-S-IO Owner acceptance of S-IO (verified by independent delta review 50 at Web ee2b11fb, Mobile 69a51c16, Platform 8831de61; proposed G6 client minimums Web ee2b11fb / Mobile 69a51c16; observations R50-1 (K-015 -> S-PM), R50-2 (-> D-track copy foundation), R50-3 (Dashboard region tag) for the Owner to rate); then S-WT per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-182.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review50-20261015/INDEPENDENT_REVIEW_50.md (SHA-256 59C245EEB3BD8596501E44184627CA8A3BA5B75D8F9904C769CD37A96FDD5A39); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review50-20261015.

# HANDOFF - JF-CLOSE-027 JF027-P1-R4 Owner decisions (2026-10-15)

- Recorded verbatim: D-R48-1, D-R48-2, D-R48-3, D-R48-4, D-OQ027-P1R3-1, D-OQ027-P1R3-2, D-P3-RENUMBER-3.
- R48-1 -> D-R48-1 (Owner-rated P4); repair in P1-R4 (migration 183): one shared module gate used by every module-writing client RPC (set_event_modules_v1, clear_event_module_v1, any other writer): refused on ended / cancelled / deleted, commerce changes follow COMMERCE_MODE_COMMITTED, Owner and active Manager alike; Owner-only RPCs keep their authority.
- R48-2 -> D-R48-2 (Owner-rated P4); repair in P1-R4 (migration 183): readiness treats any shape form the buyer builder accepts as present; MISSING_FOCAL_ANCHOR only when the builder returns nothing.
- R48-3 -> D-R48-3 (Owner-rated tooling); P1-R4 tooling: 028E pins exactly one overload of _event_buyer_shape_v1 and of every builder / helper added since 174; a second overload FAILs.
- R48-4 -> D-R48-4 (Owner-rated P4); repair in P1-R4 (migration 183): path numbers bounded (abs <= 1e6, exponent <= 6 digits, finite); the event_modules client DML grants routed to Packet C (RPC-only ACL alignment, same class as F028D3B-9).
- OQ-027-P1R3-1 -> D-OQ027-P1R3-1; implemented in P1-R4 (migration 183): seat placement returns row / slot and canvas x / y when derivable from the row record (row start / end points + slot index); otherwise the client lays out along the row line.
- OQ-027-P1R3-2 -> D-OQ027-P1R3-2; implemented in P1-R4 (migration 183): focal kind is a closed enum {stage, pitch, screen, court, ring, dance_floor, runway, none}; origin (template / saved_design / venue) is a separate field.
- P3 Platform migrations are 184 (order-body check), 185 (atomic split), 186 (public-button field) (D-P3-RENUMBER-3); 183 is P1-R4. PRODUCTION NOT_APPLIED for migrations 121-182.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-r4-20261015/OWNER_DECISIONS_RECORD_JF027_P1_R4.md (SHA-256 6128058E7EB0E20900CB660CD21DE05BF1664FB7F184E1DFF5D9613B7305B2D4)

# HANDOFF - JF-CLOSE-027 S-IO Owner acceptance (2026-10-15)

- D-S-IO-OWNER-ACCEPTANCE recorded: S-IO (incl. addenda 1-2, S-IO-R) CLOSED_OWNER_ACCEPTED on review 50 CLOSED.
- G6 client minimums: Web ee2b11fb / Mobile 69a51c16. Routes: R50-1 -> S-PM (K-015); R50-2 -> D-track copy glossary (TR "şifre", DE "du", one error vocabulary per client; "transfer" not "devir"; "Versuche"); R50-3 -> S-DB locale resolution (base-language fallback; de-AT -> Turkish UI).
- Launch gates LG-ANDROID-FINGERPRINT, LG-LEGAL-TEXTS-LOADED unchanged. Next (S track): JF027-S-WT implementation (Wallet/Transfers: 13 S0 surfaces M-012, M-013, M-026, M-030, M-039, M-062, W-003, W-004, K-016, G-002, G-007, NEW-K-01, NEW-M-02 + M-063 accept-time states; F-014 (WP-01); CAP-07; OQ-027S-7 cached ticket never masks a server refusal, "last verified" stamp; A-01 Web wallet scope = V1 handoff + app-absent panel; A-05 transfer entry); then an independent review of S-WT. S-IO closed by Owner acceptance (D-S-IO-OWNER-ACCEPTANCE). PRODUCTION NOT_APPLIED for migrations 121-182.

# HANDOFF - JF-CLOSE-027 S-WT Wallet / Transfers (2026-10-15)

- S-IO CLOSED_OWNER_ACCEPTED (D-S-IO-OWNER-ACCEPTANCE; G6 Web ee2b11fb / Mobile 69a51c16).
- S-WT heads: Web 246506147c8749aae8409b973108bdb42b9e4a9d, Mobile 73ef639fdad0b426f389584e0eaea50989494a43, Platform 4c52cb404c9e2686ee3a4ff2ea70074853b0b687. S-WT -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW.
- Results: step0_bind: 27 / 0 (Web ee2b11fb, Mobile 69a51c16, Platform 8831de61 clean; manifest 182 #182 E3B62C18; review 50 59C245EE / 1671903E 109/0 CLOSED; S0 13 S-WT surfaces + F-014 + CAP-07, hash file 15/0; D-027S-OQ-ALL (7) + D-F031-UI; S-track nodes == review-50 after-copies; live == owner-decisions-jf027-p1-r4 after-copies); step1_records: D-S-IO-OWNER-ACCEPTANCE recorded (record 5C0AF4D3, hash file 007DC160): S-IO -> CLOSED_OWNER_ACCEPTED; G6 Web ee2b11fb / Mobile 69a51c16; surface_checklist: 19 rows (13 S-WT surfaces + M-063 + F-014 + CAP-07 + A-04 + A-05): PASS 16 / OQ 3 (M-013, G-007, NEW-M-02); mobile_tests_new: s-wt-wallet-transfers 11/11 (server refusal vs cache W2, expired before Accept W7), s-wt-locale-completeness 7/7; web_tests_new: dashboard sWtWalletScope 2/2; web wallet-handoff 5/5; marketing sWt 3/3; mutations: 12/12 killed (M1a-M1d A-04 / M-026, M2a-M2b M-063 expired-before-Accept, M3a-M3c transfer entry / route claim / claim network, M4 W-004, M5 one language, M6 K-016); files restored byte-identically; suites: Dashboard typecheck 0 / node 522 / vitest 573 + 11 skipped; web typecheck 0 / 114; web + dashboard builds 0; Mobile tsc 0 / node 631 (67 files); expo export android + ios 0; marketing 21/21; next build Turbopack 0 + webpack 0; rpc_surface: client RPC names 253 base == 253 after, identical; one new call site of an RPC already called by M-063 (get_incoming_host_transfer_v1); post_commit: 22 / 0 (Web / Mobile tracked clean; Platform commit apps/web only, supabase/ + manifest blob identical to 8831de61; 0 deleted files; test counts never down); locale: Mobile modules / tickets / transfer: 102 keys x languages added or fixed (incl. placeholder drift seat_pick.cta_buy / cta_gift tr / de / es); 31 inline defaults removed from S-WT screens
- OQ-027S-WT-1: M-013 admits the Event creator only (Host Managers not admitted) and has no in-app entry: who should see the Event ticket list?
- OQ-027S-WT-2: my-gifts (M-039) has no inbound entry (deep link only): Packet A3 orphan list (D-027S-OQ-ALL (10)) or an entry from the wallet gifts tab?
- OQ-027S-WT-3: G-007: D07 provider / fee / refund policy and a real provider sandbox proof (JF-CLOSE-015).
- OQ-027S-WT-4: NEW-M-02: a signed-out payment return reads "unknown" + refresh; no typed sign-in intent for an order return.
- OQ-027S-WT-5: W-004 /v/:token has no backend: keep the honest handoff or retire the route (A3)?
- OQ-027S-WT-6: The offline ticket cache stores codes in AsyncStorage in plain text: security look with JF-CLOSE-028.
- OQ-027S-WT-7: No maximum age for an offline "last verified" copy (D-027S-OQ-ALL (7) requires the stamp only).
- Next (S track): JF027-S-WT independent review (Web 24650614, Mobile 73ef639f, Platform 4c52cb40 apps/web only; 13 S-WT surfaces + M-063 accept-time states, F-014, CAP-07; A-04 / OQ-027S-7 server refusal vs cache, M-063 expired before Accept, A-05 switch account; OQ-027S-WT-1..7 for the Owner); then Owner acceptance of S-WT; then the next S packet per D-027S-ORDER. S-IO CLOSED_OWNER_ACCEPTED (D-S-IO-OWNER-ACCEPTANCE). PRODUCTION NOT_APPLIED for migrations 121-182.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-wt-20261015/TASK_RECORD_S_WT.md (SHA-256 50EB2692EC40BFD5B37A2A9AF5A90C36A7BEE9C49DC473042A64061F14F767C3); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-wt-20261015.

# HANDOFF - JF-CLOSE-027 independent review 52 of S-WT (2026-10-15)

- Verdict: REOPENED on R52-1, R52-2. STEP 0 / STEP 1 / AZ2 / AZ4 / AZ6 / AZ7 / AZ8 pass; AZ1 / AZ3 / AZ5 fail on one answer class each. S-WT -> REOPENED_BY_INDEPENDENT_REVIEW.
- R52-1 (proposed P2, REOPENS): A signed-out gift recipient is told the code is invalid and gets no sign-in: the new gift_claim intent is unreachable from the claim screen. Route: S-WT repair (client only): decide signed-out from the session (getSession() null) or from the anon 401/42501 answer before the preview, then show 'Sign in to claim' with giftClaimSignInHref; add a test with the real anon answer.
- R52-2 (proposed P2, REOPENS): A server outage is treated as a refusal: the valid cached ticket is deleted and 'can't be shown' replaces the last verified copy; the claim screen says 'invalid code'. Route: S-WT repair (client only): pass status / code from the wrappers into classifyReadFailure (or classify PGRST00x, 5xx and gateway bodies as transport); keep refusal for 4xx answers; add the six answers to W1/W2. Interacts with OQ-WT-7 (offline max age 24 h, S-PM).
- R52-3 (proposed P4, observation): Transfer status mapping: 'approved' is not a host_identity_transfers status; 'pending_recipient_resolution' shows 'closed'. Route: S-WT repair (with R52-1/-2) or S-PM.
- R52-4 (proposed P4, observation): Register mix on the de/es tickets card: formal header (Ihre / Verwalten Sie; Sus / Gestione) next to the new informal scope and app-absent lines (du; tú). Route: D-track copy foundation (with R50-2).
- R52-5 (proposed P4, observation): /v/ without a token falls through to the public home page, which is Turkish in every language; the localized 'missing token' state is unreachable by URL. Route: OQ-WT-5 (/v/:token retired in P4) / public home copy (outside S-WT).
- R52-6 (proposed P4, observation): Record and ledger say the checklist has '19 rows: PASS 16, OQ 3'; the CSV has 18 data rows, PASS 15 / OQ 3 (the header line was counted). Route: Correct with the S-WT repair record.
- R52-7 (proposed P4, observation): Pre-existing: ended / checked-in receipt mode still draws the QR under an overlay; the claim screen logs the claim token under __DEV__; M-063 keeps an English inline default for transfer_not_ready (key present x4, never shown). Route: S-PM / D-track.
- Next (S track): JF027-S-WT repair of review 52 (R52-1: signed-out gift claim decided from the session / anon 401-42501 answer, not AUTH_REQUIRED; R52-2: server-unavailable answers (5xx, PGRST00x, gateway) classified as transport so the last verified copy is kept, wrappers pass status / code; client only; R52-3..7 observations for the Owner), then an independent delta review; then Owner acceptance of S-WT. Bound at Web 24650614 / Mobile 73ef639f / Platform 4c52cb40. PRODUCTION NOT_APPLIED for migrations 121-182.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review52-20261015/INDEPENDENT_REVIEW_52.md (SHA-256 1F7946AA573C7A76E7DCDD2C467ABBA69348A61B9751F2A6D1456555C3D46EE8); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review52-20261015.

# HANDOFF - JF-CLOSE-027 S-WT-R repair of review 52 (2026-10-15)

- S-WT -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW at Web cabcc40a / Mobile 72a2dc81 / Platform 4c52cb40 (unchanged). Client only; RPC surface 253.
- review52_az1_harness_unchanged: 14 / 15: all six outage cells now transport + cache kept; the one failure is P0's pin of the defect ("wrapper hands only error.message")
- review52_component_harness_unchanged: 156 renders, 0 render errors; checker 157 ok / 4: the 12 R52-1 / R52-2 fails pass; remaining 4 = T-pending-resolution pinned to the old "closed" text (R52-3 changed it to "not ready" by design)
- class_matrix_component: 46 cells x tr/en/de/es = 184 renders, 0 mismatches (AUTH 24, REFUSED 20, UNAVAILABLE 92, ROW 40, my-gifts 4, gift-send 4)
- class_matrix_node: real supabase-js vs stub PostgREST: 25 answers + offline + client timeout, expected class per cell, 0 mismatches
- mutations: 13 / 13 caught (clean mirror passes before and after)
- suites: Dashboard typecheck 0 / node 522 / vitest 573 + 11 skipped / build 0; web typecheck 0 / 115 / build 0; Mobile tsc 0 / node 639 (68 files) / expo export android + ios 0
- rpc_surface: 253 == 253 (base = S-WT heads)
- OQ-027S-WT-R-1: 32 Mobile lib wrappers still message-only (out/MESSAGE_ONLY_WRAPPERS.txt); none decides a state on an S-IO / S-WT screen; convert under D-CLIENT-ERROR-CLASS (S-PM)
- OQ-027S-WT-R-2: wallet reservations section on M-026 (reservations.v1 / my-reservations.unified / venue-cancel): class-neutral today (failure keeps visible items); convert with reservations (S-PM)
- OQ-027S-WT-R-3: getOrderStatus (NEW-M-02, PendingPaymentPanel): client string codes, consumers class-neutral ("unknown, retry"); convert with commerce (S-PM)
- OQ-027S-WT-R-4: professional-applications.v1 (S-IO M-053 / M-054) throws PostgrestError without HTTP status; consumers class-neutral (load error + retry) (S-PM)
- OQ-027S-WT-R-5: Dashboard / public web direct supabase.rpc reads (G-002 tickets card, hub): no class distinction, presence-only, no cache (S-PM)
- OQ-027S-WT-R-6: social screens (groups, friends, following, HostEventControlCard) keep friends.v1 .message as display state (S-PM)
- OQ-027S-WT-R-7: Owner / A-04: a 500 without a connection / timeout SQLSTATE (e.g. XX000) is REFUSED and drops the cached ticket; should a generic 5xx be UNAVAILABLE?
- OQ-027S-WT-R-8: no client request timeout in the app (a hung server keeps loading); AbortSignal timeout policy -> UNAVAILABLE (S-PM)
- OQ-027S-WT-R-9: D-track copy: the stamp says "Offline - last verified" also for a server outage; consider "Server unavailable - last verified"
- Next (S track): JF027-S-WT-R independent delta review of the review-52 repair (Web cabcc40a / Mobile 72a2dc81 / Platform 4c52cb40 unchanged): D-CLIENT-ERROR-CLASS structured errors and the AUTH_REQUIRED / REFUSED / UNAVAILABLE classifier (R52-1, R52-2), R52-3 transfer mapping, R52-5 /v and /claim without a token, R52-6 record correction; then Owner acceptance of S-WT. PRODUCTION NOT_APPLIED for migrations 121-182.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-wt-r-20261015/TASK_RECORD_S_WT_R.md (SHA-256 F239E142A74C5F723BE8BE0051F09B1192FA9A3A74EB7858273EBEC69D61BF91); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-wt-r-20261015.

# HANDOFF - JF-CLOSE-027 S-WT-R addendum D-R52-OQ7 (2026-10-15)

- S-WT stays REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW; heads Web cabcc40a / Mobile fe3389ab / Platform 4c52cb40.
- class_matrix_component: 54 cells x tr/en/de/es = 216 renders, 0 mismatches (UNAVAILABLE 124 incl. 500 XX000 / 500 HTML / 501 / 505 on claim + ticket)
- class_matrix_node: 19 / 19 (500 XX000, 500 P0001, 500 HTML, 501, 505 cells + 500-599 sweep UNAVAILABLE, 4xx REFUSED)
- mutations: 14 / 14 caught (M4b: 5xx rule reverted)
- suites: Mobile tsc 0 / node 639 / expo export 0; web 115 / build 0; Dashboard typecheck 0 / node 522 / vitest 573 + 11 skipped / build 0
- rpc_surface: 253 == 253
- OQ-027S-WT-R-1 -> S-PM list
- OQ-027S-WT-R-2 -> S-PM list
- OQ-027S-WT-R-3 -> S-PM list
- OQ-027S-WT-R-4 -> S-PM list
- OQ-027S-WT-R-5 -> S-PM list
- OQ-027S-WT-R-6 -> S-PM list
- OQ-027S-WT-R-7 -> CLOSED by D-R52-OQ7 (implemented at Mobile fe3389ab)
- OQ-027S-WT-R-8 -> S-PM list (D-TIMEOUT-POLICY: reads 15 s, writes 30 s, timeout = UNAVAILABLE)
- OQ-027S-WT-R-9 -> D glossary
- Next (S track): JF027-S-WT-R independent delta review of the review-52 repair (Web cabcc40a / Mobile fe3389ab / Platform 4c52cb40 unchanged): D-CLIENT-ERROR-CLASS structured errors and the AUTH_REQUIRED / REFUSED / UNAVAILABLE classifier incl. D-R52-OQ7 (every 5xx UNAVAILABLE) (R52-1, R52-2), R52-3, R52-5, R52-6; then Owner acceptance of S-WT. PRODUCTION NOT_APPLIED for migrations 121-182.

# HANDOFF - JF-CLOSE-027 JF027-P1-R4 (migration 183) (2026-10-15)

- Platform 8e48299e (parent 4c52cb40, one commit): manifest 183.
- #183 20270131120000_one_module_gate_readiness_follows_the_buyer_builder_bounded_path_numbers_seat_canvas_position_and_focal_kind_enum_v1.sql (LF SHA-256 CF6AB41C281E60A1C0DB6D9C8E5DB4383233BEBEA04602CAFE99CC1E010018C7).
- R48-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R48-1): migration 183: one module gate (_event_modules_write_gate_v1) used by set_event_modules_v1 and clear_event_module_v1 (the only writers of event_modules): refused on ended / cancelled / deleted (EVENT_LAYOUT_FROZEN, EVENT_ENDED); a commerce-mode change follows COMMERCE_MODE_COMMITTED; Owner and active Manager alike; the Owner-only clear keeps its authority; review 48 AX4_P4b_* 5/5 refused.
- R48-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R48-2): migration 183: readiness MISSING_FOCAL_ANCHOR only when _event_buyer_shape_v1 returns nothing (radius-only / point boundary and frame-as-focal present).
- R48-3 -> REPAIR_IMPLEMENTED (D-R48-3): tooling: 028E row state:183 one overload per P1 function name (43 names of 174-183); the 183 guard also pins the overload count of every pinned name; [p1r4] second-overload plants caught.
- R48-4 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R48-4): migration 183: path numbers finite, abs <= 1e6, exponent <= 6 digits (_event_path_numbers_ok_v1, greedy tokens; builder and save); the event_modules client DML grants routed to Packet C (unchanged).
- OQ-027-P1R3-1 -> IMPLEMENTED (D-OQ027-P1R3-1): migration 183: a seat whose row record carries its row line returns canvas x / y (slot centre); otherwise row / slot; review-47 seat_shape rows derivable 0 of 9 (venue_layout_rows has no row-line columns; OQ-027-P1R4-1).
- OQ-027-P1R3-2 -> IMPLEMENTED (D-OQ027-P1R3-2): migration 183: focal kind closed enum {stage, pitch, screen, court, ring, dance_floor, runway, none}; origin (template / saved_design / venue) a separate field; stored values normalised.
- P1 stays REOPENED_BY_INDEPENDENT_REVIEW until review 51 (D-P1-MERGED-REVIEW). P3 Platform migrations are 184 / 185 / 186 (D-P3-RENUMBER-3).
- Open questions: OQ-027-P1R4-1: venue seat canvas position needs a row line the venue row does not store - add start / end columns to venue_layout_rows (and copy them), or derive the line from the section geometry (x, y, rotation, shape_params, block_params, row order)?; OQ-027-P1R4-2: confirm the venue word 'field' -> focal kind 'pitch' when copying a design, and the absent = off reading of the commerce mode in the module gate.
- Next: Independent review 51 of JF027-P1 (174-183; the review-48 repairs in migration 183 at Platform 8e48299e), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-183.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1-r4-20261015/TASK_RECORD_JF027_P1_R4.md (SHA-256 CF56E0B3DBA5C06D5F412B0747AA26776D071FE5EEA2A705B2E7742226F8D226).

# HANDOFF - JF-CLOSE-027 independent delta review 53 of S-WT-R (2026-10-15)

- Verdict: CLOSED. STEP 0 / STEP 1 (68 / 0), BA1 (14/15, P0 defect pin only), BA2 (157/4 unchanged -> 161/0 with the R52-3 expectation), BA3 (272 renders / 0; node 6/6, sweep 96,192 / 0), BA4 (28/0), BA5 (12/12), BA6 green. S-WT -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- Platform bound by clone at 4c52cb40: migration 183 (8e48299e) landed during the review.
- R53-1 (proposed P4, observation): A business code raised with a 5xx-mapped SQLSTATE (P0002 -> HTTP 500) is UNAVAILABLE under D-R52-OQ7; no S-WT RPC does this, but S-PM wrappers will meet it. Route: S-PM (with OQ-027S-WT-R-1 / -2 / -4 conversions): raise those codes with P0001 / PTxxx, or an Owner ruling on a parsed business code under a 5xx
- R53-2 (proposed P4, observation): lib/s-wt-r-error-class.test.mjs E3a is line-ending sensitive: it slices wrapper bodies to "\n}\n", so a CRLF checkout of fe3389ab fails it falsely (638 / 639). Route: S-PM (normalize \r\n in the test's code() helper at the next touch)
- R53-3 (proposed P4, observation): Action alerts for UNAVAILABLE use common:error.network_unavailable ('Connection unavailable. Check your connection') also when the server answered 5xx. Route: D glossary, together with OQ-027S-WT-R-9 ('Offline - last verified' stamp on a server outage)
- R53-4 (proposed info, observation): Timeout coverage: server-side timeouts (408, 504 HTML, 504 PGRST003, 500 57014) and a client AbortSignal (node) are UNAVAILABLE; a hung server with no client timeout keeps the screen loading (never 'invalid code'). Route: already routed: D-TIMEOUT-POLICY / OQ-027S-WT-R-8 -> S-PM; no new item
- Proposed G6: Web cabcc40a / Mobile fe3389ab (proposal only).
- Next (S track): JF027-S-WT Owner acceptance of S-WT (incl. S-WT-R and the D-R52-OQ7 addendum; verified by independent delta review 53 at Web cabcc40a, Mobile fe3389ab, Platform 4c52cb40; proposed G6 client minimums Web cabcc40a / Mobile fe3389ab; observations R53-1 (5xx-mapped business SQLSTATE -> S-PM), R53-2 (E3a CRLF sensitivity -> S-PM), R53-3 (outage alert copy -> D glossary with OQ-027S-WT-R-9), R53-4 (timeouts, already D-TIMEOUT-POLICY -> S-PM) for the Owner to rate); then the next S packet per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-183.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review53-20261015/INDEPENDENT_REVIEW_53.md (SHA-256 84BF06B38ABE83D7C7D5DC97612D5D8B83E970A4E82EE018008FB183E4FD2400); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review53-20261015.

# HANDOFF - JF-CLOSE-027 S-WT Owner acceptance (2026-10-15)

- D-S-WT-OWNER-ACCEPTANCE recorded: S-WT (incl. S-WT-R, 5xx addendum) CLOSED_OWNER_ACCEPTED on review 53 CLOSED. D-R53-1 and D-S-PM-SCOPE recorded.
- G6 client minimums: Web cabcc40a / Mobile fe3389ab. Routes: R53-1 -> S-PM (D-R53-1: business-code catalogue; catalogued code on a 5xx = REFUSED); R53-2 -> S-PM; R53-3 -> D glossary ("server unavailable" vs "check your connection" by class); R53-4 -> S-PM (D-TIMEOUT-POLICY, already routed).
- Launch gates LG-ANDROID-FINGERPRINT, LG-LEGAL-TEXTS-LOADED unchanged. Next (S track): JF027-S-PM implementation (Personal-Mobile; D-S-PM-SCOPE: the 27 S0 surfaces M-007, M-007/PERSONAL, M-009, M-010, M-010/PARTICIPATE, M-019, M-021, M-022, M-024, M-027, M-028, M-029, M-052, M-058, M-061, O-014, O-015, O-015/CONTRIBUTOR, O-018, O-019, O-022, O-023, O-025, O-025/READONLY, O-025/VOTER, NEW-M-01, NEW-M-05; F-008 / F-009 residuals, F-013, F-021; CAP-03..15, 18, 25; routed IO-4, IO-7, K-015/R50-1, WT-2, WT-4, WT-6, WT-7, WT OQ-1, WT OQ-3, OQ-5/-6, OQ-8 / D-TIMEOUT-POLICY, R53-1 (D-R53-1), R53-2; one Mobile native build (IO-7), build number recorded, not published); then an independent review of S-PM. S-WT closed by Owner acceptance (D-S-WT-OWNER-ACCEPTANCE). PRODUCTION NOT_APPLIED for migrations 121-183.

# HANDOFF - JF-CLOSE-027 independent review 51 of JF027-P1-R4 / P1 174-183 (2026-10-15)

- Verdict: REOPENED (R51-1). STEP 0 / STEP 1 / BB1-BB5 / BB7 / BB8 passed; BB6 failed on the maximum-length path timing plant (R51-1). P1-R4 and R48-4 -> REOPENED_BY_INDEPENDENT_REVIEW.
- R51-1 (proposed P3, reopens): The D-R48-4 number bound costs about 40 microseconds per path number on every read. _event_path_numbers_ok_v1 makes the buyer shape builder roughly 300 times slower on a grammar-valid 20,000-character path (about 0.5 ms at 182, 110-170 ms at 183). The plan save accepts such paths. A buyer read of an Event with 20 such areas takes 3.8 s at 183 against 58 ms at 182. With 48 such areas it takes 8.2 s, which is above the 8 s statement_timeout for authenticated callers. So one Manager or Owner can make the buyer projection of their Event time out for every buyer, and each call burns seconds of shared database CPU. Repro: scripts/r51/timing_r51.sql (mk_timing_r51.py adds the 182 builder as pg_temp.shape182) on a 183 database: builder182 0.46-0.53 ms vs builder183 108-170 ms per call on 'M0 0' + 3,999 x ' L1 1' and similar; helper alone up to 337 ms. scripts/r51/timing_v5_r51.sql (fixture + timing_v5_body.sql): 20 standing areas with that path, Manager save 13 ms (182) vs 4,638 ms (183); buyer v5 58 ms (182) vs 3,806 ms (183) per call (out/TIMING_V5_R51_on_182.txt, out/TIMING_V5_R51_on_183.txt). scripts/r51/timing_v5_timeout_r51.sql: 48 areas saved in 4 batches of 12 (about 2 s each, inside the timeout); buyer v5 8,240 ms; authenticated statement_timeout = 8s (out/TIMING_V5_TIMEOUT_R51.txt).
- R51-2 (proposed P4, observation): The 'one event_modules writer set' (D-R48-1) is asserted only by a textual, public-schema check, and only at apply time (the 183 post-image). Repro: scripts/r51/refuse_r51.sh (out/refusals_r51/REFUSALS_R51.txt: evasion_quoted_identifier / evasion_spaced_qualifier / evasion_other_schema / evasion_owner_view_granted REPORT_APPLIED); scripts/r51/overload_028e_r51.sh last line (out/overload_028e/OVERLOAD_028E.txt: direct writer after 183, 0 new FAIL rows); r51_bb BB1_cat_* rows.
- R51-3 (proposed P4, observation): One case in the 183 data step gets an informational origin from the stored kind word, not from the plan. Repro: scripts/r51/focal_r51.sh with focal_world_r51_body.sql: Event f7 (template plan, stored {kind:'saved_design', point:{kind:'ring'}}) -> {kind:'ring', origin:'saved_design'} (run 2, out/focal_r51_run1_discarded; expectation corrected in the counted run 3, out/focal_r51).
- Next: JF027-P1 repair pass for review 51: R51-1 (the D-R48-4 number bound in _event_path_numbers_ok_v1 runs per number on every buyer read: a grammar-valid 20,000-character path costs 110-170 ms per builder call at 183 against 0.5 ms at 182; 20 such areas make get_event_seat_availability_v5 3.8 s and 48 exceed the 8 s authenticated statement_timeout; keep the bound and the 182 cost, e.g. decide it once at save or pre-check textually and run the exact check only near 1e6, and add a timing row); the Owner rates R51-1..3 (R51-2 / -3 observations: the event_modules writer set asserted only textually at apply time - route to tooling / Packet C; the data-step origin for a stored kind word saved_design); then a delta independent review of the repair (174-183 with the repair), then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). P3 184-186 (D-P3-RENUMBER-3) carries OQ-027-P1R4-1 (the 9 AV1 seat_shape rows KNOWN_PENDING_184). PRODUCTION NOT_APPLIED for migrations 121-183.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review51-20261015/INDEPENDENT_REVIEW_51.md (SHA-256 2745FEE1E5BC0151594C2A6943EAA164053756D30DB460663F8B45CA8E4DD581); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review51-20261015.

# HANDOFF - JF-CLOSE-027 JF027-P1-R5 Owner decisions (2026-10-15)

- Recorded verbatim: D-R51-1, D-R51-2, D-R51-3, D-P3-RENUMBER-4.
- R51-1 -> D-R51-1 (Owner-rated P3); repair in P1-R5 (migration 184): geometry validation (shape enum, path grammar, number bounds, 20,000-char path cap, new 200,000-char per-plan total) runs only on write paths (plan save, legacy upsert, venue copy, saved-design copy, resnapshot); plans carry geometry_validated_at_rev; the buyer builder and readiness never re-validate a stamped plan; the 184 data step validates every existing plan once, stamps it, drops any offending path (readiness INVALID_GEOMETRY warning) and never fails the migration; performance budget in the contract test (buyer read <= 150 ms, Manager save <= 500 ms on the review-51 48-area plant).
- R51-2 -> D-R51-2 (Owner-rated P4); routed to Packet C (catalog-dependency writer detection).
- R51-3 -> D-R51-3 (Owner-rated P4); fixed in the 184 data step (origin label from the stored origin, not from the free word).
- P3 Platform migrations are 185 (order-body check), 186 (atomic split), 187 (public-button field) (D-P3-RENUMBER-4); 184 is P1-R5. PRODUCTION NOT_APPLIED for migrations 121-183.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-r5-20261015/OWNER_DECISIONS_RECORD_JF027_P1_R5.md (SHA-256 FD74BE29E6E3D23996FDBC6F839BC20CB9AE8D7532F1836B86F2DCBAA48F17DE)

# HANDOFF - JF-CLOSE-027 S-PM implemented (2026-10-15)

- JF027-S-PM -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Mobile a4ed42aa, Platform 23a8e421 (apps/web only), Web cabcc40a unchanged. Checklist PASS 55 / OQ 3. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-20261015/TASK_RECORD_S_PM.md (SHA-256 A35F126B34B128A8EB69CEEFD3B5B1843F240888331ED121E3028F74C0012F49).
- Native build: Android release APK from clean archive a4ed42aa (prebuild + assembleRelease arm64-v8a, JDK 17): BUILD SUCCESSFUL; versionCode 1 / versionName 1.0.0 (prebuild default); iOS buildNumber 24 unchanged; debug-signed, not installed, not published; APK SHA-256 2AE812F07B346CD00705BC63C823CB28475178AC4270E07C3CCCB351C33675F3; out/native-build/
- OQs: OQ-027S-PM-1 Claim links: Mobile builds them on app.join-folk.com/claim, but that origin serves no /claim route and no assetlinks. Which origin serves claim links? (IO-7 removed the unverifiable /claim/ Android filter.) OQ-027S-PM-2 Event ticket list for Managers: get_event_tickets_v2 answers the current Owner only (_event_owner_user_v1). Mobile offers it to the Owner; a Manager read is a Platform change (WT OQ-1 residual). OQ-027S-PM-3 Storage object uploads / downloads keep no client timeout (D-TIMEOUT-POLICY covers RPC reads 15 s / writes 30 s). Set a transfer limit? OQ-027S-PM-4 Screens outside S-PM still show provider message text: profile-complete, area-select, seat-picker, content-edit, linked-venue unlink, reset-password, host-panel, BusinessRootCard, HostTransfer loadError, CreateEvent template. Route to their packets? OQ-027S-PM-5 Platform raises some business refusals as free text without a code (draft-status, Pro visibility); Mobile maps two by exact text (legacyFreeTextCode). Platform should raise codes (report, no migration here). OQ-027S-PM-6 F-013 / F-021 (Dashboard Personal Hub hierarchy): S0 names a usability observation as the proof; not run, IA unchanged. Owner: run the observation or decide the order. OQ-027S-PM-7 Android versionCode: app.json has none (eas appVersionSource remote, autoIncrement on production). The local build carries the prebuild default; EAS assigns the store number.
- Next (S track): JF027-S-PM independent review (Mobile a4ed42aa, Platform 23a8e421 apps/web, Web cabcc40a unchanged; checklist PASS 55 / OQ 3; OQ-027S-PM-1..7); then Owner acceptance of S-PM. PRODUCTION NOT_APPLIED for migrations 121-183.

# HANDOFF - JF-CLOSE-027 independent review 54 of S-PM (2026-10-15)

- Verdict: REOPENED on R54-1. STEP 0/1 65/0; BC1 380/380 + timeouts 19/19; BC2-BC6 pass; BC7 FAIL; BC8 green. S-PM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R54-1 (proposed P3, reopens): One language (BC7) not met on S-PM surfaces marked one_language YES / PASS: de/es show English, en/de/es show Turkish. Route: S-PM repair (locale values + a completeness test that covers template keys, defaultValue-only keys and English-identical values), then delta review
- R54-2 (proposed P3): Marketing /personal and /personal/tickets loop forever when the auth server refuses a stored, unexpired token (401). Route: S-PM repair (sign out locally before the login redirect) or S-IO
- R54-3 (proposed P4): IO-4 edge: an auth 429 on the launch refresh signs the user out. Route: Owner / S-PM: accept or keep a local copy across a non-refusal 4xx
- R54-4 (proposed P4): Class-neutral wrappers outside the 32 remain (status dropped). Route: S-PM repair list or the owning packets
- R54-5 (proposed P4): Error copy is class-neutral on most rendered S-PM surfaces; signed_out view has no return intent. Route: D glossary / S-PM
- R54-6 (proposed P4): Timeout rule by RPC name: a write gets the 15 s read limit. Route: S-PM
- R54-7 (proposed P4): Keystore cache: chunks above 2048 bytes; explicit sign-out keeps the copy. Route: S-PM
- R54-8 (proposed P4): Evidence / comment hygiene. Route: S-PM
- Next (S track): JF027-S-PM repair of review 54 R54-1 (one language on S-PM surfaces: M-052 de/es notification templates, M-010 rating prompt, social attribution notice, M-007 BusinessRootCard, O-023 memory comments load error; plus a completeness test covering template / defaultValue-only / English-identical values), with R54-2..8 observations for the Owner to rate / route; then an independent delta review. Bound heads at review 54: Mobile a4ed42aa, Platform 23a8e421 (apps/web), Web cabcc40a. PRODUCTION NOT_APPLIED for migrations 121-183.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review54-20261015/INDEPENDENT_REVIEW_54.md (SHA-256 7E0A721D1D605219B892A9397857EFF7A67C2FBFCCB13E891A0F365D1F3E09BB); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review54-20261015.

# HANDOFF - JF-CLOSE-027 S-PM-R, repair of review 54 (2026-10-15)

- Heads: Mobile a4ed42aa -> 5dfe93b9, Platform 23a8e421 -> f8eca178 (apps/web only), Web cabcc40a unchanged. S-PM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW.
- Owner: D-R54 (R54-1/-2 P3, R54-3..8 P4 repaired client-side), D-LANG-TEST (whole-client completeness test).
- Proofs: language test green and failing on a4ed42aa; Chrome 104 renders 0 problems; loop probe 2 navigations; mutations 15/15 caught; Mobile node 703/703, tsc 0, export 0; marketing 29/29, tsc 0, both builds 0; RPC surface unchanged.
- OQ-027S-PM-R-1..5 in the record. Next (S track): Independent delta review of JF027-S-PM-R (repair of review 54 R54-1..8) at Mobile 5dfe93b9 / Platform f8eca178 (apps/web) / Web cabcc40a: D-LANG-TEST test (lib/client-language-completeness.test.mjs + locale-key-families.json + locale-loanword-allowlist.json), /personal loop guard, 429 retry, RpcFailure, classified copy + screen_return, rpc-access.ts, byte chunks + sign-out clear, ticket-list Owner rule; OQ-027S-PM-R-1..5. PRODUCTION NOT_APPLIED for migrations 121-183.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r-20261015/TASK_RECORD_S_PM_R.md (SHA-256 CE631EA910104CD8F69F2DDEBA460D69D933923101F95797431F25D41FE97097); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r-20261015.

# HANDOFF - JF-CLOSE-027 JF027-P1-R5 (migration 184) (2026-10-15)

- Platform 78bf412a (parent f8eca178, one commit): manifest 184.
- #184 20270201120000_geometry_validated_on_write_paths_only_plan_stamp_and_no_revalidation_on_the_buyer_read_v1.sql (LF SHA-256 C40BE3418F0A1125C489391B0CD41E8F5151ACA285B33E291E9B4675DB025A98).
- R51-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R51-1): migration 184: geometry validated only on the write paths (the geometry guard stores every written geometry validated; save / template and saved-design copy / venue copy / resnapshot / product mapping end in the plan stamp: the whole plan validated, the 200,000-character per-plan path total, geometry_validated_at_rev and the geometry fingerprint in the private event_plan_geometry_stamps_v1); the buyer builder never validates; v5 and readiness take a stamped plan as stored; the data step validates and stamps every existing plan (offending paths dropped, readiness INVALID_GEOMETRY; never fails); performance budget in the timing test (buyer read <= 150 ms, Manager save <= 500 ms on the review-51 plant).
- R51-2 -> ROUTED (D-R51-2): routed to Packet C (catalog-dependency writer detection); nothing in 184.
- R51-3 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R51-3): migration 184 data step: a focal origin saved_design on a plan that is not a saved-design copy takes the plan origin (template / venue); review 51 f7 -> template.
- P1 stays REOPENED_BY_INDEPENDENT_REVIEW until review 55 (D-P1-MERGED-REVIEW). P3 Platform migrations are 185 / 186 / 187 (D-P3-RENUMBER-4).
- Open questions: OQ-027-P1R5-1: D-R51-1 names a 'legacy upsert' write path; no legacy RPC writes plan geometry in the 183 catalog (the legacy product upsert writes keys only), and the geometry guard validates any writer: confirm the reading.; OQ-027-P1R5-2: INVALID_GEOMETRY lives while the element keeps its dropped geometry and is listed only in the reserved-seating plan checks (as MISSING_FOCAL_ANCHOR): confirm lifetime and placement.; OQ-027-P1R5-3: the stamp lives in the private event_plan_geometry_stamps_v1 (with a geometry fingerprint) rather than a plan-table column: confirm.; OQ-027-P1R5-4: the budget is the median of 5 runs inside one transaction on the local stack (PostgreSQL 17.6 container); the reviewer-stack run is review 55's.
- Next: Independent review 55 of JF027-P1 (174-184; the review-51 repairs in migration 184 at Platform 78bf412a; run the 184 timing test on the reviewer stack), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-184.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1-r5-20261015/TASK_RECORD_JF027_P1_R5.md (SHA-256 5883D7EECF1E37A9269383BC7EAEC121D28BC124DF3D5A720078A77420CF747B).

# HANDOFF - JF-CLOSE-027 independent review 56 of S-PM-R (2026-10-15)

- Verdict: REPAIR_REQUIRED. R54-1..7 PASS (own re-runs); R54-8 FAIL (partial). Regression green: Mobile tsc 0 / node 703/703 / export android+ios 0; apps/web 29/29, tsc 0, webpack + turbopack 0; RPC surface 0 added / 0 removed; renders 104 / 0 problems. S-PM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R56-1 (proposed P4, blocks CLOSED): R54-8 owner gate repaired at the entry only: the M-013 screen still admits by the old rule. Route: S-PM-R2: use isEventTicketListOwner (or the same predicate) on the M-013 screen; add the 8-cell matrix as a test
- R56-2 (proposed P3): RPC classification and OQ-027S-PM-R-1 bound to the inactive schema source; the 9 'undefined legacy' RPCs are defined and granted. Route: Owner re-ruling of D-OQ027S-PM-R-1 (OQ-R56-1); S-PM-R2: correct the 9 comments in lib/rpc-access.ts and bind the classifier to Baseline V3 + post-cutover migrations
- R56-3 (proposed P4): A persistent 429 on refresh costs 16 requests and ~29.6 s per getSession, not ~7 s. Route: Owner note on D-OQ027S-PM-R-5; optional: fewer wrapper retries, or let the wrapper's 503 carry Retry-After
- R56-4 (proposed P4): 17 status-dropping throws remain outside the R54-4 list. Route: owning packets (not S-PM scope)
- R56-5 (proposed P4): 8 loanword allow-list entries share one generic reason. Route: Owner spot-check at S-PM acceptance (D-OQ027S-PM-R-2)
- Recorded (Owner): D-REVIEW-CLEAN-DIR, D-OQ027S-PM-R-1, D-OQ027S-PM-R-2, D-OQ027S-PM-R-3, D-OQ027S-PM-R-4, D-OQ027S-PM-R-5.
- Open questions: OQ-R56-1 (D-OQ027S-PM-R-1 premise: the 9 RPCs are defined), OQ-R56-2 (429 cost 16 requests / ~29.6 s), OQ-R56-3 (brief repo paths; read-named writer count).
- Next (S track): JF027-S-PM-R2: repair of review 56 R56-1 (M-013 screen app/(tabs)/event/[id]/tickets.tsx admits by _event_owner_user_v1, the same predicate as isEventTicketListOwner; 8-cell shape x viewer test) and the R56-2 comments in lib/rpc-access.ts (the 9 names are defined in Baseline V3), after the Owner re-rules D-OQ027S-PM-R-1 (OQ-R56-1); then an independent delta review. Bound heads at review 56: Mobile 5dfe93b9, Platform f8eca178 (apps/web; Platform HEAD is now 78bf412a from the P track, apps/web unchanged), Web cabcc40a. PRODUCTION NOT_APPLIED for migrations 121-184.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review56-20261015/INDEPENDENT_REVIEW_56.md (SHA-256 1C47CDAD93EB5E54F4B8B3D644F533B1C9DD80D48E18D093D6A017A178135371); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review56-20261015.

# HANDOFF - JF-CLOSE-027 S-PM-R2: repair of review 56 (2026-10-15)

- Mobile 5dfe93b9 -> 4ed871f2 (one commit). Platform read-only (HEAD 78bf412a, untouched). Web cabcc40a unchanged.
- R56-1: M-013 admits via ticketListScreenAdmission -> isEventTicketListOwner (= _event_owner_user_v1); 8-cell test card == screen == server (D-R56-1: P2).
- R56-2: rpc-access.ts: 9 "not defined" comments removed, source named; classifier on Baseline V3 (sha256 ADA6018D...) + migrations > 20260830190000 at Platform 78bf412a (= f8eca178): 232/232 resolve, 117 write, 0 flag mismatch; 9 names granted to authenticated.
- R56-3: D-429-BUDGET: shared 429 budget per refresh token (wrapper <= 4 requests; limitAuthRefreshTime ends the refresh at budget / 10 s); persistent 429 -> 4 requests, ~7 s, session kept, UNAVAILABLE.
- R56-4: 34 status-dropping throws converted (review 56's 17 + 17 found by the whole-client scan): RpcFailure / authRpcError / withRpcCause; scan test 0 hits over 470 client files.
- R56-5: 8 venue-zone allow-list reasons specific (+ 4 tier entries); 155 entries, 65 distinct reasons.
- review54_harness: BC2/BC3 on the current fetch chain (drift-guarded), original kept: 13/13, 429 row 4 requests / 7.0 s / session kept.
- Proofs: tsc 0; node 716/716; expo export android + ios 0; lang 6/6; renders 104 / 0; RPC surface identical (253 list, 284 canonical); mutations 12/12; review-54 BC2 on the current chain 13/13.
- Recorded (Owner): D-R56-1, D-R56-RPC-DEFINED, D-CLAIM-BEFORE-RULING, D-429-BUDGET, D-R56-3-P3, D-R56-4-P3, D-R56-5, D-REPO-PATHS. D-OQ027S-PM-R-1 withdrawn.
- Open questions: OQ-027S-PM-R2-1 (private supabase-js hook), -2 (R56-4 widened to 34 sites), -3 (tr Pit / Pist), -4 (tier reasons), -5 (non-429 outage settles ~25 s), -6 (dead checklist-header module kept).
- S-PM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Next (S track): JF027-S-PM-R2-INDEPENDENT-DELTA-REVIEW (review 57): independent delta review of S-PM-R2 (Mobile 5dfe93b9 -> 4ed871f2; Platform read-only at 78bf412a, apps/web as f8eca178; Web cabcc40a): R56-1 (8-cell card == screen == server), R56-2 (classifier on Baseline V3 + post-cutover, 232/232), R56-3 (D-429-BUDGET), R56-4 (whole-client scan, 34 sites), R56-5 (allow-list reasons), the updated review-54 BC2 harness; OQ-027S-PM-R2-1..6. PRODUCTION NOT_APPLIED for migrations 121-184.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r2-20261015/TASK_RECORD_S_PM_R2.md (SHA-256 F3DA5084825C214419415D041E1B815B48E5A049652ABC49A04D7E31797FFE3A); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r2-20261015.

# HANDOFF - JF-CLOSE-027 independent review 57 of S-PM-R2 (2026-10-15)

- Verdict: REPAIR_REQUIRED. Items 1, 2, 3, 5, 6, 7, 8 PASS (own runs); item 4 FAIL (partial). Regression green: Mobile tsc 0 / node 716/716 / export android+ios 0 / lang 6/6; renders 104 / 0 problems; RPC 253 reproduced and identical; mutations 12/12. S-PM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R57-1 (proposed P3, blocks CLOSED): One status-dropping throw left in the client: lib/event-layout-seat-supabase-v2.ts:6-10 (get_event_seat_availability_v4 reader). Route: S-PM-R3: throw new RpcFailure(rpcErrorOf(error, status)) (or withRpcCause) and classify the seat state by class first (UNAVAILABLE / AUTH_REQUIRED / REFUSED), business codes second; see R57-2 for the test.
- R57-2 (proposed P4): The R4a whole-client scanner (lib/s-pm-r2-repair.test.mjs) cannot see a guard / Error / throw split across lines; R4b has no such probe. Route: With R57-1: make R4a AST-based (or add the multi-line shape) and add a multi-line probe to R4b.
- R57-3 (proposed P4): S-PM's 253-name RPC measure misses multi-line rpc( calls (note; the identity claim still holds). Route: Evidence method for later surface checks (S-HM); not a client defect.
- Recorded (Owner): D-OQ027S-PM-R2-1, D-OQ027S-PM-R2-2, D-OQ027S-PM-R2-3, D-OQ027S-PM-R2-4, D-OQ027S-PM-R2-5, D-SESSION-SETTLE, D-OQ027S-PM-R2-6.
- Open questions: OQ-R57-1 (R57-1 blocks CLOSED, or P3 routed to S-HM?), OQ-R57-2 (D-SESSION-SETTLE never-answers class measures 30.0 s).
- Next (S track): JF027-S-PM-R3: repair of review 57 R57-1 (lib/event-layout-seat-supabase-v2.ts: the failed get_event_seat_availability_v4 answer keeps its HTTP status - RpcFailure(rpcErrorOf(error, status)) / withRpcCause - and the seat state is classified by class, not message text) with R57-2 (R4a whole-client scanner sees multi-line guard / Error / throw; R4b probe); then an independent delta review. Bound heads at review 57: Mobile 4ed871f2, Platform 78bf412a (read-only; apps/web == f8eca178), Web cabcc40a. D-SESSION-SETTLE (P3) is routed to S-HM. PRODUCTION NOT_APPLIED for migrations 121-184.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review57-20261015/INDEPENDENT_REVIEW_57.md (SHA-256 D233DDFC03540E616F76DF08D9374D8FABDB69248D4A1C2468E55DDFA6248494); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review57-20261015.

# HANDOFF - JF-CLOSE-027 independent review 55 of JF027-P1-R5 / P1 174-184 (2026-10-15)

- Verdict: REOPENED (R55-1, R55-2, R55-3). Items 1-6 and 8-11 pass; item 7 (reviewer-stack timing) fails; the D-OQ027-P1R5-2 publish test fails. P1-R5 and R51-1 -> REOPENED_BY_INDEPENDENT_REVIEW.
- R55-1 (proposed P3, reopens): The R51-1 cost moved from the buyer read to the write path: on a plan holding ten valid 20,000-character exponent paths (review 51's own 'L1e6 1' string, accepted by the save) every Manager save and product mapping of that plan takes 1.2-3.8 s and a refused save 7.6 s (D-R51-1 budget: Manager save <= 500 ms). The buyer read stays within budget (53 ms). Repro: scripts/r55/r55_own_body.sql (R55T_* rows; built into r55_own.sql by mk_r55_own.py on the committed timing fixture), run on a clone of w184 by run_r55_own.sh: out/r55/R55_OWN_on_w184.txt
- R55-2 (proposed P2, reopens): Publish v4 publishes an Event whose plan has MISSING_FOCAL_ANCHOR on a sellable reserved-seating section; D-OQ027-P1R5-2 requires publish v4 to refuse it. Repro: scripts/r55/r55_own_body.sql rows R55P_b1_* (control) and R55P_b2_publish_v4_refuses_missing_focal_anchor_D_OQ027_P1R5_2 (fails): out/r55/R55_OWN_on_w184.txt
- R55-3 (proposed P2, reopens): The mutant dropped as 'equivalent' in P1-R5 run 1 (B builder_shape_enum_opened planted on _event_geometry_findings_v1) is not equivalent; by the brief's rule this is a P2 finding. No coverage is lost: the identical mutation is the counted D mutant findings_enum_open (m84, caught) and is also killed by B03 of the 181 file. Repro: out/r55/extra_mutants/RESULT.txt x1 (181 file: B03 fails), x2 (182 file: none fail), x3 (184 file: M184_privileged_direct_write fails); r55_own_body.sql R55M_* rows (stored and served under the mutation, stripped without it)
- R55-4 (proposed P4, observation): Four reviewer mutants survive the 184 behaviour file (each reachable only after a write past the geometry guard, superuser / table owner): the fingerprint without seat geometry; the fingerprint without the boundary; v5 serving an unstamped plan's focal object raw; the stamp's whole-plan validation skipping seats. Repro: out/r55/extra_mutants/RESULT.txt x6, x8, x9; out/r55/extra_mutants_x5/RESULT.txt x1 (scripts/r55/extra_mutants_r55*.txt / .sh)
- Next: JF027-P1 repair pass for review 55: R55-1 (the stamp re-validates the whole plan on every write path; ten valid 20,000-character exponent paths make every Manager save / product mapping of that plan 1.2-3.8 s and a refused save 7.6 s against the D-R51-1 500 ms budget: stamp only what changed, check the per-plan total first, add exponent-path rows to the timing file); R55-2 (D-OQ027-P1R5-2: publish v4 must refuse MISSING_FOCAL_ANCHOR on a sellable reserved-seating section; it publishes today); R55-3 (correct the P1-R5 record: the dropped mutant is not equivalent; m84 / B03 kill it; dedupe the two path-numbers mutants); R55-4 (P4: behaviour rows for seat / boundary / focal plants past the guard); the Owner rates R55-1..4 and OQ-027-R55-1..3; then a delta independent review of the repair (174-184 with the repair), then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-184.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review55-20261015/INDEPENDENT_REVIEW_55.md (SHA-256 982A1DCB0FE02B5C20927975E515504D12CBFE050CBC543D2151D45DFFFEE3F5); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review55-20261015.

# HANDOFF - JF-CLOSE-027 JF027-P1-R6 Owner decisions (2026-10-15)

- Recorded verbatim: D-R55-1, D-R55-2, D-R55-3, D-R55-4, D-185-STAMP-INCREMENTAL.
- R55-1 -> D-R55-1 (Owner-rated P3); reopens 184; repaired by migration 185 (P1-R6) under D-185-STAMP-INCREMENTAL.
- R55-2 -> D-R55-2 (Owner-rated P2); publish v4 refuses MISSING_FOCAL_ANCHOR on a sellable reserved-seating section; readiness reports it as a blocker (migration 185).
- R55-3 -> D-R55-3 (Owner-rated P3); rated P3 from the proposed P2: no coverage lost (m84, B03); the P1-R5 "equivalent" label was wrong; the mutant set must hold 94 distinct mutants.
- R55-4 -> D-R55-4 (Owner-rated P4); four superuser-bypass tests added to the 184/185 behaviour file.
- Migration 185 is P1-R6 (brief); D-P3-RENUMBER-4 not superseded by a recorded decision (OQ-027-P1R6-1). PRODUCTION NOT_APPLIED for migrations 121-184.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-r6-20261015/OWNER_DECISIONS_RECORD_JF027_P1_R6.md (SHA-256 E8872D31B38B6CFC64C6F457CBA91DCDF4A9AFBA3C46E3E8F360F9414DFD7E06)

# HANDOFF - JF-CLOSE-027 S-PM-R3: micro-repair of review 57 (2026-10-15)

- Mobile 4ed871f2 -> 5644c15b (one commit). Platform read-only (HEAD 78bf412a, untouched). Web cabcc40a unchanged.
- R57-1: seat reader throws RpcFailure(rpcErrorOf(error, status)); classifySnapshotSeatReadError on exact codes + classifyRpcError class only (503 -> NETWORK_ERROR, 401 / 403 -> PERMISSION_DENIED); reason = code / SQLSTATE / status, never message text (D-R57-1: P3, blocks CLOSED).
- R57-1b: area reader throwPostgrest(error, status) throws RpcFailure with the answer's status; classifySnapshotAreaReadError on class / code only (D-R57-1-WIDEN; finding R57-1b P3, found by this pass's AST scanner).
- R57-2: lib/status-dropping-throws.scan.mjs (TypeScript compiler API) replaces the single-line scanner (D-R57-2); helper rule kept; calibration 2 at 4ed871f2 / 35 at 5dfe93b9 (review 57's 34 + R57-1b; deviation from the brief's 1 / 34 per D-R57-1-WIDEN) / 0 at 5644c15b.
- Proofs: tsc 0; node 722/722; expo export android + ios 0; lang 6/6; renders 104 / 0; RPC surface 253 identical; AST scan 2 / 35 / 0; mutations 12/12.
- Recorded (Owner): D-R57-1, D-R57-2, D-OQ-R57-2, D-R57-1-WIDEN. Finding R57-1b (P3) recorded and repaired.
- Open questions: OQ-027S-PM-R3-1 (AUTH_REQUIRED class -> PERMISSION_DENIED: no sign-in state in seat / area), -2 (layout-preview catch still classifies on message text; not a throw), -3 (non-structured throw in the layout authority -> NETWORK_ERROR), -4 (fixed status outside a throw pinned for the two readers only).
- S-PM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Next (S track): JF027-S-PM-R3-INDEPENDENT-DELTA-REVIEW (review 58): independent delta review of S-PM-R3 (Mobile 4ed871f2 -> 5644c15b; Platform read-only at 78bf412a; Web cabcc40a): R57-1 (seat reader RpcFailure with the answer's status; classification on class / code only), R57-1b (D-R57-1-WIDEN: area reader throwPostgrest + classifySnapshotAreaReadError), R57-2 (AST scanner: calibration 2 at 4ed871f2 / 35 at 5dfe93b9 / 0 at 5644c15b; the single-line scanner retired), the 6 pre-existing test-input edits; OQ-027S-PM-R3-1..4. PRODUCTION NOT_APPLIED for migrations 121-184.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r3-20261015/TASK_RECORD_S_PM_R3.md (SHA-256 C8B3AE2750721C282AD9FF1C76CF10173A4B27D6453B26D07F9429CF83DB5B09); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r3-20261015.

# HANDOFF - JF-CLOSE-027 independent review 58 of S-PM-R3 (2026-10-15)

- Verdict: REPAIR_REQUIRED. Items 1, 3, 4, 5 PASS (own runs); item 2 FAIL: own taint scanner finds 1 status-dropping throw at 5644c15b (app/(tabs)/event/[id].tsx:368, R58-1), missed by the name-based scanners. R57-1 / R57-1b repaired and verified by probe; mutations 12/12; tsc 0 / node 722/722 / export android+ios 0 / lang 6/6 / renders 104 / 0 / RPC 253 identical / BC2 13/13 + BC3. S-PM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R58-1 (proposed P3, blocks CLOSED): Event detail read throws its failure without the answer's HTTP status; the class is decided on message text. Route: S-PM-R4 (repair: keep `status`, classify the structured error, throw / carry it structured) unless the Owner routes it to S-HM (OQ-R58-1)
- R58-2 (proposed P4): The repo scanner is name-based, so a derived guard / non-error-named throw passes it; its 'structured' test is a substring match. Route: with R58-1 (add a derived-guard / taint rule and a probe for the R58-1 shape; structured = the thrown node, not its text)
- R58-3 (proposed P4): R4a / R4b do not fail when the scanner's error-param rule is removed (R57-2b / R57-2c do). Route: with R58-1 (add helper / multi-line / status-literal probes to R4b) or accept R57-2b/2c as the guard
- R58-4 (proposed P4 (S-HM input; no S-PM verdict impact per D-CLIENT-ERROR-CLASS-2)): lib/event-layout-seat-v2.ts still holds a message-text classifier (checkout, not the read classifier). Route: S-HM (D-CLIENT-ERROR-CLASS-2)
- Recorded (Owner): D-OQ027S-PM-R3-1, D-OQ027S-PM-R3-2, D-CLIENT-ERROR-CLASS-2, D-OQ027S-PM-R3-3, D-OQ027S-PM-R3-4.
- Open questions: OQ-R58-1 (R58-1 blocks CLOSED, or P3 routed to S-HM?), OQ-R58-2 (taint-based scanner for the S-PM bar, or S-HM?).
- Next (S track): JF027-S-PM-R4: repair of review 58 R58-1 (app/(tabs)/event/[id].tsx:356-373: the Event detail read keeps its HTTP status and the failure is classified and carried structured - rpcErrorOf(error, status) / RpcFailure - not by message text) with R58-2 (scanner sees a derived guard; structured = the thrown node, not its text) and R58-3 (R4b probes for helper / raw-dot-error / status-literal); then an independent delta review. Bound heads at review 58: Mobile 5644c15b, Platform 78bf412a (read-only), Web cabcc40a. R58-4 and the item-6 list are routed to S-HM (D-CLIENT-ERROR-CLASS-2). Unless the Owner routes R58-1 to S-HM (OQ-R58-1). PRODUCTION NOT_APPLIED for migrations 121-184 (185 pending review 59).
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review58-20261015/INDEPENDENT_REVIEW_58.md (SHA-256 C98EEBA5E7362AA11C78D257C63403E3D786E8876D60536E6D47AFDB6BCE6C63); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review58-20261015.

# HANDOFF - JF-CLOSE-027 S-PM-R4: repair of review 58 (2026-10-15)

- Implemented (PASS IS NOT CLOSURE): R58-1: app/(tabs)/event/[id].tsx loadEvent keeps the whole events answer and calls canonicalRowOrThrow (lib/network-recovery.ts: RpcFailure(rpcErrorOf(error, status)) / CANONICAL_ROW_ABSENT); the catch classifies with classifyCanonicalReadThrown on class / code only: 503 -> NETWORK_UNAVAILABLE, 401 -> PERMISSION_DENIED, 403 / 42501 -> PERMISSION_DENIED, 400 whose text says "network" -> BACKEND_ERROR (REFUSED); R58-2: lib/status-dropping-throws.scan.mjs is taint-based (review 58 method, 17 named rules, whole-client program); name-based scanner retired; calibration committed (s-pm-r4-repair R58-2a / -2b): 5644c15b 1, 4ed871f2 3, 5dfe93b9 35 (review 58 file:line sets), 04de49ea 0; R58-3: R4a whole client; R4b one probe per rule incl. prop:param (error-param / helper) and prop:local (R58-1 shape); R4b-knockout 17/17; source-level knockouts 17/17 caught by R4a / R4b.
- Proofs: tsc exit 0; node 728/728 (76 files; 722 + 6 new, 0 removed); expo_export android + ios exit 0 (2766 / 2790 modules, both .hbc); lang 6/6; renders 104 (L 24, C 80), 0 problems / 0 crash / 0 missing key; rpc_surface 253 -> 253 identical (= recorded list); multi-line 256 -> 256; taint_scan 5644c15b 1 / 4ed871f2 3 / 5dfe93b9 35 (= review 58 sets) / 04de49ea 0; review 58 reference scanner at 04de49ea 0; mutations 8/8 caught (4/8 by both scanner and unit tests; E5-E8 not throws, unit tests only); rule_knockouts 17/17 caught by R4a / R4b.
- Recorded (Owner): D-CLIENT-ERROR-CLASS-BAR, D-R58-1, D-R58-2, D-R58-3, D-R58-4, D-S-HM-SCOPE.
- Open questions: OQ-027S-PM-R4-1 (Event detail AUTH_REQUIRED shows the permission copy; route with D-OQ027S-PM-R3-1 to S-DE?), OQ-027S-PM-R4-2 (later plain throws in loadEvent classify NETWORK_UNAVAILABLE per D-OQ027S-PM-R3-3; row kept), OQ-027S-PM-R4-3 (non-throw mutants E5-E8 guarded by unit pins only), OQ-027S-PM-R4-4 (scanner rules source:fetch / prop:destructure / prop:assign beyond review 58, 0 extra hits).
- S-PM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Next (S track): JF027-S-PM-R4-INDEPENDENT-DELTA-REVIEW (review 60; 59 is migration 185): independent delta review of S-PM-R4 (Mobile 5644c15b -> 04de49ea, Platform 78bf412a read-only, Web cabcc40a): R58-1 (Event detail read keeps the answer status, class / code classification), R58-2 (taint scanner, calibration 1 / 3 / 35 / 0 on review 58 sets), R58-3 (rules asserted one by one), measured per D-CLIENT-ERROR-CLASS-BAR; findings outside it are rated and routed to S-HM. R58-4 and the review-58 item-6 list are S-HM (D-S-HM-SCOPE). PRODUCTION NOT_APPLIED for migrations 121-184 (185 pending review 59).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r4-20261015/TASK_RECORD_S_PM_R4.md (SHA-256 81C1B531905554FF3A4567E8F2A57E5B5DB047DCF6E4F261749FB37C96E1216E); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r4-20261015.

# HANDOFF - JF-CLOSE-027 independent review 60 of S-PM-R4 (2026-10-15)

- Verdict: REPAIR_REQUIRED. Items 1-6 PASS (own runs): R58-1 proven with the screen source (18/18); scanners 0 / 1 / 3 / 35 identical, never fewer; knockouts 17/17; mutations 8/8; tsc 0 / node 728/728 / export android+ios 0 x2 (Android printed count not deterministic, bundle byte-identical) / lang 6/6 / renders 104 / 0 / RPC 253 identical / BC2 13/13 + BC3. Item 7 FAIL: R60-1 (3 throws with an undeclared status, ReferenceError at runtime), missed by both taint scanners. S-PM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R60-1 (proposed P3, blocks CLOSED): Three readers throw rpcErrorOf(error, status) with no `status` in scope: every failed answer becomes ReferenceError (no httpStatus). Route: S-PM-R5 (destructure `status` from the same answer at the 3 sites; pin with a stub-server unit test per reader; add a scanner rule, see R60-2)
- R60-2 (proposed P4): The 'structured' test accepts any non-literal status and any withRpcCause / clientRpcError, so status replaced or unresolved passes. Route: with R60-1 (S-PM-R5), Owner to confirm the rule addition to the frozen method (OQ-R60-2)
- R60-3 (proposed P4): Control load: getMyStaffEvents' structured error (withRpcCause + rpcErrorOf(error, status)) is replaced by new Error("STAFF_LOAD_FAILED"). Route: S-HM (D-CLIENT-ERROR-CLASS-2: catch clauses), or into the bar by Owner ruling (OQ-R60-1)
- R60-4 (proposed P4): commerce startPaymentCheckout classifies on error.message when the Edge body has no code; data-side malformed throws use plain Error instead of malformedRpcError(). Route: S-HM (D-CLIENT-ERROR-CLASS-2)
- Recorded (Owner): D-OQ027S-PM-R4-1, D-OQ027S-PM-R4-2, D-OQ027S-PM-R4-3, D-OQ027S-PM-R4-4.
- Open questions: OQ-R60-1 (catch-and-replace R60-3 in the bar, or S-HM?), OQ-R60-2 (add struct:status-binding / struct:cause / struct:client-on-answer to the frozen method?), OQ-R60-3 (R60-1 blocks CLOSED, or P3 routed to S-HM?).
- Next (S track): JF027-S-PM-R5: repair of review 60 R60-1 (lib/event-media-votes.v1.ts:46 / :59, lib/memory-likes.v1.ts:59: `status` is undeclared - the answers destructure only { data, error }; at runtime every failed answer throws ReferenceError without httpStatus; destructure status from the same answer and pin each reader with a stub-server test) with R60-2 (scanner: the status argument must resolve to the same answer; withRpcCause cause checked; clientRpcError on an answer error side), subject to OQ-R60-2; then an independent delta review. Bound heads at review 60: Mobile 04de49ea, Platform 78bf412a (read-only), Web cabcc40a. R60-3 / R60-4 routed to S-HM (D-CLIENT-ERROR-CLASS-2) unless OQ-R60-1 rules otherwise. Unless the Owner routes R60-1 to S-HM (OQ-R60-3). PRODUCTION NOT_APPLIED for migrations 121-184 (185 pending review 59).
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review60-20261015/INDEPENDENT_REVIEW_60.md (SHA-256 A7744950B990F99F8CC28D7A1BB0006898252B900CBB7B386A3DB31603DCBFEF); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review60-20261015.

# HANDOFF - JF-CLOSE-027 JF027-P1-R6 (migration 185) (2026-10-15)

- Platform 268f1745 (parent 78bf412a, one commit): manifest 185.
- #185 20270202120000_plan_stamp_per_path_fingerprints_total_first_and_focal_anchor_blocker_v1.sql (LF SHA-256 DF4946450F4AE3EC3B48A595CD2E8C1685FAC28CFA947DBBFC8CE7E3D82564E6).
- R55-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R55-1 / D-185-STAMP-INCREMENTAL): migration 185: the stamp holds per-path fingerprints (path_fingerprints) and a write-path mark (write_path_xid); a write validates only the paths it changes, each once (per-op check: type and cap; guard: shapes only for a marked write; save / stamp: each new path once), after the 200,000-character total; an unchanged plan (name / product writes) validates nothing; the exact number bound decided on the digits (_event_path_numbers_ok_v2, same answers as 183); review 55 exponent plant within budget (plan_stamp_path_fingerprints_v1_timing.sql).
- R55-2 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R55-2): migration 185: readiness lists MISSING_FOCAL_ANCHOR as a blocker on a plan with a sellable reserved-seating (seated) section, so publish v4 refuses (PUBLISH_BLOCKED); elsewhere a warning; the focal-anchored control publishes.
- R55-3 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R55-3): mutant set 94 distinct (by function, from, to): the identical C pair deduped, the run-1 m29 restored as its own mutant, four further identical pairs made distinct; every anchor listed (out/b/behaviour/MUTANT_ANCHORS.txt).
- R55-4 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R55-4): four superuser-bypass rows (seat and boundary past the guard un-stamp, an unstamped focal object validated by the reader, the next write path validates seats) in the 184 / 185 behaviour file; the reviewer surviving mutants now caught.
- R51-1 -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (D-R51-1 (reopened by R55-1)): repaired with R55-1 by migration 185.
- P1 stays REOPENED_BY_INDEPENDENT_REVIEW until review 59 (D-P1-MERGED-REVIEW). Migration 185 is P1-R6 (brief); D-P3-RENUMBER-4 (P3 = 185/186/187) is not superseded by a recorded decision (OQ-027-P1R6-1).
- Open questions: OQ-027-P1R6-1: the brief assigns migration 185 to P1-R6, while D-P3-RENUMBER-4 (P3 = 185/186/187) stands in the ledger and no renumber was given; the Owner records the P3 numbers (e.g. 186/187/188).; OQ-027-P1R6-2: D-R55-2 is applied at the code level: the MISSING_FOCAL_ANCHOR item is a blocker whatever it lists as missing (focal object and / or boundary) when the plan has a sellable reserved-seating section (P185_missing_boundary_on_seated_plan_is_a_blocker). Confirm the boundary-only case (or limit the blocker to a missing focal object).; OQ-027-P1R6-3: 'sellable reserved-seating section' is read as a sellable seated area (not a venue feature) on an Event whose seat selection is reserved; a reserved Event whose plan has only standing / table sections keeps MISSING_FOCAL_ANCHOR as a warning and publishes (P185_publish_with_the_warning_without_seated_section). Confirm.; OQ-027-P1R6-4: save refusal precedence changed by 'total before any exact check': an invalid path (grammar / number bound) is refused after the operations and the per-plan total, so a save over the total that also writes an invalid path is refused for the total, and an error raised by a later operation can surface before it. Type and cap are still refused at the operation. Confirm.; OQ-027-P1R6-5: D-R55-3 counted strictly by (function, from, to) gives 89 distinct in P1-R5's set (the review counted 93); this task makes all 94 distinct. Confirm the counting rule.; OQ-027-P1R6-6: the stamp's own refusal of the total (p_refuse) is now a second line behind the save's total check, so no single mutation of it changes a save's answer; it is pinned by 028E and planted ([p1r5] stamp_total_off / widened, [p1r6] stamp_total_not_first) but carries no counted mutant of its own (would be equivalent). Confirm.; OQ-027-P1R6-7: D-185-STAMP-INCREMENTAL 're-validates only changed paths' is met for paths; the shape enum is still checked on every element when the plan's geometry changed (a cheap check, no path work). Confirm, or require per-element fingerprints.; OQ-027-P1R6-8: the generator's table pin (all P1 migrations since 174) reads table-level ACLs only, so a column-level client grant on a pinned plan / product / Event table passes the pre-image guard; 185 checks it for the stamp table only. Route (Packet C?).
- Next: Independent review 59 of JF027-P1 (174-185; the review-55 repairs in migration 185 at Platform 268f1745; run both timing files and the review-55 plant on the reviewer stack), in another session; then Owner acceptance of P1a and P1b as one on a CLOSED verdict (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p1-r6-20261015/TASK_RECORD_JF027_P1_R6.md (SHA-256 6DA5D39309BF22B5E0E02A28467766B4A41E8971E7FBAC012A672183F52DA460).

# HANDOFF - JF-CLOSE-027 S-PM-R5: repair of review 60 (2026-10-15)

- Implemented (PASS IS NOT CLOSURE): D-NO-BROWSER-GLOBALS: lib/browser-globals.check.mjs (ESLint no-restricted-globals, confusing-browser-globals list, inline directives ignored): 3 hits at 04de49ea (the R60-1 sites), 0 at this head, no other bare global in the client; tsconfig.nodom.json (lib ESNext, no DOM): tsc exit 0 at this head, exit 2 with TS2304 status x3 at 04de49ea; both run by lib/s-pm-r5-repair.test.mjs; D-REVIEW-METHODS-COMMITTED: lib/status-provenance.check.mjs (review 60 status-provenance method, TS checker, no lib): 04de49ea 201 calls, 3 violations (R60-1); this head 201 calls, 0 violations; tsc without DOM = R60-G2; R60-1: lib/event-media-votes.v1.ts getEventMediaVotesV1 / getMyVotesRemainingV1 and lib/memory-likes.v1.ts getMemoryLikesV1 destructure status from their own answer; stub-server tests (real supabase-js): 401 -> AUTH_REQUIRED, 403 / 400 -> REFUSED, 500 / 503 -> UNAVAILABLE, httpStatus kept, no ReferenceError (15/15); R60-2: scanner rules struct:status-binding / struct:cause / struct:client-on-answer (17 -> 20 rules, additive): with them off, review 58 sets exactly (0 / 1 / 3 / 35); with them on, those sets + exactly the 3 R60-1 sites (3 / 4 / 6 / 38); this head 0; review 60 X1-X3 caught, each by its rule; R4b probes + R4b-knockout 20/20; source knockouts 20/20.
- Proofs: tsc exit 0; tsc_nodom exit 0 (04de49ea: exit 2, TS2304 status x3); node 735/735 (77 files; 728 + 7 new, 0 removed); expo_export android + ios exit 0 (2643 / 2790 printed, both .hbc); lang 6/6; renders 104 (L 24, C 80), 0 problems / 0 crash / 0 missing key; rpc_surface 253 -> 253 identical (= recorded list); multi-line 256 -> 256; calibration scanner (new rules off / on) 04de49ea 0/3, 5644c15b 1/4, 4ed871f2 3/6, 5dfe93b9 35/38, head 0/0; globals 3/3/3/3/0; provenance violations 3/3/3/3/0; mutations 3/3 R60-1 sites restored, each caught by all five: globals test, nodom tsc, provenance, scanner, unit; rule_knockouts 20/20 caught by R4a / R4b.
- Recorded (Owner): D-R60-1, D-NO-BROWSER-GLOBALS, D-OQ-R60-2, D-OQ-R60-1, D-R60-4, D-REVIEW-METHODS-COMMITTED.
- Open questions: OQ-027S-PM-R5-1 (calibration reading: new rules off = review 58 sets, on = + exactly the R60-1 sites), OQ-027S-PM-R5-2 (struct:cause accepts an RpcError literal with a computed httpStatus: account-deletion Edge context.status), OQ-027S-PM-R5-3 (confusing-browser-globals list copied, not a devDependency), OQ-027S-PM-R5-4 (struct:client-on-answer counts every clientRpcError on an answer-related throw; 0 sites).
- S-PM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. Next (S track): JF027-S-PM-R5-INDEPENDENT-DELTA-REVIEW (review 61): independent delta review of S-PM-R5 (Mobile 04de49ea -> 2262287e, Platform read-only (268f1745 at finish), Web cabcc40a): R60-1 (vote / like readers keep their answer status), D-NO-BROWSER-GLOBALS (ESLint confusing-browser-globals test + tsc without DOM), R60-2 (struct:status-binding / struct:cause / struct:client-on-answer; calibration = review 58 sets + the R60-1 sites), D-REVIEW-METHODS-COMMITTED (status-provenance check), measured per D-CLIENT-ERROR-CLASS-BAR with D-OQ-R60-2; findings outside it are rated and routed to S-HM. R60-3 / R60-4 are S-HM (D-OQ-R60-1, D-R60-4). PRODUCTION NOT_APPLIED for migrations 121-184 (185 pending review 59).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r5-20261016/TASK_RECORD_S_PM_R5.md (SHA-256 9EFB037CA7961511E120A415F08B37C4E0755973FE1D989963E2032A489E0970); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pm-r5-20261016.

# HANDOFF - JF-CLOSE-027 independent review 61 of S-PM-R5 (2026-10-15)

- Verdict: CLOSED. Items 1-7 PASS (own runs): R60-1 stub probe 15/15 (04de49ea 0/15); globals list == published 1.0.11 (58), hits 3 -> 0, nodom tsc 2 -> 0, name / event plants caught; scanner 0/1/3/35 -> 3/4/6/38 (+ exactly R60-1), X1-X3, 20 knockouts; provenance 201 calls 3 -> 0, resolved cases hand-verified; test edits not weakening; mutations 3/3 x 5; tsc 0 x2 / node 735/735 / export android+ios 0 / lang 6/6 / renders 104/0 / RPC 253 identical / BC2 13/13 + BC3. Item 8: 0 under the bar. S-PM -> VERIFIED_AWAITING_OWNER_ACCEPTANCE.
- R61-1 (proposed P3, outside the bar): struct:cause's RpcError-literal acceptance is not covered by the provenance test (the stated premise of D-OQ027S-PM-R5-2): a literal cause whose computed httpStatus is another answer's or a local passes the scanner and the provenance check. Route: S-HM (method hardening: extend status-provenance.check.mjs to object-literal httpStatus values, or bind struct:cause's literal status to the error's answer) + OQ-027R61-1 to the Owner
- R61-2 (proposed P4, outside the bar): tsconfig.nodom.json still auto-includes every @types package (no `types`), so R60-G2 accepts any global @types/node declares (Buffer, __dirname, structuredClone, ...) and @types/node's URL members; only `atob` x4 depends on it today, and Hermes (RN 0.81) provides atob. Route: S-HM (method hardening of D-NO-BROWSER-GLOBALS: `types: []` + an explicit Hermes/RN declaration for atob, URL typing)
- R61-3 (proposed P4, outside the bar): status-provenance.check.mjs verdict same-helper accepts any two parameters of one function (no field / name check) and does not follow the helper's call sites; same-object does not check reassignment of the response variable. Route: S-HM (method hardening)
- Recorded (Owner): D-OQ027S-PM-R5-1, D-OQ027S-PM-R5-2, D-OQ027S-PM-R5-3, D-OQ027S-PM-R5-4.
- Open question: OQ-027R61-1 (D-OQ027S-PM-R5-2 premise vs RpcError-literal causes).
- G6 client minimums PROPOSED (not applied): Mobile >= 2262287e, Web >= cabcc40a.
- Next (S track): JF027-S-PM-OWNER-ACCEPTANCE: Owner acceptance of S-PM (review 61 CLOSED: S-PM-R5, Mobile 2262287e / Web cabcc40a; Platform read-only), with OQ-027R61-1 (D-OQ027S-PM-R5-2 premise: RpcError-literal causes are not read by the provenance test; keep the acceptance with the corrected premise and harden in S-HM, or require it first) and the G6 client-minimum proposal Mobile >= 2262287e, Web >= cabcc40a (not applied). Then S-HM per D-027S-ORDER, carrying R60-3 / R60-4 (D-S-HM-SCOPE) and review 61 R61-1 (P3) / R61-2 (P4) / R61-3 (P4). PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review61-20261016/INDEPENDENT_REVIEW_61.md (SHA-256 18A99D3AEC587922F5EEC97B3A1708E6E37EA9D5A1A7DFF719CF7E6AB1032423); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review61-20261016.

# HANDOFF - JF-CLOSE-027 independent review 59 of JF027-P1-R6 / P1 174-185 (2026-10-16)

- Verdict: REOPENED (R59-1). Items 1-4 and 6-10 pass; item 5 (differential fuzz against the 184 check) fails under the brief's rule. P1-R6, R55-1 and R51-1 -> REOPENED_BY_INDEPENDENT_REVIEW.
- R59-1 (proposed P1, reopens): The digit-based number bound does not give the same answers as the 184 check: on 10 of 520,005 fuzz inputs the 184 _event_geometry_path_ok_v1 raises SQLSTATE 22003 (value overflows numeric format) and 185 answers (3 accepted, 7 refused); the P1-R6 claim 'same answers as _event_path_numbers_ok_v1' is false for this class. Repro: out/r59/fuzz: gen_fuzz_r59.py (seed 5920261016, 520,000 rows) -> fuzz_r59.sh (fz184 = clone of w184, fz185 = clone of w185; the unguarded 184 run aborts: run_fz184.txt 'ERROR: value overflows numeric format') -> fuzz2_r59.sh (per-input exception guard: FUZZ_DIFF2.txt, 10 disagreements, all ERR:22003 on 184) -> FUZZ_DISAGREE_EXACT.txt (Decimal check) -> mixed_r59.sql (MIXED_DIFF.txt: the 10 single-path sets are the only save-level differences). Single input: id 109203 of fuzz_inputs.csv: on w184 SELECT public._event_geometry_path_ok_v1(to_jsonb(s)) raises 22003; on w185 it returns true.
- R59-2 (proposed P4, observation): First apply of 185 holds ACCESS EXCLUSIVE on event_plan_geometry_stamps_v1 for the whole migration (about 1.9 s under load); every buyer seat-map read (v5), readiness and plan save of every Event reads or writes that table and waits that long; the runbook's 185 entry has no prelude / short lock_timeout retry and its success line says the file 'takes no write lock on a client-written table and writes no row'. Repro: scripts/h/load_r59b.sh (out/b/load2: LOCKSET_LIVE_m185.txt, LOCKWAIT_SUMMARY.txt, MODE_TIMES.txt); tools/jf022-apply-runbook/apply_022s_migration.sh mode 185 (LOCKS="", log line 'no prelude lock: this file takes no write lock on a client-written table and writes no row').
- R59-3 (proposed P4, observation): P1-R6 record figures that do not match the evidence files' own counters: review 51 BB '351/351' (file counter BBCOUNT 347/347), review 47 AV '141/150' (AVCOUNT 128/137), review 48 AX '212 -> 210 of 235' (AXCOUNT 201 -> 199 of 224); and the 'same answers as v1' claim of R59-1. Repro: grep COUNT p1-r6-20261015/out/proofs/*.txt vs PROOFS_SUMMARY.txt; review59-20261016/out/r59/proofs/*_on_w18[45].txt
- Recorded (Owner): D-P3-RENUMBER-5, D-OQ027-P1R6-2, D-OQ027-P1R6-4.
- Open questions: OQ-R59-1: does an input on which the 184 oracle raises 22003 count as a disagreement under item 5? (a) no: R59-1 -> P4 record correction and P1 can be re-verdicted on this evidence; (b) yes: the digit bound must refuse what 184 refused by error. Reviewer recommends (a). | OQ-R59-2: add 185's one-time stamp-table window (~1.9 s under load; plan reads / saves wait) to D-P1A-LOCK-WINDOWS and correct the runbook 185 wording, or require a prelude with a short lock_timeout retry. Reviewer recommends accept + wording fix in the next P1 touch. | OQ-R59-3: amend the P1-R6 record figures (R59-3) or leave this review as the correction. Reviewer recommends note only.
- Next: JF027-P1 Owner ruling on review 59: rate R59-1 (proposed P1 by the item-5 rule: the 184 oracle raises 22003 on 10 of 520,005 fuzz inputs where 185 answers exactly), R59-2 / R59-3 (P4); rule OQ-R59-1..3 and OQ-027-P1R6-3 / -5 / -6 / -7 / -8. Then, per the ruling on OQ-R59-1: (a) R59-1 is not a disagreement -> the Owner records the re-verdict of P1 = 174-185 on the review-59 evidence; or (b) a P1-R7 repair of the digit bound and a delta independent review. Then Owner acceptance of P1a and P1b as one (D-P1-MERGED-REVIEW). PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review59-20261016/INDEPENDENT_REVIEW_59.md (SHA-256 7927DFCA098891F64324A1FC486C630ED44936A222E7BDDD3265D14119E64272); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review59-20261016.

# HANDOFF - JF-CLOSE-027 review-59 ruling and P1 Owner acceptance (AE track, 2026-10-16)

- Recorded verbatim: D-OQ-R59-1, D-OQ-R59-2, D-OQ-R59-3, D-OQ027-P1R6-3, D-OQ027-P1R6-5, D-OQ027-P1R6-6, D-OQ027-P1R6-7, D-OQ027-P1R6-8, D-P1-OWNER-ACCEPTANCE.
- Review 59 -> CLOSED_BY_OWNER_RULING (D-OQ-R59-1); R59-1 / R59-2 / R59-3 rated P4.
- P1 = migrations 174-185 ACCEPTED_BY_OWNER at Platform 268f1745; P1a / P1b / P1-R2 .. P1-R6 VERIFIED; R51-1, R55-1..4 VERIFIED.
- 185 first-apply window joins D-P1A-LOCK-WINDOWS (stamp table <= 2 s, plan tables <= 50 ms); apply 185 in a low-traffic window; runbook 185 wording fix in the P3 (186) packet, tools/ only.
- p1-r6-20261015/CORRECTIONS.md added (D-OQ-R59-3). OQ-027-P1R6-8 -> Packet C.
- Production pin proposal: Platform >= 268f1745, only after G1-G16 and R9-3. PRODUCTION NOT_APPLIED for migrations 121-185.
- Next (AE): JF027-P2A-WEB-EDITOR-1: the first Web editor packet of JF027 P2 (JF027-P0 PLAN.md "P2: Web editor"; old editor behind the build flag of OQ-027-16 until the P2 review closes), on Platform 268f1745 (P1 = 174-185 ACCEPTED_BY_OWNER, D-P1-OWNER-ACCEPTANCE); packet scope per the Owner's P2A brief. P3 migrations 186 / 187 / 188 per D-P3-RENUMBER-5; the P3 (186) packet carries the runbook 185 log wording fix (tools/ only, D-OQ-R59-2); OQ-027-P1R6-8 and R51-2 in Packet C; mutant counts by mutated body (primary) and (function, from, to) from P3 on (D-OQ027-P1R6-5). PRODUCTION NOT_APPLIED for migrations 121-185; production pin proposal Platform >= 268f1745 after G1-G16 and R9-3.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p1-accept-20261016/OWNER_DECISIONS_RECORD_JF027_P1_ACCEPT.md (SHA-256 7DBB9E2B9983132FFA8CF66E8D5FDEABE5B7313E3C5D01CE95CD1BCC0A2452CB)

# HANDOFF - JF-CLOSE-027 JF027-P2A Step 1 (AE track, 2026-10-16)

- D-P2A-START recorded verbatim. P2a = artboards 1-3 of AE-UX-1 against contract 174-185; old editor behind a feature flag until P2c.
- next_checkpoint_by_track.AE -> JF027-P2A-WEB-EDITOR-1 (packet scope per the Owner's P2A brief); prior values kept as *_before_20261016_jf027_p2a_start.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-20261016/BRIEF_P2A.md (SHA-256 C62A2A79F9E7CB1A7C0C1F76B495E781F523B51A4E35FA0D39A6E11532C4BCBB). Build not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-20261016/step1/OWNER_DECISIONS_RECORD_P2A_START.md (SHA-256 CFF5D00A3FE0EB783D8C6F36A4123997FD13CCBF573FC821EE93CA22FB6D3B6C)

# HANDOFF - JF-CLOSE-027 S-PM Owner acceptance + S-HM implemented (2026-10-16)

- Recorded (Owner, verbatim): D-S-PM-OWNER-ACCEPTANCE, D-G6-CLIENT-MINIMUMS-3, D-OQ027S-PM-R5-2-CORRECTED, D-STATUS-VOCAB, D-S-HM-SCOPE-2, D-S-HM-CATCH-REPLACE, D-S-HM-CONTROL-CARD, D-S-HM-REFERRAL, D-S-HM-LINKED-VENUE. S-PM (+ S-PM-R2..R5 nodes) -> ACCEPTED_BY_OWNER. G6 client minimums Web cabcc40a / Mobile 2262287e.
- S-HM: Mobile a73eb1f3 (parent 2262287e). Error vocabulary closed (error-vocabulary scanner 75/20/7/18 at 2262287e -> 0; RpcError literals only in rpc-error.ts, 1 -> 0; helper / rebinding provenance; no-DOM check types [] without @types globals); getSession settles at 12 s in every outage (429 unchanged 4 req / 7 s); like toggles reject with RpcFailure; 12 S-HM rows in the shared state vocabulary, 52 new keys x 4 languages; node 747/747, tsc 0 x2, export 0, renders 168/0 + 104/0, RPC 253 identical, mutations 30/30.
- Open questions: OQ-027S-HM-1, OQ-027S-HM-2, OQ-027S-HM-3, OQ-027S-HM-4, OQ-027S-HM-5, OQ-027S-HM-6, OQ-027S-HM-7, OQ-027S-HM-8, OQ-027S-HM-9, OQ-027S-HM-10, OQ-027S-HM-11, OQ-027S-HM-12.
- Next (S track): JF027-S-HM-INDEPENDENT-REVIEW (review 62): independent review of S-HM (Mobile 2262287e -> a73eb1f3, one commit; Platform 268f1745 read-only; Web cabcc40a unchanged): the S_PLAN S-HM surfaces, D-CLIENT-ERROR-CLASS-2 (error-vocabulary scanner calibration 75/20/7/18 -> 0, D-S-HM-CATCH-REPLACE), R61-1/-2/-3, D-SESSION-SETTLE, the like toggles, with OQ-027S-HM-1..12. Then Owner acceptance of S-HM; then S-DB per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-hm-20261016/TASK_RECORD_S_HM.md (SHA-256 0B623E52C49B7703C5AB27A127E98CEA56DB1B2047BAE1BEA628ADB965FF8454); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-hm-20261016.

# HANDOFF - JF-CLOSE-027 independent review 62 of S-HM (2026-10-16)

- Verdict: REPAIR_REQUIRED. PASS (own runs): calibrations 75 / 20 / 7 / 18 -> 0, literals 1 -> 0, R61-3 helper plant caught, no-DOM 0 @types/node; D-SESSION-SETTLE every class 12.01-12.02 s (429 4 req / 7.06 s; 2262287e 25.5-30.3 s); likes 32/32; renders 168/0 + 104/0 (+ ControlScreen / Event detail 56 rendered by the reviewer); test edits 0 removed, Deno same 7; tsc 0 x2 / node 747/747 / export 0 / lang 6/6 + 52 x 4 / RPC 253 identical / mutations 30/30 / BC2 13/13 + BC3; no Control card file changed. S-HM -> REOPENED_BY_INDEPENDENT_REVIEW.
- R62-1 (P2, blocks): Two client functions still classify on message text at a73eb1f3, outside the two exempt files. Route: S-HM-R: classify on pgCode / code with the business code derived by lib/business-codes.ts (rpcErrorOf / businessCodeOf; the signup body through the same parser); extend lib/error-vocabulary.scan.mjs msg:decision to aliases of an error-like value and to element access on a message-derived value, each with a probe and the two sites in the calibration
- R62-2 (P2, blocks): The 12 OQ-027D0-4 surfaces are not addressed by S-HM; the D0 folds persist at a73eb1f3. Route: S-HM-R (D0's own recommendation: a named list under D-CLIENT-ERROR-CLASS-2), unless the Owner rules them to an S-PM follow-up (OQ-027R62-1)
- R62-3 (P3): Event detail: a 401 on the Event read shows the permission-denied copy with Go Back; no AUTH_REQUIRED view and no sign-in return intent. Route: S-HM-R (an AUTH_REQUIRED branch with the Event's sign-in intent), or an S-PM follow-up if the Owner keeps the Event read with S-PM (OQ-027R62-2)
- R62-4 (P4): The no-DOM check cannot catch Node-only process.* reads: expo-modules-core declares a global `process` with an index signature. Route: S-HM-R optional: a lint rule that allows process.env.<static name> only (no-restricted-properties / no-restricted-syntax on process.*), with a plant test
- R62-5 (P4): data:plain-throw sees one function only: parse helpers still throw a plain Error for a malformed 2xx body. Route: S-HM-R optional (RpcFailure(malformedRpcError()) in the helpers, or follow the parse helper from the answer in data:plain-throw)
- Recorded (Owner): D-OQ027S-HM-RULINGS-1 (verbatim).
- Open questions: OQ-027R62-1 (OQ-027D0-4 surfaces), OQ-027R62-2 (Event detail AUTH_REQUIRED).
- G6: no proposal (REPAIR_REQUIRED); unchanged.
- Next (S track): JF027-S-HM-R: repair of review 62 R62-1 (P2: lib/account-profile-contract.ts:61-65 classifyUsernameFailure and lib/notifications/notifications.result.ts:23-24 notifErrorCode classify on message text outside lib/rpc-error.ts / lib/business-codes.ts; derive through business-codes.ts / rpcErrorOf, and extend lib/error-vocabulary.scan.mjs msg:decision to aliases of an error-like value and element access on a message-derived value, with probes and calibration rows) and R62-2 (P2: the 12 OQ-027D0-4 surfaces M-046, M-051, M-020, M-018, O-004, O-020, O-028, X-002, M-031, M-056, M-001, M-044 in the shared state vocabulary with distinct copy in 4 languages and a sign-in return intent; OQ-027R62-1), with R62-3 (P3: Event detail AUTH_REQUIRED view + sign-in intent; OQ-027R62-2), the D-OQ027S-HM-RULINGS-1 S-HM-R branches (5-event referral cap removed; Host-access structured error), and optionally R62-4 / R62-5 (P4). Then an independent delta review. Mobile only; Platform read-only; Web unchanged. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review62-20261016/INDEPENDENT_REVIEW_62.md (SHA-256 507BE5AE4DC5297D733E0C3AE578A575416D77B9D6571DEC41D3D423748F93E4); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review62-20261016.

# HANDOFF - JF-CLOSE-027 JF027-P2A implemented (AE track, 2026-10-16)

- Web 5141c487 (parent cabcc40a, one commit): Event area editor artboards 1-3 behind VITE_AREA_EDITOR_V1 (default off; old editor unchanged, snapshot test).
- Proofs: 97/97 browser checks (9 flows, tr + en screenshots); dashboard typecheck 0, node 525/525, vitest 628 + 11 skipped; web unchanged; save call on the review-55 plant 60.6-103.8 ms (UI 201-308 ms).
- Owner mid-pass rulings recorded: D-P2A-SAVE-SHAPE, D-P2A-PREVIEW, D-P2A-OLD-TOOLS, D-P2A-BROWSER-RUNNER. OQ-027-P2A-1..16 in the record.
- Next (AE): JF027-P2A-INDEPENDENT-REVIEW (review 63): independent review of JF027-P2A at Web 5141c487 (parent cabcc40a) against Platform 268f1745 and the P2a brief (BRIEF_P2A.md) with the Owner mid-pass rulings D-P2A-SAVE-SHAPE / -PREVIEW / -OLD-TOOLS / -BROWSER-RUNNER; OQ-027-P2A-1..16 to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-20261016/TASK_RECORD_JF027_P2A.md (SHA-256 82F452FD183D1D5D13280F0D6820B2D3085A1FF16B6071914EC6813C9585A463)

# HANDOFF - JF-CLOSE-027 JF027-D1A Step 0 + 1 (D track, 2026-10-16)

- D track started by the Owner (D01A brief): D-0 components + D-1a Mobile screens, visual only. Three decisions recorded verbatim; design input EV-JF027-D1A-DESIGN-20261016.
- next_checkpoint_by_track.D -> JF027-D1A-MOBILE-1 (was "after S-OPS (D-027S-ORDER)"). Mobile base 2262287e (S-HM a73eb1f3 reopened by review 62). Build not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-20261016/step01/OWNER_DECISIONS_RECORD_D01A_STEP01.md (SHA-256 656D4FD3FCB48764C7A11E55610103FCC7C47739C08DBE16EBCDD0188665E955)

# HANDOFF - JF-CLOSE-027 JF027-D1A Step 1 addendum (D track, 2026-10-16)

- D-MOBILE-WORKTREES recorded verbatim: D-1a works in C:/dev/joinfolk-worktrees/d1a-mobile (branch d1a-mobile, base 2262287e), never in final-integrated-mobile-v1; rebase onto the accepted S-HM-R head before recording.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-20261016/step01/addendum-worktrees/OWNER_DECISIONS_RECORD_D01A_ADDENDUM_WORKTREES.md (SHA-256 3E8C60DD2FFDBA1163FA7DC0B77917FEDD004E0E71B5F21A93BC7DEE6D09E81A). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 independent review 63 of JF027-P2A (AE track, 2026-10-16)

- Verdict: REPAIR_REQUIRED (R63-1, R63-2, R63-3, R63-4, R63-5). Items 1, 2, 4-7, 9, 10 pass, 8 reported, 3 and 12 fail. P2a -> REPAIR_REQUIRED.
- R63-1 (proposed P1, repair): D-OQ027-P2A-1 interim behaviour is not implemented: a refusal mid-way through a multi-call action leaves the earlier calls applied (no best-effort revert); the one message shown says the plan changed elsewhere and asks the user to redo the change. Repro: Review-63 gateway refuses the 2nd save genuinely (p_expected_revision rewritten -> server EVENT_LAYOUT_REVISION_CONFLICT). Split by rows of Parter B -> server keeps Parter B (120 seats) + 'Parter B 1' (0) + 'Parter B 2' (0). Duplicate Parter C -> 'Parter C 2' with 0 seats stays. Move of a 600-seat section (601 ops -> 500 + 101) with chunk 2 refused -> area x 240 -> 241 and 499 of 600 seats moved, 101 not (seat avg x 500.00 -> 500.83). Undo of a delete with the 2nd call refused -> 'Parter C' re-created with 0 seats. With every later call refused (a revert would fail as well) the state is the same: calls 1..k-1 applied. One message each time; plan re-read consistent (UI == server).
- R63-2 (proposed P2, repair): Typed edits are lost: a second typed field within the 600 ms debounce cancels the first (useAreaPlan.applyDebounced clears the pending timer regardless of its key), the first value is never sent, and the field keeps showing the unsaved value. Repro: Editor of 'Taslak plan', select Parter C, type name 'Parter C typed', then code 'PCX' within 600 ms, wait 2.5 s: server name 'Parter C', code 'PCX'; the name field still shows 'Parter C typed'. 'Taslağı kaydet' flushes only the last pending edit.
- R63-3 (proposed P2, repair): Actions queued while a save runs are built from the plan at the keypress / click but sent with the newest revision, so the compare-and-set does not catch them: later actions silently overwrite earlier ones (lost updates). Repro: Select Parter C (x 530), saves delayed 250 ms at the gateway, press ArrowRight 5 times: all 5 saves succeed, server x 531 (4 of 5 moves lost), no message.
- R63-4 (proposed P3, repair): The partial result of a refused multi-call action has no history entry: Undo is disabled (or undoes the previous action), so the seatless parts of a refused split / duplicate cannot be undone. Repro: Fresh 'Taslak plan', split Parter B by rows with the 2nd call refused: 6 areas on the server, Undo disabled. Moot once R63-1 reverts.
- R63-5 (proposed P3, repair): Keyboard access: Tab reaches every enabled rail tool, but no area on the canvas can be selected without a pointer (arrow move, Delete, the inspector need a selection); Undo / Redo have no aria-label or text (name from title only). Repro: Editor, 2 areas selected, Tab x 250 from the body: reached ap-tool-* (enabled), inspector fields, top bar; never an area.
- R63-6 (proposed P4, observation): Duplicate test id: data-testid="ap-split-rows" is both the split variant button 'rows' and the grid rows input (dialogs.tsx:72 and :85). Repro: Open split on a seated section: the grid inputs and the rows variant carry the same id (flows select by order).
- R63-7 (proposed P4, observation): Visible deviations from design-v1 (item 8 list): artboard 3 section headers truncated ('Parter B · 120 ko…'), font family, workspace chrome, picker title / step order and close button, card art (server seed by D-P2A-PREVIEW), one visible+on-sale toggle (D-OQ027-P2A-3), extra 'Odak' tool and anchoring checkbox, 'Satışı aç' disabled (P2c). Repro: flows H / probe P8 at 1440x900 / 1440x929.
- R63-8 (proposed P4, observation): P2a evidence harness: reset_world.sh restarts GoTrue with a fixed 3 s sleep (flows F / G failed at login on the reviewer machine until a health wait was added); flow I's 'old page renders' check only asserts non-empty main text. Repro: run_flows.sh all flows on a cold machine.
- Recorded (Owner): D-P2A-MIDPASS-RATIFIED, D-OQ027-P2A-1, D-OQ027-P2A-2, D-OQ027-P2A-3, D-OQ027-P2A-4, D-OQ027-P2A-5, D-OQ027-P2A-6.
- Open questions: OQ-R63-1: rate R63-1 P1 or P2. Reviewer recommends P1. | OQ-R63-2: re-word the multi-call refusal message (reverted / revert incomplete) in the repair. Reviewer recommends yes. | OQ-R63-3: R63-5 keyboard area selection in the P2a repair or P2b. Reviewer recommends the P2a repair.
- Next: JF027-P2A-R1-REPAIR: repair of review-63 findings R63-1, R63-2, R63-3, R63-4, R63-5 in the Web area editor (best-effort revert of applied calls on a mid-way refusal per D-OQ027-P2A-1 incl. > 500-op chunks and undo-of-delete; per-key debounce; actions built at run time; keyboard area selection; undo / redo names), then a delta independent review; Owner rates R63-1..8 and OQ-R63-1..3. P2b scope gains curved-shape split (D-OQ027-P2A-2). No flag change. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review63-20261016/INDEPENDENT_REVIEW_63.md (SHA-256 6FE62E08CFBB7D10881640A9A9A1CA5CF256D2FFA3F9D5CF9F2BB48239D5DC62); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review63-20261016.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R1 Step 1 (AE track, 2026-10-16)

- Owner rulings on review 63 recorded verbatim: D-R63-1, D-R63-2, D-R63-3, D-R63-4, D-R63-5, D-R63-6/7, D-OQ-R63-2, D-C02-P2B.
- AE next checkpoint stays JF027-P2A-R1-REPAIR; P2a stays REPAIR_REQUIRED. Build not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r1-20261016/BRIEF_P2A_R1.md (SHA-256 B2218FB299C3B9835A3C0BFBC115CB8390A0E838D435A06B04B31AC8B30A731D). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r1-20261016/step1/OWNER_DECISIONS_RECORD_P2A_R1_START.md (SHA-256 BB830CA6E800604527A4E6602317DBAD424705DEA5AC33AFC00895072A5FB47A)

# HANDOFF - JF-CLOSE-027 JF027-D1A implemented (D track, 2026-10-16)

- D-1a = D-0 tokens + components (light primary, dark second; Görünüm Sistem / Açık / Koyu) and the D-1a Mobile screens restyled (SignUp, ResetPassword, Event showcase guest + participants sheet, Session picker, Venue, Settings, account-delete decision sheet). Visual only.
- Mobile d1a-mobile 35248b63 (one commit on 2262287e; worktree C:/dev/joinfolk-worktrees/d1a-mobile). tsc 0 / 0; node 746/746; lang 6/6; expo export android + ios 0; RPC 253 identical; 164 renders; contrast and visual diff attached.
- Next D: JF027-D1A-INDEPENDENT-REVIEW (review 64). Open: OQ-027D1A-1..7 (rebase onto the accepted S-HM-R head; spec token contrast; two back arrows; shared async copy; dark chrome outside D-1a; D order; light-only artboards).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-20261016/TASK_RECORD_JF027_D01A.md (SHA-256 86BE8F574F5CA8CA0CC897C47746FE94F5A575FEDE3F581C41E85AB2A4BFAAE9). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-D1A-ADD Step 0 + 1 (D track, 2026-10-16)

- Six Owner decisions recorded verbatim (tokens 1.1, nav chrome, OQ-027D1A-4..7). Addendum build on d1a-mobile 35248b63 not yet recorded. D-1a stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW; next D = review 64. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-add-20261016/step01/OWNER_DECISIONS_RECORD_D01A_ADD_STEP01.md (SHA-256 6AF8DA70C666C6A1EFF1AB9AE4C28357A98BB40C1C3A2B873F778A65EBDDDA1C)

# HANDOFF - JF-CLOSE-027 JF027-P2A-R1 implemented (AE track, 2026-10-16)

- Web 7d9a715f7471186bb167867515bd85b7e5e28bac (one commit on 5141c487, 19 files). P2a -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE.
- Proofs: P2a flows 97/97 checks; R1 flows B-E 28/28 checks; flow A (refusal at every call index of split / merge / duplicate / undo-of-delete / 601-op move -> plan equal to pre-action, seats 600 -> 600) 123/123 on byte-identical code, on the commit 121/123, 116/123, 109/116 with every failure the 601-op move blocked by the server statement timeout (OQ-027-P2A-R1-1); suites green; old editor byte-identical; flag unchanged.
- Next: JF027-P2A-R1-INDEPENDENT-DELTA-REVIEW (review 66): independent delta review of JF027-P2A-R1 at Web 7d9a715f (parent 5141c487) against review 63 (R63-1 .. R63-6), the Owner rulings D-R63-1, D-R63-2, D-R63-3, D-R63-4, D-R63-5, D-R63-6/7, D-OQ-R63-2, D-C02-P2B and Platform 268f1745; OQ-027-P2A-R1-1..8 to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r1-20261016/TASK_RECORD_JF027_P2A_R1.md (SHA-256 9EEE4955ABC98A34456D3E49939A3A2501B0590F96C72BCE6AE47C094997E1EE)

# HANDOFF - JF-CLOSE-027 JF027-D1A-ADD implemented (D track, 2026-10-16)

- Mobile d1a-mobile 73d674fe (one commit on 35248b63): tokens 1.1, tab bar on tokens, Event module card shells on tokens (contents D-3). tsc 0 / 0; node 747/747; export 0; RPC 253 identical; 164 renders; contrast 44 below threshold = 20 large-text labels + 24 D-3 contents.
- Next D: JF027-D1A-INDEPENDENT-REVIEW (review 64) at 73d674fe. Open: OQ-027D1A-1 (rebase onto S-HM-R), OQ-027D1A-ADD-1..3 (D-3 contents unreadable on light shells; persona popover; camera divider).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-add-20261016/TASK_RECORD_JF027_D01A_ADD.md (SHA-256 477DAFB1046105BCD7E1E01669DD8F35A2D733B9D3F82922B3AE90B8F9369235). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R2 Step 1 (AE track, 2026-10-16)

- Owner rulings before review 66 recorded verbatim: D-DEVIATION-P2A-R1, D-P2A-CHUNK-200, D-187-SEAT-BATCH, D-OQ027-P2A-R1-3..8.
- AE next checkpoint stays JF027-P2A-R1-INDEPENDENT-DELTA-REVIEW (review 66); P2a state unchanged. Micro-change (chunk 200) not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r2-20261016/BRIEF_P2A_R2.md (SHA-256 251B88247DAA4132277893C699F1CEB943A5DB38BB8B1C90680DE9C2C0469A4C). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r2-20261016/step1/OWNER_DECISIONS_RECORD_P2A_R2_START.md (SHA-256 6187B0112D43F528BEC5BCA7DDEFB239E143AEE85E4CD1F3847A0EBDA67AAB76)

# HANDOFF - JF-CLOSE-027 S-HM-R (repair of review 62) (2026-10-16)

- Status: S-HM -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (implementer only; PASS IS NOT CLOSURE). Mobile 6601fa05 (one commit on a73eb1f3).
- Repairs: R62-1: classifyUsernameFailure / notifErrorCode decide on codes; the derivation is rpc-error.ts usernameContractCode / businessCodeOf; scanner rule msg:alias (aliases, destructured message, element access, array / character text ops): 5 hits / 2 sites at a73eb1f3 -> 0; R62-2: the 12 OQ-027D0-4 surfaces: AUTH_REQUIRED / REFUSED / UNAVAILABLE / offline / empty distinct, typed sign-in return, retry, drafts kept, outage never 'no longer available' / 'invalid link'; R62-3: Event detail: 401 -> AsyncState signed_out with event_link {eventId, sessionId}; offline / unavailable split; missing id; R62-4: browser-globals.check.mjs nodeOnlyProcess: process only as process.env / typeof (also globalThis.process); 0 at both heads, 7 plants fail; R62-5: private-account-data.ts (5) / event-schema-v1.ts (3) throw RpcFailure(malformedRpcError(detail)); D-OQ027S-HM-1: host panel referrals: all Events of the selected Host, newest first, pages of 5 with Show more; no cap; D-OQ027S-HM-2: host-access-v3: error RpcError | null + errorClass + capabilityErrors; consumers decide on the class.
- Proofs: tsc: 0 (tsconfig.json) / 0 (tsconfig.nodom.json, 0 @types/node files); node tests: 773 / 773 (747 at a73eb1f3 + 26 in lib/s-hm-r-repair.test.mjs); 7 pre-existing test files edited, 0 cases removed; deno: 275 / 7 with --sloppy-imports, the same 7 failing at a73eb1f3 (both heads abort without the flag now); expo export: android + ios exit 0; lang: 6 / 6; 39 new keys x tr / en / de / es, 0 existing keys changed or removed; scanners: error-vocabulary 0 (msg:alias calibrated 5 / 2 sites -> 0), provenance 226 calls / 0 violations / 0 literals, throws 0, browser globals 0, process 0; rpc surface: 253 -> 253 identical (multi 256 -> 256), = recorded list; client table writes identical (13 kinds); renders: 130 (13 surfaces x 5 states x tr / en), 0 problems / 0 crash / 0 missing key; S-HM regression 168 / 0 crash (one expected difference: M-064 offline != 503); mutations: 46 / 46 caught, 23 families x 2 (run 1 at 6601fa05: 43 / 46, three pins strengthened, commit amended); bc2 / bc3: 2 / 2 (BC2 13 / 13 scenarios).
- Recorded (Owner, verbatim): D-OQ027R62-1, D-OQ027R62-2, D-SCOPE-IN-BRIEF, D-MOBILE-WORKTREES-S, D-R62-1, D-R62-2, D-R62-3, D-R62-4, D-R62-5, D-OQ027S-HM-1, D-OQ027S-HM-2.
- Open questions: OQ-027S-HM-R-1, OQ-027S-HM-R-2, OQ-027S-HM-R-3, OQ-027S-HM-R-4, OQ-027S-HM-R-5, OQ-027S-HM-R-6, OQ-027S-HM-R-7, OQ-027S-HM-R-8, OQ-027S-HM-R-9, OQ-027S-HM-R-10.
- Next (S track): JF027-S-HM-R-INDEPENDENT-DELTA-REVIEW (review 65): independent delta review of S-HM-R, Mobile a73eb1f3 -> 6601fa05 (one commit): R62-1 (msg:alias rule + classifyUsernameFailure / notifErrorCode on codes), R62-2 (the 12 OQ-027D0-4 surfaces M-046, M-051, M-020, M-018, O-004, O-020, O-028, X-002, M-031, M-056, M-001, M-044: AUTH_REQUIRED / REFUSED / UNAVAILABLE / offline / empty with distinct copy and a typed sign-in return), R62-3 (Event detail AUTH_REQUIRED with event_link), R62-4 (process only as process.env), R62-5 (malformedRpcError in the parse helpers), D-OQ027S-HM-1 (referral Events paged, newest first, no cap), D-OQ027S-HM-2 (structured Host-access errors). Platform read-only; Web unchanged by S. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-hm-r-20261016/TASK_RECORD_S_HM_R.md (SHA-256 E8DB7BDA2DA6C43FB05B90186FDED5749DBC7C324867EA5C61BA3156A41E6B23); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-hm-r-20261016.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R2 implemented (AE track, 2026-10-16)

- Web 357c35159d4ce17f5c47badc08e2663781eda6b6 (one commit on 7d9a715f, 4 files: api.ts constant + model / transaction tests + flows-r1). P2a stays REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE.
- Proofs on the commit: P2a flows 97/97 checks; R1 flows A-E 165/165 checks; flow A 137/137, 137/137, 137/137 in three runs (601-op move = 4 chunks, refusal at each chunk -> plan == pre-action, 600 -> 600 seats, one message, no history entry); 200-op saves ~1.9-2.1 s, no 5xx; suites green (0 removed); plant save path <= 500 ms.
- Open: OQ-027-P2A-R2-1 the brief file ends after "perf" (tail applied by analogy with P2a-R1); -2 stale comment model.ts:9; -3 seat-heavy saves ~10 ms/op until D-187-SEAT-BATCH; -4 multi-save inverse; -5 seats_add 500 seats/op unchanged.
- Next: JF027-P2A-R1-INDEPENDENT-DELTA-REVIEW (review 66; clean session, D-DEVIATION-P2A-R1): independent delta review of JF027-P2A-R1 + JF027-P2A-R2 at Web 357c3515 (parent 7d9a715f, its parent 5141c487) against review 63 (R63-1 .. R63-6), the Owner rulings D-R63-1, D-R63-2, D-R63-3, D-R63-4, D-R63-5, D-R63-6/7, D-OQ-R63-2, D-C02-P2B, D-DEVIATION-P2A-R1, D-P2A-CHUNK-200, D-187-SEAT-BATCH, D-OQ027-P2A-R1-3..8 and Platform 268f1745; OQ-027-P2A-R2-1..5 to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r2-20261016/TASK_RECORD_JF027_P2A_R2.md (SHA-256 0D989A5566B62470AA01AD390A3460D5A5D87D5D2CB610F44BCB8B026CA586D9)

# HANDOFF - JF-CLOSE-027 JF027-D1A-ADD2 Step 0 + 1 (D track, 2026-10-16)

- Four Owner decisions recorded verbatim (module card text colours in D-1a, persona picker themed in D-1a, camera divider -> D-3, ledger incident of the D-1a-ADD write). Build on d1a-mobile 73d674fe not yet recorded. D-1a stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW; next D = review 64. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-add2-20261016/step01/OWNER_DECISIONS_RECORD_D01A_ADD2_STEP01.md (SHA-256 4B117C6A06CA86A48A8F5B44FA8EB6B1972D23A14EFB5A216785079DB97DCA3E)

# HANDOFF - JF-CLOSE-027 independent review 65 of S-HM-R (2026-10-16)

- Verdict: CLOSED. 0 under the bars. Items: 1 PASS (msg:alias 5 -> 0, 15/15 own plants); 2 PASS (130/0 renders; own 67: drafts kept, 429 cooldown, M-056 same-exchange retry, signed-out 403 -> Sign in, restoring -> refused); 3 PASS; 4 PASS; 5 -1 PASS / -2 PARTIAL (R65-1); 6 PASS (own name-blind sweep 75/75 calibration, 0 outside the two exempt files); 7 PASS; 8 PASS (tsc 0 x2, node 773/773, export 0, lang 6/6 +39x4, RPC 253 identical, mutations 46/46, BC2 13/13 + BC3, regression 168 only M-064 offline, Deno 275/7 both heads); 9 rulings recorded. S-HM -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R65-1 (proposed P3, outside the bars): D-OQ027S-HM-2 consumers on the X-002 path read the structured Host-access error as a boolean, so the open outcome does not follow its class. Route: S-DE (with D-OFFLINE-DEFAULT / OQ-027S-HM-R-3: pass the RpcError, decide host_authority_unknown with asyncView), unless the Owner requires it before S-HM acceptance (OQ-027R65-1)
- R65-2 (proposed P4, outside the bars): O-004 / O-020 / O-028 / M-044 do not pass `answered`: a successful 0-row answer while the auth gate is network_unknown shows 'You're offline'. Route: S-DE (D-OFFLINE-DEFAULT: when the split becomes the default, set answered from the read in the shared hook)
- R65-3 (proposed P4, outside the bars): Regression-test gaps: the repo suite misses review-65 mutants of S-HM-R claims that hold today. Route: D-REVIEW-METHODS-COMMITTED: commit review 65's scenarios (scripts/harness/entry_r65.jsx groups SO / AN / HX / RP / DR / FP / RX / MI) or equivalent behaviour tests in the next S repair / S-DE
- R65-4 (proposed P4, outside the bars): msg:alias does not cover four derivation forms outside the brief's list. Route: scanner hardening with the next S repair (P4)
- R65-5 (proposed P4, outside the bars): Referral paging orders by starts_at only (no unique tiebreaker) with offset paging. Route: P4 (add .order('id') as a tiebreaker) with S-DE
- R65-6 (proposed P4, outside the bars): CreateEventScreen draft discard shows the raw server message and gates on its truthiness. Route: S-DE / AE P3 (create flow)
- Recorded (Owner, verbatim): D-DEVIATION-S-HM-R, D-OQ027S-HM-R-RULINGS.
- Open questions: OQ-027R65-1, OQ-027R65-2.
- G6 client minimum PROPOSED (not applied): Mobile >= a7e492d4.
- Next (S track): JF027-S-HM-OWNER-ACCEPTANCE: Owner acceptance of S-HM (review 65 CLOSED: S-HM-R, Mobile a7e492d4; Platform 268f1745 / Web read-only), with OQ-027R65-1 (R65-1 P3: the X-002 path reads the structured Host-access error as a boolean - carry to S-DE with D-OFFLINE-DEFAULT, or require first) and OQ-027R65-2 (D-REVIEW-METHODS-COMMITTED: review 65 scenarios / missed mutants R65-3 and the msg:alias boundary forms R65-4 as repo tests), and the G6 client-minimum proposal Mobile >= a7e492d4 (Web cabcc40a unchanged; not applied). Then S-DB per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review65-20261016/INDEPENDENT_REVIEW_65.md (SHA-256 A00FDFC2AFB8BA8F5863AEF9A9074A5372A27F18CCEE4840AFEF6F2AE48F445A); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review65-20261016.

# HANDOFF - JF-CLOSE-027 JF027-D1A-ADD2 implemented (D track, 2026-10-16)

- Mobile d1a-mobile 8adc089e (one commit on 73d674fe): Event module card text colours on tokens, persona picker on tokens. tsc 0 / 0; node 747/747; lang 6/6; export 0; RPC 253 identical; behaviour surface identical; 168 renders; contrast: only the 20 accepted large-text labels + 10 D-3 icon glyphs below threshold.
- Next D: JF027-D1A-INDEPENDENT-REVIEW (review 64) at 8adc089e; review 64 also verifies the D-1a-ADD ledger restoration (D-LEDGER-INCIDENT-D1A-ADD). Open: OQ-027D1A-1 (rebase onto S-HM-R), OQ-027D1A-ADD2-1..n.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-add2-20261016/TASK_RECORD_JF027_D01A_ADD2.md (SHA-256 4575138D719FBBAD8FA16E029FCC1645B5618E52822057BAC95FDC5B0A4333F0). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-D1A-RB Step 0 + 1 (D track, 2026-10-16)

- Five Owner decisions recorded verbatim (fills behind text -> D-3 CARRIED list, two icons mapped in D-1a-RB, reading of D-OQ027D1A-ADD-1 confirmed, dark non-text card colours -> D-3, D-D1A-RB rebase onto Mobile a7e492d4). Rebase not yet recorded. D-1a stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW; next D = review 64. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-rb-20261016/step01/OWNER_DECISIONS_RECORD_D01A_RB_STEP01.md (SHA-256 1EC7398DFC630599C0FB45EC692AD0F4A333F8D7D6B821112E06B5176FE0E239)

# HANDOFF - JF-CLOSE-027 independent delta review 66 of JF027-P2A-R1 + R2 (AE track, 2026-10-16)

- Verdict: REPAIR_REQUIRED (R66-1, R66-5, R66-3, R66-2, R66-6). Items 1, 2, 4-7, 9 pass (9: flow F host-bound), 8 not met on the reviewer host without regression, 3 and 10 fail. P2a -> REPAIR_REQUIRED.
- R66-1 (proposed P2, repair): Network loss mid-transaction leaves a silent partial plan: no revert, no 'yarım kalan' entry, the editor is replaced by a false 'değişiklik kaydedilmedi' page. Repro: probe S1a (r66_probes.mjs netdrop): 600-seat Parter A, ArrowRight (601 ops = 200+200+200+1); Playwright aborts save call 3 and every REST call for 4 s. Server after: Parter A x 240 -> 241, 399 / 600 seats moved; screen: ap-load-error 'Sunucuya ulaşılamadı; değişiklik kaydedilmedi. Biraz sonra tekrar deneyin.'; after reload: undo 'Geri al (Ctrl+Z)' disabled, no message. Shots S1a_during_drop / S1a_network_back / S1a_after_reload.
- R66-5 (proposed P2, repair): A resize queued behind moves of the same area silently discards those moves (absolute target from the stale on-screen box). Repro: probe I3e vs I3f (r66_probes.mjs resizequeue): Parter C, 3 x ArrowDown with saves held 800 ms, then drag handle ap-handle-3 by +20 / +40 px. Rapid: y 280 -> 280 (3 moves lost), h 130 -> 164, no message. Sequential: y 280 -> 283, h 130 -> 164. First seen in the I3b / I3c trace (a corner click grabbed the handle: Parter B lost a -10 move, Parter C a -1).
- R66-3 (proposed P3, repair): The client revert overwrites a concurrent writer's change to the same area (lost update for the other tab, silent on both sides). Repro: probes S2a-S2c (r66_probes.mjs tabs; second pass probes2): tab A moves 600-seat Parter A (chunk 2 held 12 s); after A's chunk 1 lands, tab B re-reads and saves. S2a (B moves Parter C): B kept, A reverted - PASS. S2b (B renames Parter A 'Parter A B-tab', save[1] -> 200): final name 'Parter A'. S2c (B moves Parter A down, 601 ops -> 200 each): final y 110 (B's move gone).
- R66-2 (proposed P3, repair): The executor's follow-up 'block' save is not cut by MAX_OPS_PER_SAVE: > 200 ops per save; > 500 blocked seats in one step can never be applied. Repro: probes S5a / S5b (r66_probes.mjs blocked): 600-seat Parter A, 250 / 600 seats blocked through save_event_area_plan_v1 as the owner, Duplicate in the inspector. S5a: save[1], save[20], save[250] -> all 200 (copy made). S5b: save[1], save[20], save[600] -> 400 INVALID_EVENT_LAYOUT_AREA, revert save[1]; 'Değişiklik tamamlanamadı; plan önceki hâline döndürüldü.'
- R66-6 (proposed P3, repair): A queued action's failure message is cleared by the next successful action: in a rapid sequence a failed action leaves no trace. Repro: probes6 I3b (rapid phase 17:09-17:11 UTC): 7 saves answered 500 / 57014 (host statement timeout; gateway log), the run ended with 'no message' and the final plan differed from the sequential replay by exactly those actions; probes7 I3c trace: saves 23 / 24 / 31 -> 57014, the deltas of those three actions are the whole difference. (Clean run probes8: 0 failures, rapid == sequential.)
- R66-4 (proposed P4, observation): Observation: after an ambiguous failure (committed, answer lost) the UNAVAILABLE copy says 'değişiklik kaydedilmedi' although the re-read shows the change applied; the applied change has no undo entry. Repro: probe S1e: answer of a single-call move of Parter C lost after the server committed it: server x +1, UI revision == server revision, message 'Sunucuya ulaşılamadı; değişiklik kaydedilmedi. …', undo unchanged. For multi-call actions the inverse is computed from the re-read, so a committed chunk is reverted too (S1d PASS).
- R66-7 (proposed P4, observation): Observation (harness): a world reset can leave GoTrue exited (it starts before the recreated database accepts connections, fatal); AP_HEALTH only polls, so the flow then fails at login. Repro: flows-r1 run 3 at 16:04 UTC: jf027r66-auth 'running db migrations ... failed to connect', Exited (1); health 502 until restarted. Reviewer lib.sh waitup now restarts exited auth / storage / rest (scripts/stack/lib.sh). Run 3 was repeated as run 3b (137 / 137).
- Recorded (Owner): D-OQ027-P2A-R2-1, D-OQ027-P2A-R2-2, D-OQ027-P2A-R2-5.
- Open questions: OQ-R66-1: rate R66-1 and R66-5 P2 (reviewer) or P1 / P3. Reviewer recommends P2. | OQ-R66-2: R66-3 policy until migration 187: keep a concurrent change and fall to "yarim kaldi" naming the conflict (recommended) or overwrite. | OQ-R66-3: item 8 on a shared host: accept a same-stack head-vs-base comparison as the perf gate, or name a reference host. Reviewer recommends the comparison plus D-187-SEAT-BATCH. | OQ-R66-4: R66-2: chunk the block save now (recommended) or carry blocked flags in seats_add with migration 187.
- Next: JF027-P2A-R3-REPAIR: repair of review-66 findings R66-1, R66-5, R66-3, R66-2, R66-6 in the Web area editor at 357c3515 (fresh implementer session): keep the editor and finish the transaction (revert or partial entry) when the re-read after a failed call fails (R66-1); rebase a resize on the latest plan (R66-5); do not overwrite a concurrent change in the revert (R66-3, OQ-R66-2); cut the blocked-seat save by MAX_OPS_PER_SAVE (R66-2); keep failure messages of queued actions (R66-6); then an independent delta review in a clean session. Owner rates R66-1..7 and OQ-R66-1..4. No flag change. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review66-20261016/INDEPENDENT_REVIEW_66.md (SHA-256 CDC4D4531329F1EABE4B0FE17CF242ED120AEA8A24B317DD60A28EF9804A2AED); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review66-20261016.

# HANDOFF - JF-CLOSE-027 JF027-D1A-RB implemented (D track, 2026-10-16)

- Mobile d1a-mobile f8d72d4d = one commit on a7e492d4 (S-HM-R). rebased onto a7e492d4 (squash); tsc 0 / 0; node 786/786; lang 6/6; export 0; scanners 0; RPC 253 identical; S-HM-R 130 class renders 0 problems; S-HM regression 168 as S-HM-R; D-1a 168 renders 0 problems; contrast = 28 accepted large-text labels + 10 D-3 icon glyphs.
- Next D: JF027-D1A-INDEPENDENT-REVIEW (review 64) at f8d72d4d (rebased); also verifies the D-1a-ADD ledger restoration; D-3 CARRIED list in the record. Open: OQ-027D1A-RB-1 (offline_body copy), -2 (D-S-HM-OWNER-ACCEPTANCE not yet in the ledger), -3 (six extra icon mappings).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-rb-20261016/TASK_RECORD_JF027_D01A_RB.md (SHA-256 872230105AEB88C182ACBFC5C526952C6DC74C252CED58A96A50733C913CE375). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R3 Step 1 (AE track, 2026-10-16)

- Owner rulings for the repair of review 66 recorded verbatim: D-R66-1, D-R66-5, D-R66-2, D-R66-3, D-R66-6, D-R66-4, D-R66-7, D-P2A-ATOMICITY-BAR, D-187-SCOPE, D-SUBAGENT-LIMIT.
- AE next checkpoint stays JF027-P2A-R3-REPAIR; P2a state unchanged (REPAIR_REQUIRED). Repair not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r3-20261016/BRIEF_P2A_R3.md (SHA-256 343773F482B32E061B87EA27A41DF01E9BC4347A4A777E18236CFCD8D908A19F). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r3-20261016/step1/OWNER_DECISIONS_RECORD_P2A_R3_START.md (SHA-256 38E111102A19334C4F33338B324ACDDC1A6A8486DB7834CF5BDDEC817764B87C)

# HANDOFF - JF-CLOSE-027 review 64 (D-1a independent review, D track, 2026-10-16)

- Outcome REPAIR_REQUIRED at d1a-mobile f8d72d4d: R64-1 (P3) M-044 session row truncates end time / status at 320 px and a large font; R64-2 (P4) D-3 list missing four icon glyphs; R64-3 (P4) Venue offering title at narrow widths; R64-4 (P4) RB-drawn states not rendered in both modes.
- Holds: behaviour == a7e492d4 except recorded exceptions; rebase integrity; tokens == spec; S-HM-R 130 / 168; scanners 0; RPC 253; ledger add-key only incl. the D-1a-ADD restoration; tsc 0/0, node 786/786, lang 6/6, expo export 0.
- Next D: JF027-D1A-R1 (repair), then a focused re-review. D-OQ027D1A-RB-1 / -3 recorded verbatim. Open: OQ-R64-1..4.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review64-20261016/INDEPENDENT_REVIEW_64.md (SHA-256 D9FA362473289DF061C7E1C1236148C1C2D862E391B5FB9280CC691F3839CBA7). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R3 implemented (AE track, 2026-10-16)

- Web 60e406efc1ead099bf2f42a7080d1497150f4bf6 (one commit on 357c3515, 11 files changed, 602 insertions(+), 58 deletions(-)). P2a -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE. No sub-agents.
- Proofs on the commit: flows.mjs 9/9 (97/97 checks); flows-r1 F-K F 9/9, G 12/12, H 5/5, I 7/7, J 7/7, K 7/7; flow A 137/137, 137/137, 137/137 in three runs (run 1 A 135/137: host 57014 on an uninjected chunk, kept, not counted); suites green (vitest 639 + 11, 0 removed); plant save path <= 500 ms; visual diff equal to review 66.
- Behaviour note: a network-class failure mid-action now ends "yarim kaldi" + undo (or done / not saved per the re-read), not an automatic revert (D-R66-1; OQ-027-P2A-R3-1). Open: OQ-027-P2A-R3-1..6.
- Next: JF027-P2A-R3-INDEPENDENT-DELTA-REVIEW (review 68; clean session): independent delta review of JF027-P2A-R3 at Web 60e406ef (parent 357c3515) against review 66 (R66-1..7) and the Owner rulings D-R66-1, D-R66-5, D-R66-2, D-R66-3, D-R66-6, D-R66-4, D-R66-7, D-P2A-ATOMICITY-BAR, D-187-SCOPE, D-SUBAGENT-LIMIT; measures R66-1..7 and regression (D-P2A-ATOMICITY-BAR: further multi-call / concurrency edge cases are rated and routed to migration 187, not blocking while the flag is off); OQ-027-P2A-R3-1..6 to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r3-20261016/TASK_RECORD_JF027_P2A_R3.md (SHA-256 BF43D5B981E721C6E3A8D74141B5AC8FEE7F43106E1CB2B38F0325784D3B1EF6)

# HANDOFF - JF-CLOSE-027 S-HM Owner acceptance + S-DB implemented (2026-10-16)

- Recorded (Owner, verbatim): D-S-HM-OWNER-ACCEPTANCE, D-OQ027R65-1, D-OQ027R65-2, D-G6-CLIENT-MINIMUMS-4, D-WEB-WORKTREES, D-S-DB-SCOPE. S-HM -> ACCEPTED_BY_OWNER. G6 client minimums Web cabcc40a / Mobile a7e492d4.
- S-DB: Web 7c26145 (sdb-web, on 60e406e). Web 60e406e -> 7c26145 (one commit, 214 files, rebased onto final-integrated-web-v1 60e406e; written on 357c3515): Dashboard structured error model (one parser src/lib/rpc-error.ts + business-codes.ts), D-TIMEOUT-POLICY (151 RPC flags), D-SESSION-SETTLE 12.0 s (base 25.6 s / never), offline state, guards show read failures, one ?next sign-in return, Host workspace under /host (OQ-027S-2..5), D-LANG-TEST on the Dashboard, the 17 S_PLAN S-DB rows, F-031 U1 (interim) / U5, D-018, R50-3, OQ-F031-2 re-proven on the full chain; scanners 104 / 101 / 7 / 0 / 2 at 357c3515 -> 0 outside the AE-owned files (their 12 / 7 / 3 / 0 / 2 pinned and routed); renders 1028 / 0 problems; mutations 41 / 41.
- Open questions: OQ-027S-DB-1, OQ-027S-DB-2, OQ-027S-DB-3, OQ-027S-DB-4, OQ-027S-DB-5, OQ-027S-DB-6, OQ-027S-DB-7, OQ-027S-DB-8, OQ-027S-DB-9, OQ-027S-DB-10, OQ-027S-DB-11, OQ-027S-DB-12, OQ-027S-DB-13.
- Next (S track): JF027-S-DB-INDEPENDENT-REVIEW (review 67): independent review of S-DB (Web 60e406e -> 7c26145, one commit in sdb-web, written on 357c3515 and rebased onto final-integrated-web-v1 60e406e; Platform 268f1745 / Mobile a7e492d4 read-only): the Dashboard error model (the one parser src/lib/rpc-error.ts + business-codes.ts, timeouts, D-SESSION-SETTLE, offline), guards, sign-in return, /host routes (OQ-027S-2..5), D-LANG-TEST on the Dashboard, the 17 S_PLAN S-DB rows, U1 / U5, D-018, R50-3, the OQ-F031-2 re-proof, the ported scanners (0 outside the AE-owned files), with OQ-027S-DB-1..13 (incl. the sub-agent deviation, OQ-027S-DB-13). Then Owner acceptance of S-DB; then S-PW (+184) per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-db-20261016/TASK_RECORD_S_DB.md (SHA-256 98DBF9CA0D56C3BF2F594A4B46625689DAC763BB6DE3A6E3A1BBFA804F3180E7); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-db-20261016.

# HANDOFF - JF-CLOSE-027 JF027-D1A-R1 Step 0 + 1 (D track, 2026-10-16)

- Eight Owner decisions recorded verbatim (R64-1 / R64-3 layout, R64-2 D-3 list + full-scroll contrast, R64-4 render evidence, D-TRUNCATION, D-NARROW-GATE, brief deviation, offline body). Repair not yet recorded. D-1a stays REPAIR_REQUIRED; next D = JF027-D1A-R1. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-r1-20261016/step01/OWNER_DECISIONS_RECORD_D1A_R1_STEP01.md (SHA-256 B69B8CF2F707171467638F9C257C99374F6EDDFF85F8A669ED64E0F8401B6529)

# HANDOFF - JF-CLOSE-027 independent delta review 68 of JF027-P2A-R3 (AE track, 2026-10-16)

- Verdict: REPAIR_REQUIRED. Items 1-5, 7 and 8 pass; item 6 fails on R68-1 (P3, repair); R68-2 (P3) is routed to migration 187; X3 passes. P2a -> REPAIR_REQUIRED.
- R68-1 (proposed P3, repair): A lost answer on the revert save ends 'yarım kaldı' with a stuck, no-op undo entry although the re-read equals the pre-action plan Repro: r68_probes.mjs group x, probe X1: 601-op move of Parter A (grown to 600 seats); proxy rules [{fn: save_event_area_plan_v1, nth: [2], action: 'stale'}, {fn: save_event_area_plan_v1, nth: [3], action: 'commit-reset'}]: chunk 2 refused (400 EVENT_LAYOUT_REVISION_CONFLICT), the client's revert (save 3, 200 ops) committed by the server and its connection reset. Result: server plan == pre-action (diff 0); notice outcome 'partial', diff 0, 'Değişiklik yarım kaldı. Geri al ile önceki hâle dönebilirsin.'; undo 'Geri al: yarım kalan Taşı (Parter A)'; clicking it sends 0 calls and the entry stays, so the earlier entry 'Sıralar (Parter A)' can no longer be undone. Evidence out/probes3/PROBES_s1_x.json.
- R68-2 (proposed P3, routed to migration 187 (idempotent save: request key / replayed answer)): A browser re-send of a committed save (HTTP/1.1 retry after a connection reset) is refused as a revision conflict; the client says 'redo your change' for an applied change and records no undo entry Repro: r68_probes.mjs group x, probe X2: single-call move of Parter C; rule {fn: save_event_area_plan_v1, nth: [1], action: 'commit-reset-resend'}: the server commits (revision 7 -> 8), the connection is reset, Chrome re-sends the same POST on another pooled connection and the server refuses it (400 P0001 EVENT_LAYOUT_REVISION_CONFLICT). Result: Parter C moved once (x 530 -> 531); notice 'Plan bu arada başka bir yerde değişti; güncel hâli yüklendi. Değişikliğinizi tekrar yapın.'; undo empty. Evidence out/probes2/PROBES_s1_f5_s2_s3_s5_x_perf.json.
- Recorded (Owner): D-OQ-R3-1 and the OQ-027-P2A-R3-2..6 routing.
- Review methods not yet repo tests (D-REVIEW-METHODS-COMMITTED, for the Owner): M1 network-hop fault injection by a proxy (r68proxy.mjs): connection reset before the server, commit-then-reset, gateway 5xx with an HTML body, commit-then-5xx, outage window (every REST / auth call 503 for N ms), offline window (every REST / auth connection reset for N ms), stale expected revision, delay. flows-r1.mjs injects only through a Playwright page route and the review-63 gateway; no repo test exercises the browser network stack itself | M2 a browser HTTP/1.1 re-send of a committed save after a connection reset (X2, commit-reset-resend) and the re-send suppression such a harness needs (retry-dropped) | M3 a lost answer on the client's revert (inverse) save after a 4xx refusal (X1) | M4 an action queued behind a network-class partial: the partial notice is kept through the queued success, history order, two undos restore (X3) | M5 5xx variants of flows F / G: outage window (F5), committed chunk answered by a gateway 502 (F5c), last chunk committed + 502 -> done (G5) | M6 the review-66 S-probes under D-OQ-R3-1 as repo flows: S1b (503 on chunk 3), S1c (reset of chunk 3 only), S1d (chunk 3 committed, answer lost) -> partial + undo; S2a / S2c (tab B changes another area / the same area's geometry) vs tab A's revert; S3a-c (inverse > 200 ops refused in its 2nd / 3rd save); S5a (250 blocked seats). flows-r1 covers S1a (F), S2b (I), S5b (J), S1e (G) only | M7 test-name comparison base vs head (vitest JSON reporter + node --test spec names; test_names.py)
- Open questions: OQ-R68-1: the brief names review-66 probes 'S2-S9'; review 66 defines S1a-e, S2a-c, S3a-c and S5a-b only (no S4, S6-S9). Every existing one was re-run. Confirm nothing else was meant. | OQ-R68-2: rate R68-1 (reviewer: P3, repair in a P2a-R4 client pass: a two-fault path, no plan data loss, but a false message under D-R66-1 plus a stuck undo entry that blocks the earlier history). | OQ-R68-3: rate R68-2 (reviewer: P3, routed to 187 with an idempotent save key); is the interim client check (re-read vs target on a conflict with nothing applied) wanted in P2a-R4? | OQ-R68-4: S2a observation: under D-R66-3 a concurrent change to ANOTHER area now also makes tab A's revert refuse (partial + conflict message) where review 66 saw a clean revert; its partial undo is OQ-027-P2A-R3-2 (routed to 187). Confirm this is the intended policy.
- Next: JF027-P2A-R4-REPAIR: repair of review-68 finding R68-1 in the Web area editor at 60e406ef (fresh implementer session): a revert whose answer was lost is decided by the re-read (diff 0 -> 'reverted', no entry), no partial entry with an empty inverse, an entry whose undo has no steps is settled; commit the review-68 methods the Owner selects (D-REVIEW-METHODS-COMMITTED); then an independent delta review in a clean session. R68-2 routed to migration 187; the Owner rates OQ-R68-1..4. No flag change. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review68-20261016/INDEPENDENT_REVIEW_68.md (SHA-256 5014E8BF42224D0CB9964347628A3717CBA51321EB720939A956321B96DF2C14); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review68-20261016.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R4 Step 1 (AE track, 2026-10-16)

- Owner rulings for the repair of review 68 recorded verbatim: D-R68-1, D-R68-2, D-OQ-R68-1, D-OQ-R68-4, D-REVIEW-METHODS-COMMITTED-R68.
- AE next checkpoint stays JF027-P2A-R4-REPAIR; P2a state unchanged (REPAIR_REQUIRED). Repair not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r4-20261016/BRIEF_P2A_R4.md (SHA-256 08417BDF0834173ECD346F5007420D8B373CF7A102D837C06DEF7E890A7E2BE9). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r4-20261016/step1/OWNER_DECISIONS_RECORD_P2A_R4_START.md (SHA-256 7CA224539A1ED24BD4B85DCC51B71ADA2A8AD4CF3E90D21EF646E04ACD7BD40D)

# HANDOFF - JF-CLOSE-027 independent review 67 of S-DB (2026-10-16)

- Verdict: REPAIR_REQUIRED. Items: 1: PASS; 2: PASS; 3: PASS (R67-7 P4: two loosened regexes); 4: PASS (R67-8 P4); 5: FAIL: R67-1 (2 message-text decisions outside the exempt files, D-CLIENT-ERROR-CLASS-2); 6: PASS (R67-6 P4: INVALID_TICKET_STATUS_<s> Dashboard-only); 7: PASS with R67-2 (P3), R67-4 (P3), R67-5 (P3); 8: PASS with R67-3 (P3); 9: PASS; 10: PASS (R67-9 P4); 11: PASS on states (R67-10, R67-12 P4); 12: PASS (reproduced); 13: 14 / 16 killed; 14: listed (OQ-R67-4).
- R67-1 (P3, blocking): Two message-text decisions outside the exempt files, missed by the committed vocabulary scanner. Route: S-DB repair (JF027-S-DB-R)
- R67-2 (P3): A dead session stays stored when the logout request has no answer; a reload of sign-in loops back to the protected page. Route: S-DB repair (or S-DE with D-OFFLINE-DEFAULT)
- R67-3 (P3): Host Staff with web_dashboard still land on the Host overview through `/` and through the single-Host /host open. Route: S-DB repair or Owner clarification (OQ-R67-3)
- R67-4 (P3): Sidebar capability-failure notice reads the structured error as a boolean (fixed 'unavailable' + Retry for 401 / 403). Route: S-DE (with the R65-1 carry) or S-DB repair
- R67-5 (P3): A table read that never answers reaches UNAVAILABLE only after ~67 s (postgrest-js retries the aborted GET three times). Route: Owner (OQ-R67-2), then S-DE / Mobile parity
- R67-6 (P4): Classifier parity: the Dashboard-only INVALID_TICKET_STATUS_<status> legacy mapping. Route: S-DE / Mobile parity
- R67-7 (P4): Two edited tests loosened beyond their reason (alternations that still accept the removed form). Route: S-DB repair
- R67-8 (P4): The record's test-name diff counts unique names and does not list 11 renamed parameterized cases. Route: record hygiene
- R67-9 (P4): Copy rulings on touched pages: GL-18 TR term and GL-25 on the Tickets page. Route: S-DE / D copy pass
- R67-10 (P4): Offline after the shell: opening a not-yet-loaded page reloads into the browser's offline page (pre-existing). Route: S-DE (D-OFFLINE-DEFAULT)
- R67-11 (P4): Hygiene: ProGuard is imported but guards no route; each guard read is sent twice on load. Route: S-DE
- R67-12 (P4): Render notes: Staff surfaces overflow at 390 px (pre-existing); five loading states have no status marker. Route: S-DE
- R67-13 (P4): Regression-test gaps: two review-67 mutants survive the full Dashboard suites. Route: S-DB repair (OQ-R67-4)
- Open questions: OQ-R67-1..4.
- Next (S track): JF027-S-DB-R: S-DB repair of review 67 (REPAIR_REQUIRED): R67-1 (D-CLIENT-ERROR-CLASS-2: message-text decisions in dashboard/src/lib/passwordChange.ts:31-41 and participationStatus.ts:88-92, plus the two shapes as vocabulary-scanner plants), with the Owner routing of R67-2..5 (P3) and OQ-R67-1..4; then an independent delta review. Web 7c26145f is the base; Platform 268f1745 / Mobile a7e492d4 read-only. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review67-20261016/INDEPENDENT_REVIEW_67.md (SHA-256 95C49A77F02F7D0B12C884E6A9FBD85580CD5A3312600006C31205F6A0D02752); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review67-20261016.

# HANDOFF - JF-CLOSE-027 JF027-D1A-R1 implemented (D track, 2026-10-16)

- Mobile d1a-mobile 62827927 = one commit on f8d72d4d. Layout only: session row (name / time range / badge wrap), Venue offering button wraps; D3_CARRIED_LIST + D3-I3..I6; render harness extended per D-NARROW-GATE (390x844 + 320x568, text 1.0 + 1.3, both modes, full-scroll contrast + truncation gate).
- Proofs: tsc 0/0 (tsconfig + nodom); node 788/788 pass (0 titles removed, +2 vs f8d72d4d); lang 6/6; tokens + D0 14/14 (both modes); scanners 0 (base + head); RPC surface 253 (0 missing / 0 extra); behaviour surface 0 changes in 38 files; expo export android + ios exit 0; web build == commit; narrow gate 800 shots (390x844 / 320x568 x text 1.0 / 1.3 x light / dark): 0 truncation failures, 0 contrast failures outside D3_CARRIED_LIST, 0 exceptions / missing keys / missed actions; negative control at f8d72d4d: 48 truncation failures (R64-1) + "Masa rezervasyonu" clamp (R64-3); visual diff 44 pairs, both modes; S-HM-R 130 / 0 problems; S-HM regression 168 with only the 4 expected M-064 flags.
- Next D: JF027-D1A-R1-INDEPENDENT-DELTA-REVIEW (review 69). Open: OQ-D1A-R1-1 (S track): reset-password link-exchange views (exchange_unavailable / offline / expired) stay on "restoring" on web - useLocalSearchParams returns a new object each render, so the effect re-runs and cancels its first exchange (in the code since 2f3d1fe; behaviour, not fixed here; native unverified); painted only on a labelled harness variant; OQ-D1A-R1-2: the session row now reads name, then time range (the spec artboard shows the time above the name); D-R64-1 "moves to its own line under the name" applied; OQ-D1A-R1-3: names cut after the line limit (allowed by D-TRUNCATION): tab labels Fotoğraflar / Etkinlikler (D-T1 carried), the Settings / persona email (ListRow value 1 line), the M-044 en subtitle at 320 x 1.3; OQ-D1A-R1-4: the D-1a session-badge pin (maxWidth 96, flexShrink 1) is superseded by D-R64-1 (badge flexShrink 0, never narrowed); the pin test was updated; OQ-D1A-R1-5: the full-scroll sweep adds 0 nodes on react-native-web (all scroll content is in the DOM); it stays as the D-R64-2 full-height measurement; OQ-D1A-R1-6: evidence folder d-01a-r-20261016 renamed by the brief to d-01a-r1-20261016 (applied).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01a-r1-20261016/TASK_RECORD_JF027_D1A_R1.md (SHA-256 D950C62E139F3CF2A0F800B91E5E76DFBA7FB1816079997BA01514FECAA4FA5F). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-P2A-R4 implemented (AE track, 2026-10-16)

- Web d122e4fd298fadba1ecaa48d9429ea8cb1ba9eb7 (one commit on 60e406ef, 4 files changed, 290 insertions(+), 7 deletions(-)). P2a -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE. No sub-agents.
- Proofs on the commit: flows.mjs 9/9 (97/97 checks); flows-r1 A-N 240/240 checks (L / M / N L 8/8, M 12/12, N 8/8); flow A 137/137, 137/137, 137/137 in three runs; negative control on 60e406ef: L 4/8, M 1/5; suites green (vitest 641 + 11, 0 removed by test-names.mjs); plant save path <= 500 ms; visual diff equal to review 68.
- Open: OQ-027-P2A-R4-1..3 (record).
- Next: JF027-P2A-R4-INDEPENDENT-DELTA-REVIEW (review 70; clean session): independent delta review of JF027-P2A-R4 at Web d122e4fd (parent 60e406ef) against review 68 (R68-1; R68-2 interim) and the Owner rulings D-R68-1, D-R68-2, D-OQ-R68-1, D-OQ-R68-4, D-REVIEW-METHODS-COMMITTED-R68; flows-r1 L / M / N and e2e/area-plan/test-names.mjs re-run; regression per D-P2A-ATOMICITY-BAR (further multi-call / concurrency edge cases rated and routed to migration 187); OQ-027-P2A-R4-1..3 to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2a-r4-20261016/TASK_RECORD_JF027_P2A_R4.md (SHA-256 5921BDFE270A1E91AF784AC992583DF06A80A3C54375696DEB78988D2D4DFFD2)

# HANDOFF - JF-CLOSE-027 S-DB-R implemented (2026-10-16)

- Recorded (Owner, verbatim): D-R67-1, D-R67-2, D-R67-3, D-OQ-R67-3, D-R67-4, D-R67-5, D-OQ-R67-2, D-R67-P4, D-OQ-R67-1, D-OQ-R67-4, D-OQ-SDB-COLD-OFFLINE.
- S-DB-R: Web 307bcd26 (sdb-web). R67-1: passwordChange.ts / participationStatus.ts decide through the one parser (code / status / class), both shapes are msg:alias plants (vocabulary scanner extended: conditional alias, lookups, aliased helpers) and review 67's type-checker sweep is a repo test (0 untriaged); R67-2: the stored session is removed when logout gets no answer / 5xx, sign-in never loops back; R67-3: Staff with dashboard access land on /staff/work from / and direct /host; R67-4: class-specific sidebar capability notice; R67-5: 15 s per read incl. postgrest-js re-sends (never-answering table read 15.4 s, was 67.5 s); R67-13 tests + R67-7 regexes. Node 613 -> 622, vitest 752 -> 780 (+11 skipped), 0 removed; mutants 13/13.
- S-DB -> REPAIR_IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. No Owner acceptance; G6 unchanged.
- Open questions: OQ-027S-DB-R-1, OQ-027S-DB-R-2, OQ-027S-DB-R-3, OQ-027S-DB-R-4, OQ-027S-DB-R-5.
- Next (S track): JF027-S-DB-R-INDEPENDENT-DELTA-REVIEW (review 71): independent delta review of S-DB-R (repair of review 67; Web sdb-web: S-DB 7c26145 rebased onto final-integrated-web-v1 d122e4fd as 50ad3704, then the one S-DB-R commit 307bcd26; Platform 268f1745 / Mobile a7e492d4 read-only): D-R67-1 (passwordChange.ts / participationStatus.ts through the one parser; both shapes as msg:alias plants; review 67's type-checker sweep committed as type-checker-sweep .mjs + test), D-R67-2 (stored session removed when logout has no answer; sign-in never loops back), D-R67-3 / D-OQ-R67-3 (Staff land on /staff/work from / and direct /host), D-R67-4 (class-specific sidebar capability notice), D-R67-5 / D-OQ-R67-2 (15 s per read incl. postgrest-js re-sends), D-R67-P4 (LoginPage ?next and EventOwnerGuard way back pinned; two regexes tightened), with OQ-027S-DB-R-1..5. Then Owner acceptance of S-DB; then S-PW (+184) per D-027S-ORDER. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-db-r-20261016/TASK_RECORD_S_DB_R.md (SHA-256 4B4F00BD5D8D19231B31EE4DDB226DD6084C5046A5CBCCB7244EC777BE330DA9); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-db-r-20261016.

# HANDOFF - JF-CLOSE-027 independent delta review 70 of JF027-P2A-R4 (AE track, 2026-10-17)

- Verdict: CLOSED. Items 1-8 pass. R68-1 is repaired per D-R68-1 / D-OQ-R4-1 and the D-R68-2 interim holds (flows L / M / N and probes X1 / X2 / X3 with the reviewer's own network-hop injection, Chrome's own re-send for X2); the 60e406ef negative control fails X1 and X2 as review 68 found. Findings R70-1 (P4, test-names.mjs counts unique vitest names; routed to P2b) and R70-2 (P4, a re-send refusal of a middle chunk makes the auto-revert refuse; routed to 187) do not block. P2a -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R70-1 (proposed P4, routed to P2b (with the reviewer methods M1 / M2 / M5 / M6, D-REVIEW-METHODS-COMMITTED-R68)): The committed M7 tool test-names.mjs keys vitest results by unique 'file :: full name': removing one copy of a duplicated test name is reported as PASS Repro: Both bound runs hold two duplicated vitest names (src/lib/privateAccountData.test.ts: 'malformed contact undefined is an error, never an empty default' and 'malformed address response null is an error, never an empty list', 2x each): base 650 assertions / 648 keys, head 652 / 650 (out/clients/VITEST_DUPLICATE_NAMES.txt). Remove one copy from the head VITEST.json (651 assertions) and run `node e2e/area-plan/test-names.mjs <head VITEST.json> <edited VITEST.json>`: 'vitest removed 0 ... RESULT PASS', exit 0 (out/clients/R70_1_SYNTHETIC_REMOVAL.txt). A status change of one copy is likewise invisible.
- R70-2 (proposed P4, routed to migration 187 (idempotent save key; D-R68-2, D-187-SCOPE, D-P2A-ATOMICITY-BAR)): A middle chunk committed whose browser re-send is refused (conflict): the D-R68-2 interim check does not apply (not the target), and the auto-revert is sent with the revision the client saw, so the client's own committed chunk makes the server refuse the revert Repro: r70_probes.mjs group y, probe Y1: the 601-op move of Parter A (600 seats); proxy rule {fn: save_event_area_plan_v1, nth: [2], action: 'commit-reset-resend'}. Calls: save[200] -> 200; save[200] committed by the server (200), connection reset; Chrome's re-send -> 400 EVENT_LAYOUT_REVISION_CONFLICT; the revert save[200] -> 400 EVENT_LAYOUT_REVISION_CONFLICT. Result: one notice outcome 'partial' (data-code EVENT_LAYOUT_REVISION_CONFLICT, diff 1), visible text 'Değişiklik yarım kaldı. Geri al ile önceki hâle dönebilirsin.'; undo entry 'Geri al: yarım kalan Taşı (Parter A)'; its undo (save[200] -> 200 x2) restores the pre-action plan with 600 seats. Evidence out/probes/PROBES_s1_s2_s3_s5_x_y_perf.json (Y1, 10/10).
- Recorded (Owner, as worded in the brief): D-OQ-R4-1, D-OQ-R4-2, D-OQ-R4-3.
- Review methods (D-REVIEW-METHODS-COMMITTED-R68): committed M3 -> flows-r1 L | M4 -> flows-r1 N | M7 -> dashboard/e2e/area-plan/test-names.mjs (R70-1: unique vitest names); not yet repo tests M1: network-hop fault injection by a proxy (flows-r1 still injects by a Playwright page route; review 70 used its own proxy) | M2: the browser's own HTTP/1.1 re-send of a committed save (flow M's 'resent' is a second route.fetch() by the harness, not Chrome's re-send; review 70 reproduced X2 with Chrome's re-send: PASS) | M5: the F / G 5xx variants (F5, F5c, G5) | M6: S1b-S1d, S2a / S2c, S3a-c and S5a as flows | review 70: Y1 (middle-chunk re-send refusal) and Y2 (re-send refusal of an undo save)
- Open questions: OQ-R70-1: D-OQ-R4-1 reading. The X1 / flow L notice is the 'reverted' kind, carries the refusal as its code (data-code EVENT_LAYOUT_REVISION_CONFLICT, diff 0), and no entry is pushed; its visible text is the reverted sentence only ('Değişiklik tamamlanamadı; plan önceki hâline döndürüldü.'), without the refusal's own catalogue text. The reviewer reads the ruling as met. Does 'geri alındı: <refusal>' ask for the refusal text to be visible (a copy change for P2b; it would also change flow A's clean-revert notices)? | OQ-R70-2: rate R70-1 (reviewer: P4, routed to P2b with M1 / M2 / M5 / M6: count duplicated vitest names in test-names.mjs). | OQ-R70-3: rate R70-2 (reviewer: P4, routed to migration 187: a re-send refusal of a middle chunk makes the auto-revert refuse on the client's own commit; ends partial + undo entry, no data loss).
- Next: Owner acceptance of P2a at Web d122e4fd on review 70 (CLOSED; R70-1 P4 -> P2b, R70-2 P4 -> migration 187; OQ-R70-1..3), then P2b per plan. Flag VITE_AREA_EDITOR_V1 stays default off until P2c. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review70-20261016/INDEPENDENT_REVIEW_70.md (SHA-256 FE18F29DEBAF6CFD89136BC4147B86D359551A2CD198630EDEE82D383881F154); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review70-20261016.

# HANDOFF - JF-CLOSE-027 review 69 (D track, 2026-10-17): D-1a-R1 REPAIR_REQUIRED

- Reviewed Mobile d1a-mobile 62827927 = one commit on f8d72d4d on clean clones; R64-1..R64-4 verified repaired (own gate: 0 meaning-bearing / mid-word / session-row / offering-row cuts over 832 head shots, negative control at f8d72d4d fails 98 + 132; review 64 repro fails at f8d72d4d, passes at 6282792); layout only (own AST behaviour diff 0, plant control 7/7); tsc 0/0, node 788/788 (0 removed), lang 6/6, tokens + D0 14/14, scanners 0, RPC 253, expo export android + ios exit 0; contrast 0 outside D3_CARRIED_LIST; S-HM-R 130 / 22 typed / 168 with the 4 M-064 flags; visual diff = review 64 within 0.01 pt; open: R69-1, R69-2 (P4, one-line D-0 values / subtitles cut beside a neighbour).
- D-1a -> REPAIR_REQUIRED. Next D: JF027-D1A-R2.
- Findings: R69-1 (P4) Settings email value cut beside its label (ListRow value 1 line); R69-2 (P4) ContextHeader subtitle cut beside Back (1 line).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review69-20261016/INDEPENDENT_REVIEW_69.md (SHA-256 588CB5B8D3117B4F686C2832C4287C1517CAFBEDF1169DF907947F60B58AF83F). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 D-1a Owner acceptance (D track, 2026-10-17)

- Recorded verbatim: D-OQ-R69-1a, D-OQ-R69-1b, D-OQ-R69-2, D-SPEC-HASH-BOUND, D-OQ-R69-4, D-OQ-D1A-R1-4, D-OQ-D1A-R1-5, D-OQ-D1A-R1-6, D-OQ-R69-5, D-D1A-OWNER-ACCEPTANCE.
- Review 69 -> CLOSED_BY_OWNER_RULING; D-1a -> ACCEPTED_BY_OWNER at Mobile 62827927.
- final-integrated-mobile-v1 fast-forwarded a7e492d4 -> 62827927 (f8d72d4d, 6282792; no merge commit, no rebase). Mobile accepted head = 62827927. G6 Mobile minimum unchanged (>= a7e492d4).
- Design input bound: DESIGN_SPEC_D0_D1A.md v1.1 5F5872D405BEB0C39FA7DF79EBA659A252CB8FC6D12310FEA56215009A60C386 + project/ files (D-SPEC-HASH-BOUND); every later D brief carries the spec hash.
- Carried: R69-1 -> D-1b (O-017 Settings joins D-1b); D-T1 -> D-3; OQ-D1A-R1-1 and D-OQ-R69-5 -> S-DE.
- Next (D track): JF027-D1B (D track): next D packet D-1b; design pending (Owner): the Owner supplies the D-1b design input and brief, and the brief carries the spec hash (D-SPEC-HASH-BOUND). Carried into D-1b: R69-1 (P4, D-OQ-R69-1b: an email never truncates; the ListRow value wraps under its label, up to 2 lines, may break anywhere; O-017 Settings joins D-1b scope). Elsewhere: D-T1 -> D-3 (D-OQ-R69-2); OQ-D1A-R1-1 and D-OQ-R69-5 -> S-DE. D-1a ACCEPTED_BY_OWNER at Mobile 6282792 (D-D1A-OWNER-ACCEPTANCE); Mobile accepted head = 6282792 on final-integrated-mobile-v1; G6 Mobile minimum unchanged (>= a7e492d4). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-d1a-accept-20261017/OWNER_DECISIONS_RECORD_D1A_ACCEPT.md (SHA-256 BA8ECE69EACD0A0923CE8084BA8EC2104C3E133C549468A2B444A495B09E3A64)

# HANDOFF - JF-CLOSE-027 P2a Owner acceptance (AE track, 2026-10-17)

- Recorded verbatim: D-OQ-R70-1, D-R70-1, D-R70-2, D-P2A-OWNER-ACCEPTANCE.
- P2a -> ACCEPTED_BY_OWNER at Web d122e4fd (review 70 CLOSED). Web accepted head = d122e4fd (before cabcc40a). final-integrated-web-v1 not moved; sdb-web untouched.
- Flag VITE_AREA_EDITOR_V1 stays default off; G6 Web minimum unchanged (>= cabcc40a); G6 Web minimum proposal in P2c.
- Routed to migration 187: OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2.
- Next (AE track): JF027-P2B (AE track): next AE packet P2b; brief pending (Owner). P2b scope (D-P2A-OWNER-ACCEPTANCE): D-C02-P2B curved split; AE-OD-25 single visible/on-sale toggle; header truncation; reviewer methods M1/M2/M5/M6 as repo tests; perf gate incl. renames <= 500 ms; OQ-027-P2A-R3-3 offline copy; OQ-027-P2A-R4-3; R70-1 (D-R70-1); D-OQ-R70-1 visible refusal text. Routed to migration 187: OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2. P2c: flag VITE_AREA_EDITOR_V1 on + G6 Web minimum proposal. P2a ACCEPTED_BY_OWNER at Web d122e4fd (review 70 CLOSED); Web accepted head = d122e4fd; flag VITE_AREA_EDITOR_V1 stays default off until P2c; G6 Web minimum unchanged (>= cabcc40a). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p2a-accept-20261017/OWNER_DECISIONS_RECORD_P2A_ACCEPT.md (SHA-256 C7419AF0BA30D676A9B47013D26A9BE1A7FC3E963304E188D03F6849276149DA)

# HANDOFF - JF-CLOSE-027 JF027-P2B Step 1 (AE track, 2026-10-17)

- Owner rulings for P2b recorded verbatim: D-P2B-SCOPE, D-P2B-OLD-EDITOR.
- AE next checkpoint stays JF027-P2B; P2a state unchanged (ACCEPTED_BY_OWNER). P2b not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2b-20261017/BRIEF_P2B.md (SHA-256 0B3E8EC3DA774D8A94FD3BEBEFEF75F8547EBE7ABB69C60B51D7BACBC1D99D99). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2b-20261017/step1/OWNER_DECISIONS_RECORD_P2B_START.md (SHA-256 70395ACEDFB61CFB1F214D7D8ACBF141ECF375DD7BBBC5F93A4FF209F71244BC)

# HANDOFF - JF-CLOSE-027 independent delta review 71 of S-DB-R (2026-10-17)

- Verdict: REPAIR_REQUIRED. Items: 1: PASS; 2: PASS; 3: PASS; 4: PASS; 5: PASS (R71-2 P4: 4 own plant shapes the committed scanners miss; none in the code); 6: PASS; 7: PASS; 8: FAIL: R71-1; 9: PASS; 10: PASS (see report for the render triage); 11: listed (OQ-R71-4).
- R71-1 (P3, blocking): Reverting the D-R67-4 fix in Sidebar.tsx is caught by no test: both full suites stay green while the Sidebar shows the old boolean notice again. Route: S-DB-R2 (small repair) or Owner rates P4 and accepts (OQ-R71-1)
- R71-2 (P4): Committed message-text scanners miss four planted shapes (none present in the code). Route: S-DE carried list (or S-DB-R2 if the Owner wants it with R71-1)
- R71-3 (P4): Rulings the REVIEW-71 brief names as in force are not in the ledger under those ids. Route: Owner record (OQ-R71-2)
- Open questions: OQ-R71-1..4.
- Next (S track): JF027-S-DB-R2: S-DB repair of review 71 (REPAIR_REQUIRED): R71-1 (REVIEW-71 item 8: the D-R67-4 Sidebar wiring of CapabilityNotice is pinned by no test; reverting dashboard/src/components/Sidebar.tsx to 50ad370 leaves both full suites green): a test that renders the Sidebar with a failed capability read of each class, then the revert re-run; with the Owner routing of R71-2 (P4 scanner plants) / R71-3 (P4 ledger record) and OQ-R71-1..4; then an independent delta review (or, if the Owner rates R71-1 P4 under OQ-R71-1, Owner acceptance of S-DB at Web 307bcd26). Web 307bcd26 is the base; Platform 268f1745 / Mobile a7e492d4 read-only. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review71-20261016/INDEPENDENT_REVIEW_71.md (SHA-256 FCB17E23E1757F5465A604B3FDF664746CA66ED385FBF44DB5940F8AB1B6CA8C); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review71-20261016.

# HANDOFF - JF-CLOSE-027 S-DB Owner acceptance (S track, 2026-10-17)

- Recorded verbatim: 28 rulings (D-DEVIATION-S-DB-SUBAGENTS ... D-S-DB-OWNER-ACCEPTANCE); D-OQ-SDB-COLD-OFFLINE restated.
- S-DB -> ACCEPTED_BY_OWNER at Web 307bcd26 (review 71 CLOSED_BY_OWNER_RULING). Web accepted head = 307bcd26 (before d122e4fd).
- final-integrated-web-v1 fast-forwarded d122e4fd -> 307bcd26 (50ad3704, 307bcd26; no merge commit, no push; 40 untracked files untouched).
- S-DE carried list gains: D-R71-1, D-R71-2, D-OQ-SDBR-3, D-OQ-SDBR-4, OQ-D1A-R1-1, D-OQ-R69-5, D-R67-5 (Mobile).
- Next (S track): JF027-S-PW (S track): next S packet S-PW (Public-Web); brief pending (Owner). S-DB ACCEPTED_BY_OWNER at Web 307bcd26 (review 71 CLOSED_BY_OWNER_RULING; R71-1 / R71-2 P4 carried to S-DE); Web 307bcd26 integrated into final-integrated-web-v1 by fast-forward from d122e4fd (D-WEB-INTEGRATION-ORDER). Routed to S-PW: D-OQ-SDB-6 (hosted 404), D-OQ-SDB-11 (per-language lazy loading), D-OQ-SDB-COLD-OFFLINE. S-OPS scope set after S-PW (D-OQ-SDB-12). S-DE carried list gains D-R71-1, D-R71-2, D-OQ-SDBR-3, D-OQ-SDBR-4, OQ-D1A-R1-1, D-OQ-R69-5, D-R67-5 (Mobile). Web accepted head = 307bcd26; G6 Web minimum unchanged (>= cabcc40a). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-s-db-accept-20261017/OWNER_DECISIONS_RECORD_S_DB_ACCEPT.md (SHA-256 A54FB3FB8145C8A2E1DC23551F3D0EC76EA64ADEABC4EF76E7F3F75F345948FE)

# HANDOFF - JF-CLOSE-027 JF027-P2B Step 1 addendum (AE track, 2026-10-17)

- Owner ruling added to P2b Step 1, recorded verbatim: D-RULINGS-RECORDED.
- AE next checkpoint stays JF027-P2B; P2a state unchanged (ACCEPTED_BY_OWNER). P2b not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2b-20261017/BRIEF_P2B.md (SHA-256 0B3E8EC3DA774D8A94FD3BEBEFEF75F8547EBE7ABB69C60B51D7BACBC1D99D99). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2b-20261017/step1/addendum/OWNER_DECISIONS_RECORD_P2B_START_ADDENDUM.md (SHA-256 8ACB44D39B78D6B5C9BDB7F858DA7077BA5F2A472B42F00724A75807D128893B)

# HANDOFF - JF-CLOSE-027 JF027-P2B implemented (AE track, 2026-10-17)

- Web p2b-web ed78e9722e3b61d0ed60ac7f72a920c73b5cd590 (one commit on 307bcd26, 33 files changed, 2559 insertions(+), 172 deletions(-); final-integrated-web-v1 not moved by P2b). P2b -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE. No sub-agents. Flag VITE_AREA_EDITOR_V1 default off.
- Proofs on a clean clone: suites green (node 623, vitest 900 + 11, 0 removed vs 307bcd26); flows.mjs 97/97; flows-r1 A-N 240/240 (A 137/137, 137/137, 137/137); flows-p2b 205/205 (M5, M6, CS, T, HD, O, RV, Q, P); perf 192-444 ms; scanners AE-owned 0/0/0/0/0; visual diff vs P2a within 1 % outside the header / toggle regions.
- Open: OQ-027-P2B-1..n (record).
- Next: JF027-P2B-INDEPENDENT-REVIEW (review 73; clean session): independent review of JF027-P2B at Web p2b-web ed78e972 (one commit on final-integrated-web-v1 307bcd26) against D-P2B-SCOPE items 1-10, D-P2B-OLD-EDITOR and D-RULINGS-RECORDED; curved-split parity vs the old editor, the committed reviewer methods M1 / M2 / M5 / M6 re-run, perf gate, scanners, visual diff vs P2a; OQ-027-P2B-n to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2b-20261017/TASK_RECORD_JF027_P2B.md (SHA-256 507D1B327103220FFC924574553A02315AC40B9CE83317C37B877F3A7266B0F5)

# HANDOFF - JF-CLOSE-027 independent review 73 of JF027-P2B (AE track, 2026-10-17)

- Review 73 (clean session, CLEAN: no prior context, no sub-agents): **BLOCKED** at Step 0 under D-RULINGS-RECORDED. The brief-named rulings D-OQ-P2B-2, D-OQ-P2B-3, D-PROD-URL-GUARD and the OQ-027-P2B-7 -> P2c routing are not in the ledger. The 12 listed Step-0 ids are present. No clone, no stack, no worktree touched; items 1-11 not executed.
- P2b stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW at Web ed78e972. PASS IS NOT CLOSURE.
- Next: Owner records the missing rulings verbatim (OQ-R73-1) and confirms the BLOCKED status handling (OQ-R73-2); then JF027-P2B-INDEPENDENT-REVIEW is re-issued from Step 0. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review73-20261017/INDEPENDENT_REVIEW_73.md (SHA-256 D6621C9ADDDBF8307EA2051F43F4F232B65A399C7883A85CED42AAD3A4D303B3)

# HANDOFF - JF-CLOSE-027 P2b rulings (AE track, 2026-10-17)

- Recorded verbatim: D-OQ-P2B-2, D-OQ-P2B-3, D-OQ-P2B-7, D-PROD-URL-GUARD, D-KEEP-LOGS, D-OQ-R73-2, D-OQ-P2B-1, D-OQ-P2B-8.
- These are the rulings review 73 found missing (R73-1, OQ-R73-1); OQ-R73-2 -> D-OQ-R73-2 (a BLOCKED review changes no packet status).
- P2b stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (review 73) at Web ed78e972; next AE unchanged: JF027-P2B-INDEPENDENT-REVIEW (re-issue from Step 0, Owner). No status, pointer, checkpoint, G6 or flag change.
- To P2c: removal of the 13 re-pinned old-editor sites, the model.ts comment (D-OQ027-P2A-R2-2), D-PROD-URL-GUARD (Web). To S-DE: D-PROD-URL-GUARD (Mobile). No ruling yet: OQ-027-P2B-4, OQ-027-P2B-5, OQ-027-P2B-6.
- PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p2b-rulings-20261017/OWNER_DECISIONS_RECORD_P2B_RULINGS.md (SHA-256 45AB93101F4BFE1F098F578149E68725F562138165F9E65EED5E395CAD76E42C)

# HANDOFF - JF-CLOSE-027 D-1b implemented (D track, 2026-10-17)

- Recorded verbatim: D-1B-SCOPE, D-1B-LITERALS, D-1B-ALERTS, D-1B-REDIRECTS.
- Mobile d1b 74a80fadd1e9885904d49d9d7758055e5607a2c3 (one commit on 6282792, worktree C:/dev/joinfolk-worktrees/d1a-mobile); final-integrated-mobile-v1 untouched at 6282792.
- Proofs: tsc 0/0; node 800 / 800 at head (base 788 / 788); lang 6/6; scanners 0; RPC 253; behaviour gates (routes / data / Alerts) green, plants 7/7 + 4/4; D-NARROW-GATE 0 failures (928 + 32 + D-1a 800); contrast 0 outside D3_CARRIED_LIST; S-HM-R 130/0 + 168 with only the 4 M-064 flags; expo export android + ios exit 0.
- Open: OQ-D1B-1..10 (record).
- Next (D track): JF027-D1B-INDEPENDENT-REVIEW (review 72, D track): independent review of D-1b at Mobile d1b 74a80fad (one commit on 6282792 = D-1a accepted head): S-002, M-001, M-003, M-031, M-014, O-016 per spec v1.2 section 6b, the O-017 email row (R69-1) and the M-044 v1.2 board; D-1B-SCOPE / -LITERALS / -ALERTS / -REDIRECTS; design input C:/dev/joinfolk-audits/design/jf027-d1b-20261017 (spec v1.2 6939DA48...). Open: OQ-D1B-1..10. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-01b-20261017/IMPLEMENTATION_RECORD_D1B.md (SHA-256 5CFE49DAD63C01097EAB69A76E58E2FCA49FA705A33140A3EB5176764A6126EA)

# HANDOFF - JF-CLOSE-027 D-1b rulings (D track, 2026-10-17)

- Recorded verbatim: D-OQ-D1B-1, D-OQ-D1B-2, D-OQ-D1B-3, D-OQ-D1B-4, D-BEHAVIOUR-SURFACE, D-OQ-D1B-10, D-OQ-D1B-DE.
- D-1b stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW at Mobile d1b 74a80fad; next D unchanged: JF027-D1B-INDEPENDENT-REVIEW (review 72). No status, pointer, checkpoint or G6 change.
- To S-DE: screen_return carrier on M-003 / S-002 (D-OQ-D1B-1), watchdog timing on offline launch with OQ-027D0-6 (D-OQ-D1B-2). To D-3: failure Alerts on M-001 / O-016 -> in-screen class notices (D-OQ-D1B-3 / -4).
- Review 72 applies D-BEHAVIOUR-SURFACE (behaviour gate) and D-OQ-D1B-10 (checks every allow-list addition); D-OQ-D1B-DE allows the two DE "Sonntagmorgen" flags. No ruling yet: OQ-D1B-5, OQ-D1B-6, OQ-D1B-7, OQ-D1B-8.
- PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-d1b-rulings-20261017/OWNER_DECISIONS_RECORD_D1B_RULINGS.md (SHA-256 AC2B66AE11E1AA99DB152382D7F60A1193E5B62066264F4515C478F6E1C5DEFC)

# HANDOFF - JF-CLOSE-027 independent review 73 (run 2) of JF027-P2B (AE track, 2026-10-17)

- Verdict: CLOSED. All items PASS on the evidence; the perf gate passes on a quiet bench only (A/B: P2a ~ P2b under load); D-TRUNCATION not verifiable at 390 (canvas 0 px since P2a); 6 findings, all proposed P4, none blocking. P2b -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R73-1 (proposed P4, routed to P2c (flag still off)): A semicircle's curved split follows its drawn shape only when h = w/2; its centre differs from the old engine (base midpoint vs the old editor's box centre), undeclared Repro: run2/out/runs/r73_ui_U5b_try1: semicircle {x 1200, y 2300, w 300, h 100}, slices 4 -> parts arc_sector centre (1350, 2400) outer 150, 49.95 px above the drawn shape; 200x160 -> parts 60.03 px short of its top; 240x120 exact; harness cases semicircle3/4
- R73-2 (proposed P4, routed to Owner (P2c / P3 or out of scope)): At 390 px the area editor's canvas is 0 px wide (pre-existing since P2a): no header, count or rows range is visible; D-TRUNCATION at 390 cannot be verified Repro: run2/scripts/r73_390.mjs; run2/out/runs/r73_390_layout/p2a.txt, p2b.txt; U7_*_390
- R73-3 (proposed P4, routed to harness fix with P2c; 200-op save vs 8 s statement_timeout to 187 / Platform; perf re-measure decision to the Owner): Flow N fails 4/10 under suite load: a 200-op save exceeds the authenticated statement_timeout (8 s, 57014 -> HTTP 500) and the flow's index-keyed proxy rule then hits the queued move (cause of OQ-027-P2B-4); the perf gate likewise passes only on a quiet bench (P2a fails as often under load) Repro: run2/out/runs/N_load_run1..4/proxy.jsonl (57014 after 8.0-8.65 s, then offline:4000 on the 121-op Parter C save); run2/out/runs/perf_AB1..3_p2a / _p2b
- R73-4 (proposed P4, routed to P2c (old editor removal; D-OQ-P2B-2)): D-OQ-P2B-2's description 'none reading a server answer' does not hold for 3 of its 12 sites (display only, no decision) Repro: alert(e?.message) after beginReservedAuthoring (RpcFailure message = the server's error.message); userError.message and error.message interpolated into the thrown text
- R73-5 (proposed P4, routed to Owner reading of D-OQ-P2B-3): Two nuances of the declared thin refusal: arc_sector/rings/24 is not zero-width (old engine 0.83 px bands; new 1 px floor); slices narrower than the 3 deg gap are refused too (old engine wrote reversed slices) Repro: run2/out/item5/declared104.json (arc_sector rings 24: oldMinWidth 0.83); r73_curved_parity_run5.json arc_sector6 slices 2..24
- R73-6 (proposed P4, routed to P2c (P2a code geometry.ts, outside D-P2B-SCOPE)): A stored arc with end < start and a 360 deg arc_band are drawn by toSvg differently from how both editors split them; neither form is written by the editor or the templates Repro: r73_curved_parity_run5.json arc_sector3 (parts cover 0.336 of the drawn parent), arc_default0 (parts 199.8 px outside), arc_band5/6 (parent draws nothing)
- Review methods not yet repo tests (D-REVIEW-METHODS-COMMITTED): M-R73-1 own curved-split parity harness (filled raster as drawn; parts vs the drawn parent; 51 shapes x 14 counts) | M-R73-2 declared-set identity (new refusals == old sub-1-px cases) | M-R73-3 browser driver r73_ui.mjs U5 / U5b / U5c / U6 / U7 / U8 / U9 / U10 | M-R73-4 interleaved P2a / P2b A/B of flow P with load sampling | M-R73-5 flow N x10 under concurrent suite load with per-run proxy logs and the 57014 trace | M-R73-6 visual diff with union masks | M-R73-7 rpc-error three-way from the pre-rebase commit; own old-editor snapshot | M-R73-8 own multiset test-name diff (TAP + vitest JSON)
- Open questions: OQ-R73-1: R73-1 - refuse or normalise the semicircle split in P2c (recommended), or accept it as a declared difference? | OQ-R73-2: R73-2 - phone layout for the area editor, or 390 out of scope for it? | OQ-R73-3: R73-3 - accept the A/B perf evidence (P2b 19/19 on a quiet bench; P2a ~ P2b under load) or require a quiet-bench re-measure; route the 200-op vs 8 s statement_timeout margin to 187 / Platform; fix flow N's index-keyed rule in P2c? | OQ-R73-4: confirm the readings / routings proposed for R73-4, R73-5, R73-6 | OQ-R73-5: D-REVIEW-METHODS-COMMITTED - which M-R73 methods become repo tests, and when?
- Next: Owner acceptance of P2b at Web ed78e972 on review 73 (CLOSED; R73-1..6 P4; OQ-R73-1..5, incl. the perf-gate bench question and the 390 width). Flag VITE_AREA_EDITOR_V1 stays default off until P2c. PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review73-20261017/INDEPENDENT_REVIEW_73.md (SHA-256 4614F1ED56582DD3F00D3A13A2D7E3B557B813FF6FCB18FE50A892F555DC7CD7); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review73-20261017.

# HANDOFF - JF-CLOSE-027 review 72 (D track, 2026-10-17): D-1b CLOSED

- Reviewed Mobile d1b 74a80fad = one commit on 62827927 on clean clones; Step 0 17/17 ids present, live ledger == d1b-rulings after-copies (18/18 files), D-1b hash file 2029/2029 re-verified; 1 diff = the 33 listed files, 11 design inputs hash-match (spec v1.2 6939DA48...48FD); 2 own AST behaviour check (plant 7/7): routes / data calls / keys unchanged in effect, Alerts -4 (exactly D-1B-ALERTS), handlers and testIDs re-wrapped with 7 named view-state changes, 15 testIDs added / 0 removed; 3 tsc 0 / 0, node 800/800 (base 788; names 0 removed / 12 added), lang 6/6, tokens + D0 26/26, scanners 0, RPC 253 (0 missing / 0 extra, names + table writes identical), expo export android + ios exit 0; 4 allow-list 155 -> 270: 115 additions, all auth:sign_up.countries.*, all CLDR names in their listed languages, 0 translatable text; 5 own detector: D-1b matrix 1120 head shots 0 FAIL (+10 re-shot harness flakes, 0 FAIL), long 32: 2 flags = the DE 'Sonntagmorgen' breaks D-OQ-D1B-DE allows, D-1a regression 800: 0 D-1b regressions (16 'Katilimcilar · 1' flags = detector false positive, identical at 6282792, glyph fully visible); negative control at 6282792 fails 40 (32 O-017 email cut = R69-1) and shows the old Alert / literal states in 7/7 marker states; 6 27/27 rendered board checks + static checks pass; 7 contrast full scroll both modes: 0 groups outside D3_CARRIED_LIST / D-TOKENS-1.1; 8 S-HM-R 130/0, 22/22 typed sign-ins, regression 168 with only the 4 M-064 flags; 9 visual diff 66 frames vs the 9 boards both modes: 64 compared, 57 within 8.6 % lum, 7 larger all explained (watchdog sheet OQ-D1B-2, long M-065 fixture, M-014 re-shoot past the 8 s watchdog), 2 not paintable (O-016 UNAVAILABLE is an Alert, routed D-3); 10 OQ-D1B-5..8 quoted.
- D-1b -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE. Next D: JF027-D1B-OWNER-ACCEPTANCE.
- Findings: none.
- Open questions: OQ-R72-1, OQ-R72-2, OQ-R72-3, OQ-R72-4.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review72-20261017/INDEPENDENT_REVIEW_72.md (SHA-256 09568161E809915C8F80B56C807398F4D42341183E9D204C729A4602B67022DF). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 P2b Owner acceptance (AE track, 2026-10-17)

- Recorded verbatim: D-PERF-BENCH, D-OQ-R73R2-2, D-R73-1, D-R73-3, D-R73-4, D-R73-5, D-R73-6, D-P2B-OWNER-ACCEPTANCE (brief id D-OQ-R73-2 -> D-OQ-R73R2-2).
- P2b -> ACCEPTED_BY_OWNER at Web ed78e972 (review 73 run 2 CLOSED). Web accepted head = ed78e972 (before 307bcd26). final-integrated-web-v1 fast-forwarded 307bcd26 -> ed78e972; 40 untracked files untouched; not pushed.
- Flag VITE_AREA_EDITOR_V1 stays default off; G6 Web minimum unchanged (>= cabcc40a); G6 Web minimum proposal in P2c.
- Routed to migration 187: R73-3 real fix (200-op save vs the 8 s statement timeout, D-R73-3); the earlier list (OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2 per D-P2A-OWNER-ACCEPTANCE; D-187-SCOPE).
- Not ruled here: OQ-R73-5 (which M-R73 methods become repo tests); flow N index-keyed proxy rule (part of OQ-R73-3).
- Next (AE track): JF027-P2C (AE track): next AE packet P2c; brief pending (Owner). P2c scope (D-P2B-OWNER-ACCEPTANCE): flag VITE_AREA_EDITOR_V1 default on; G6 Web minimum proposal; old editor retired (its 13 pinned sites removed); D-OQ-R73R2-2 min-width notice (brief: D-OQ-R73-2); D-P2A-CHUNK-100 (MAX_OPS_PER_SAVE 100); R73-1 (D-R73-1); R73-4 (D-R73-4); R73-5 (D-R73-5); R73-6 (D-R73-6); D-OQ-P2B-7 model.ts comment; D-PROD-URL-GUARD Web. Routed to migration 187: R73-3 real fix (200-op save vs the 8 s statement timeout, D-R73-3); the earlier list (OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2 per D-P2A-OWNER-ACCEPTANCE; D-187-SCOPE). P2b ACCEPTED_BY_OWNER at Web ed78e972 (review 73 run 2 CLOSED); Web accepted head = ed78e972; final-integrated-web-v1 fast-forwarded 307bcd26 -> ed78e972; flag VITE_AREA_EDITOR_V1 stays default off until P2c; G6 Web minimum unchanged (>= cabcc40a). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p2b-accept-20261017/OWNER_DECISIONS_RECORD_P2B_ACCEPT.md (SHA-256 EFAB512DA3760D7044D5190C760ACB6F7A30B15607A5122E06C8220ACE7AC12E)

# HANDOFF - JF-CLOSE-027 D-1b Owner acceptance (D track, 2026-10-17)

- Recorded verbatim: D-OQ-R72-1, D-OQ-R72-2, D-OQ-R72-3, D-OQ-R72-4, D-D1B-OWNER-ACCEPTANCE.
- Review 72 CLOSED (no findings); D-1b -> ACCEPTED_BY_OWNER at Mobile 74a80fad.
- final-integrated-mobile-v1 fast-forwarded 62827927 -> 74a80fad (one commit; no merge commit, no rebase, not pushed). Mobile accepted head = 74a80fad. G6 Mobile minimum unchanged (>= a7e492d4).
- Carried: S-DE: OQ-D1B-1, OQ-D1B-2, min-age constant 13 -> 16 (D-OQ-R72-3). D-3: OQ-D1B-3 / -4, D-OQ-R72-2, username helper + age copy, O-016 UNAVAILABLE Alert; OQ-D1B-5..8 as copy / layout where no new call is needed, else S-DE. S-OPS TestFlight: device run (D-OQ-R72-4).
- Next (D track): JF027-D3 (D track): next D packet D-3; brief pending (Owner). Design jf027-d3-20261017, spec v1.3 (D-D1B-OWNER-ACCEPTANCE); the D-3 brief carries the spec hash (D-SPEC-HASH-BOUND). Carried into D-3: OQ-D1B-3 / -4, D-OQ-R72-2 (country search: reader-language name, stored English name, ISO code), the username helper and age copy derived from the constant (D-OQ-R72-3), the O-016 UNAVAILABLE Alert; OQ-D1B-5 (M-031 'Hesap oluştur' route), -6, -7, -8 as copy / layout items where no new call is needed, else S-DE; earlier: D-T1 (D-OQ-R69-2). To S-DE: OQ-D1B-1, OQ-D1B-2, min-age constant 13 -> 16. Device run: S-OPS TestFlight internal build (D-OQ-R72-4). D-1b ACCEPTED_BY_OWNER at Mobile 74a80fa (D-D1B-OWNER-ACCEPTANCE); Mobile accepted head = 74a80fa on final-integrated-mobile-v1; G6 Mobile minimum unchanged (>= a7e492d4). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-d1b-accept-20261017/OWNER_DECISIONS_RECORD_D1B_ACCEPT.md (SHA-256 3EA762DBDB4507B91E62D87F4B2BDB9D2ED46B3C9287561364B7C8D2069C630D)

# HANDOFF - JF-CLOSE-027 JF027-P2C Step 1 (AE track, 2026-10-17)

- Owner rulings for P2c recorded verbatim: D-P2A-CHUNK-100, D-P2C-SCOPE, D-G6-WEB-PROPOSAL.
- AE next checkpoint stays JF027-P2C; P2b state unchanged (ACCEPTED_BY_OWNER). P2c not yet recorded. PRODUCTION NOT_APPLIED for migrations 121-185.
- Brief C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2c-20261017/BRIEF_P2C.md (SHA-256 861C82AC32B7C1E10234F1B4D9B71B8ABE49A67CFD8DAF55572900F2EA452118). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2c-20261017/step1/OWNER_DECISIONS_RECORD_P2C_START.md (SHA-256 A901BA1D5077E98EBD0B988ACE5A4BCE7911710BFAD87F38045DFFF60A341E02)

# HANDOFF - JF-CLOSE-027 JF027-P2C implemented (AE track, 2026-10-17)

- Web p2c-web d0f8336de90c3dec2233125005056cf13ed0cd4c (one commit on ed78e972, 115 files changed, 1058 insertions(+), 17686 deletions(-); final-integrated-web-v1 not moved by P2c). P2c -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE. No sub-agents. Flag VITE_AREA_EDITOR_V1 default ON; the old editor is removed.
- Proofs on a clean clone: typecheck 0; node 618/618 (ed78e972 623; 13 old-editor tests removed, 8 added); vitest 896 + 11 skipped (ed78e972 900 + 11; 30 old-editor tests removed, 26 added, 3 renames); web 0 / 114 + 1 skipped; flows.mjs 102/102; flows-r1 A-N 261/261 (A 158/158, 158/158, 158/158; N x10 8/8, 8/8, 8/8, 8/8, 8/8, 8/8, 8/8, 8/8, 8/8, 8/8); flows-p2b 213/213; perf 179-447 ms.
- G6: proposal only - G6 Web minimum >= d0f8336de90c3dec2233125005056cf13ed0cd4c (P2c; proposal only, D-G6-WEB-PROPOSAL: the Owner rules on it at acceptance; the G6 leaves are unchanged, Web minimum stays >= cabcc40a until then).
- Open: OQ-027-P2C-1..n (record).
- Next: JF027-P2C-INDEPENDENT-REVIEW (review 75; clean session): independent review of JF027-P2C at Web p2c-web d0f8336d (one commit on final-integrated-web-v1 ed78e972) against D-P2C-SCOPE items 1-9 and D-P2A-CHUNK-100: old editor removed (not commented out) with its 13 pinned sites and scanner pins, routes reach the area editor (flag default on), 768 px notice, chunk 100, R73-1 semicircles, R73-4..6, model.ts comment, D-PROD-URL-GUARD Web, M-R73 methods, flow N body-matched rule; perf on a quiet machine (D-PERF-BENCH); G6 Web minimum proposal >= d0f8336d for the Owner; OQ-027-P2C-n to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p2c-20261017/TASK_RECORD_JF027_P2C.md (SHA-256 2425C1D3CA4427649E4ACB824528B53847ADA91756A30A5196BFB032B3705AF5)

# HANDOFF - JF-CLOSE-027 P2c rulings (AE track, 2026-10-17)

- Recorded verbatim: D-OQ-P2C-1, D-OQ-P2C-2, D-OQ-P2C-3, D-OQ-P2C-4, D-OQ-P2C-5, D-OQ-P2C-6, D-OQ-P2C-7, D-G6-WEB-RULING-PENDING.
- Answers OQ-027-P2C-1..7; D-G6-WEB-RULING-PENDING: G6 Web minimum >= d0f8336d is ruled at P2c acceptance (proposal stands, G6 leaves unchanged). No ruling yet: OQ-027-P2C-8, OQ-027-P2C-9.
- Review 75 must: verify the production build guard with a planted fake ref (D-OQ-P2C-3); run perf on a quiet bench after the Owner stops leftover containers (D-OQ-P2C-6, D-PERF-BENCH).
- Routed: flag VITE_AREA_EDITOR_V1 kill switch removed in S-OPS (D-OQ-P2C-1); old-editor locale keys removed with the common chrome pass, P4 / D-8 (D-OQ-P2C-4).
- P2c stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (review 75) at Web d0f8336d; next AE unchanged: JF027-P2C-INDEPENDENT-REVIEW (review 75). No status, pointer, checkpoint or G6 change.
- PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p2c-rulings-20261017/OWNER_DECISIONS_RECORD_P2C_RULINGS.md (SHA-256 A951C0B14B69061DAA0E457E07425E1128A6585749EF7AF60E1832BD2C9FC798)

# HANDOFF - JF-CLOSE-027 D-3 implemented (D track, 2026-10-17)

- Recorded verbatim: D-IA-1, D-3-SCOPE, D-3-RULES, D-TAB-LABELS, D-ICONS.
- Mobile d3 9423fbdbf558988fd261d69d128c4fd22b3140ed (one commit on 74a80fa, worktree C:/dev/joinfolk-worktrees/d1a-mobile); final-integrated-mobile-v1 untouched at 74a80fa.
- Proofs: tsc 0/0; node 814 / 814 at head (base 800 / 800); lang 6/6; scanners 0; RPC 253; behaviour 0 unplaced (allowed A1 / A2 + named D-IA-1 moves, OQ-D3-1), plants 7/7 + 5/5; D-NARROW-GATE 0 truncation failures, 0 contrast outside (D-3 1344 + D-1b 1120 + D-1a 800 + long 32); S-HM-R 130/0 + 168 with only the 4 M-064 flags; expo export android + ios exit 0.
- Open: OQ-D3-1..19 (record).
- Next (D track): JF027-D3-INDEPENDENT-REVIEW (review 74, D track): independent review of D-3 at Mobile d3 9423fbdb (one commit on 74a80fa = D-1b accepted head): spec v1.3 section 6c (tab bar, Etkinliklerim both segments, organizer / personal management cards, profile shells, relics sheet, profile menu, settings contexts) and the D-1b carried items; D-IA-1 / D-3-SCOPE / D-3-RULES / D-TAB-LABELS; design input C:/dev/joinfolk-audits/design/jf027-d3-20261017 (spec v1.3 69E210A5...). Open: OQ-D3-1..19. PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-03-20261017/IMPLEMENTATION_RECORD_D3.md (SHA-256 24662BB914D450FEE4E00D405AFA005D205E146501B89D2AC8D0B414615947DE)

# HANDOFF - JF-CLOSE-027 D-3 rulings (D track, 2026-10-17)

- Recorded verbatim: D-OQ-D3-1, D-OQ-D3-2, D-OQ-D3-9, D-OQ-D3-12, D-OQ-D3-17, D-OQ-D3-19, D-OQ-D3-GATE, D-OQ-D3-DE.
- D-3 stays IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW at Mobile d3 9423fbdb; next D unchanged: JF027-D3-INDEPENDENT-REVIEW (review 74). No status, pointer, checkpoint or G6 change.
- D-IA-1 moves and section 6c controls accepted as D-3 scope (D-OQ-D3-1). To S-DE (P3): friend / following counts and the Messages unread dot; hidden until bound, never 0 (D-OQ-D3-2). Persona switch in Profile + menu only; organizer picker in the Duzenlediklerim header (D-OQ-D3-9).
- Review 74: short tab-label keys <= 8 characters with meaning preserved (D-OQ-D3-12); the four D-3 gate rules verified with its own detector (D-OQ-D3-GATE); S-HM-R distinctness compares every differing line (D-OQ-D3-19). DE allow-list "Event" / "Ticket" per GL-9 / GL-12 (D-OQ-D3-DE).
- D-OQ-D3-17: Phosphor vendoring accepted; D-3 own surfaces use Phosphor now (D-3 as implemented draws it in the tab bar only: open code gap, not acted on here); remaining Material glyphs move in D-8. No ruling yet: OQ-D3-3, OQ-D3-4 (ticket strip on Home), OQ-D3-5, OQ-D3-6, OQ-D3-7, OQ-D3-8, OQ-D3-10, OQ-D3-11, OQ-D3-14, OQ-D3-15, OQ-D3-16, OQ-D3-18.
- PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-d3-rulings-20261017/OWNER_DECISIONS_RECORD_D3_RULINGS.md (SHA-256 622F0136AC9FC36107AB9461137BB0FFBD94C2C6B9BB25A82C80976662D26F74)

# HANDOFF - JF-CLOSE-027 independent review 75 of JF027-P2C (AE track, 2026-10-17)

- Verdict: CLOSED. Items 0-11 PASS; R75-1 P4 (flat semicircle rings drawn under the 1 px floor; next AE client pass), R75-2 P3 observation (probe P1 reproduces OQ-027-P2A-R3-2, already routed to 187; exposure with the flag on: OQ-R75-2); perf measured on a bench that was not quiet (marked, PASS 4/4, P2b alike). P2c -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R75-1 (proposed P4, routed to next AE client pass (P3 / P4 polish); not 187 (one-call geometry)): A flat semicircle split into rings can be drawn thinner than the D-R73-5 floor of 1 px: the floor is checked on the unstretched half circle, before the parts are stretched by h / (w / 2) Repro: scripts/item5/curved.r75.test.ts at d0f8336d (scratch clone): R75_ONLY='semi_600x12 rings 24|semi_260x40 rings 24' -> rows minBandThicknessDrawnPx 0.34 / 0.66 (out/item5/curved_d0f8336.json, section A)
- R75-2 (proposed P3, routed to migration 187 (already routed: OQ-027-P2A-R3-2, D-P2A-OWNER-ACCEPTANCE); observation, no new item): Probe P1 reproduces OQ-027-P2A-R3-2 with the flag now on: the undo of a partial entry after a concurrent change writes the other writer's field back Repro: scripts/r75_ui.mjs P1 (out/runs/probe_P1_run2: 7/8, the failing check is 'the other writer's rename kept' after the undo)
- Review methods not yet repo tests (D-REVIEW-METHODS-COMMITTED): M-R75-1 own curved harness A-E + negative control at ed78e972 | M-R75-2 own tap r75tap.mjs (per-call count, page vs setup, body-matched own rules) | M-R75-3 r75_ui.mjs U3 / U4 / U7a-d / P1 | M-R75-4 old-editor identifier grep + moved blob identity | M-R75-5 D-PROD-URL-GUARD plants with the real ref (masked), fake-URL-pair production build + verify, git-history count | M-R75-6 own scanner / sweep counts over git ls-files | M-R75-7 own multiset test-name diff vs declared removals / renames | M-R75-8 interleaved perf A/B with CPU and container sampling; unmasked visual diff incl. entry | M-R75-9 dist size / chunk diff and dist reference scan
- Open questions: OQ-R75-1: rate and route R75-1 (reviewer: P4, next AE client pass). | OQ-R75-2: P2c turns VITE_AREA_EDITOR_V1 on by default while the items routed to 187 under D-P2A-ATOMICITY-BAR 'while the flag is off' are still open (OQ-027-P2A-R3-2 reproduced by P1, -R3-5, R68-2, R70-2, R73-3 real fix). Accept them for the flag-on Web minimum, or hold the kill switch (VITE_AREA_EDITOR_V1=0) in production until 187? | OQ-R75-3: item 9 reading. A governed production build carries the governed URL, and so the project reference, by construction (verifyProductionBuildArtifact.mjs requires the governed host in dist/). Verified here: 0 in the source tree, 0 tracked build artefacts, 0 in the review's own builds (non-production mode and a fake-governed production build). Confirm that this is the intended reading. | OQ-R75-4: the production reference and the former anon key are still in the Web repository's git history (8 commits touch the reference; 5 files carry it at ed78e972, web/.env.example with a JWT-shaped key). D-PROD-URL-GUARD names the source tree (met: 0 at d0f8336d). Is a history rewrite or key rotation wanted? | OQ-R75-5: the perf gate was measured on a bench that was not quiet (14 containers of other sessions running; idle CPU 2-27 %, run CPU mean 14-17 %): PASS 4/4 runs, max 426 ms, P2b control alike. Accept it, or re-measure after the containers are stopped (D-OQ-P2C-6)?
- Next: JF027-P2C-OWNER-ACCEPTANCE: the Owner reads review 75 (CLOSED; R75-1 P4, R75-2 P3 routed to 187; OQ-R75-1..5, esp. OQ-R75-2 flag on with the 187 items open and OQ-R75-5 perf on a bench that was not quiet) and rules on P2c acceptance at Web d0f8336d and on the G6 Web minimum >= d0f8336d (D-G6-WEB-RULING-PENDING). PRODUCTION NOT_APPLIED for migrations 121-185.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review75-20261017/INDEPENDENT_REVIEW_75.md (SHA-256 3C41A4F100D3D933C7FC8E36058711A82B9B714D4449AD88BABE297184A93298); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review75-20261017.

# HANDOFF - JF-CLOSE-027 P2c Owner acceptance (AE track, 2026-10-17)

- Recorded verbatim: D-187-BEFORE-LAUNCH, D-PROD-KEY-ROTATION, D-OQ-R75-3, D-OQ-R75-5, D-R75-1, D-R75-2, D-G6-CLIENT-MINIMUMS-5, D-P2C-OWNER-ACCEPTANCE.
- P2c -> ACCEPTED_BY_OWNER at Web d0f8336d (review 75 CLOSED). Web accepted head = d0f8336d (before ed78e972). final-integrated-web-v1 fast-forwarded ed78e972 -> d0f8336d; 40 untracked files untouched; not pushed.
- G6 client minimums: Web >= d0f8336d (old editor absent, flag on), Mobile >= a7e492d4 unchanged until D-3 acceptance, Platform pin unchanged (D-G6-CLIENT-MINIMUMS-5).
- Packet C gates: D-187-BEFORE-LAUNCH (Web not deployed to production until migration 187 and the rest of P3 are accepted; flag stays on in the repository); D-PROD-KEY-ROTATION (production anon + service keys rotated before production deployment; Web git history not rewritten).
- Routed to migration 187: R75-1 (client companion commit of migration 187, D-R75-1); R75-2 (= OQ-027-P2A-R3-2, D-R75-2); the earlier list (OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2, R73-3 real fix (D-R73-3); D-P2A-OWNER-ACCEPTANCE, D-P2B-OWNER-ACCEPTANCE).
- Next (AE track): JF027-P3 (AE track): next AE packet P3 (migrations 186-190); brief pending (Owner). P2c ACCEPTED_BY_OWNER at Web d0f8336d (review 75 CLOSED); Web accepted head = d0f8336d; final-integrated-web-v1 fast-forwarded ed78e972 -> d0f8336d; the AE client track is complete pending migration 187's companion commit. Routed to 187: R75-1 (client companion commit of migration 187, D-R75-1); R75-2 (= OQ-027-P2A-R3-2, D-R75-2); the earlier list (OQ-027-P2A-R3-2, OQ-027-P2A-R3-5, R68-2, R70-2, R73-3 real fix (D-R73-3); D-P2A-OWNER-ACCEPTANCE, D-P2B-OWNER-ACCEPTANCE). Packet C gates: D-187-BEFORE-LAUNCH (Web not deployed to production until migration 187 and the rest of P3 are accepted; flag stays on in the repository); D-PROD-KEY-ROTATION (production anon + service keys rotated before production deployment; Web git history not rewritten). G6 Web minimum >= d0f8336d (D-G6-CLIENT-MINIMUMS-5). PRODUCTION NOT_APPLIED for migrations 121-185.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/owner-decisions-jf027-p2c-accept-20261017/OWNER_DECISIONS_RECORD_P2C_ACCEPT.md (SHA-256 F1C43BF2EA6F1F7FC06F49CEF887CAEF15AB46095C5F69804294ED7C6226BBC6)

# HANDOFF - JF-CLOSE-027 review 74 (D track, 2026-10-17): D-3 REPAIR_REQUIRED

- Reviewed Mobile d3 9423fbdb = one commit on 74a80fad on clean clones; Step 0 23/23 ruling ids present, live ledger == d3-rulings after-copies (18/18 files), D-3 hash file 3549/3549 re-verified; 1 diff = the 60 listed files (name-status identical), 6 design inputs hash-match (spec v1.3 69E210A5...BEB8), Phosphor 10/10 glyphs byte-equal to @phosphor-icons/core 2.1.1 (tarball sha512 / sha1 = registry dist.integrity / shasum, SHA-256 313332BE...BADD), LICENSE byte-equal; 2 own AST classifier + placement (0 UNPLACED, plant 11/11): Alerts -5 (M-001 3, O-016 2), /control -> /my-events redirect, 42 D-IA-1 moves, 60 removed entries with target reachable, 40 section 6c controls, 0 data I/O facts added, context hooks only, RPC 253; 3 tsc 0/0, node 814/814 (base 800; names 0 removed, D3-1..14 added), lang 6/6 (allow-list 270 -> 275, +5 DE Event/Ticket only), tokens + D-0 + surfaces 40/40, scanners 0, expo export android + ios exit 0; 4 own detector (glyph visibility): D-3 matrix 1856 shots, D-1b regression 1120, D-1a regression 800, long 32; 4 meaning-bearing cuts (R74-3), all other flags adjudicated (detector limitations documented); negative control at 74a80fa 928 shots fails 972 incl. 310 tab-label cuts (D-T1); 5 IA 133 checks, 123 pass, 10 fail = R74-1 / R74-2 / R74-5 (D-OQ-D3-17a gap declared, not a finding); 6 contrast full scroll both modes (pixel plate): 0 groups outside D3_CARRIED_LIST / D-TOKENS-1.1 on D-3 surfaces (13 groups on the guest sign-in screen, outside the 60 files, identical at base: OQ-R74-5); 7 S-HM-R 130/0 with the stricter D-OQ-D3-19 check, 22/22 typed sign-ins, regression 168 with only the 4 M-064 flags; 8 visual diff 44 frames x both modes: SSIM 0.61-0.83 except NAV-FEED light (S-PM feed body) and the relics sheet (R74-6); 9 OQ-D3-6/-7/-8/-10/-11/-13/-14/-15/-16/-18 quoted.
- D-3 -> REPAIR_REQUIRED. Next D: JF027-D3-R1.
- Findings: R74-1 (P3) tab accessible names are the short keys; R74-2 (P3) Tümü hides a failed ticket read; R74-3 (P4) 'kimin adına?' sheet overflows at 320 x 1.3; R74-4 (P4) DE short tab key 'Suche' changes the meaning; R74-5 (P4) organizer card stat labels are not the spec copy; R74-6 (P4) relics sheet draws English rarity labels and relic names.
- Open questions: OQ-R74-1, OQ-R74-2, OQ-R74-3, OQ-R74-4, OQ-R74-5.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review74-20261017/INDEPENDENT_REVIEW_74.md (SHA-256 874B45B1093E1EEC9FBFA5897B890C20D2B2B2D468986DEBDF4C79554C6075AE). PRODUCTION NOT_APPLIED for migrations 121-185.

D3R74-RULINGS recorded; D-3 REPAIR_REQUIRED, next JF027-D3-R1 (R74-1..6 per D-R74-RATINGS); S-OPS to run per D-SOPS-STAGES.

# HANDOFF - JF-CLOSE-027 JF027-D3-R1 implemented (D track, 2026-10-18)

- Mobile d3 90140b49 = one commit on 9423fbdb (repair of review 74). 15 files, all mapped to R1-1..R1-7.
- Proofs: tsc 0/0; node 817/817 (+D3-15/16/17, 0 removed); lang 6/6; tokens 43/43; scanners 0; RPC 253; expo android+ios 0; narrow gate 54 shots midword 0 truncation 0 contrast 0 (detector; see OQ-D3R1-1); negative control at 9423fbdb reproduces R74-1/-3/-4; a11y 20/20 full labels; diff 15 files all mapped.
- Next D: JF027-D3-INDEPENDENT-REVIEW-76 (review 76). Open: OQ-D3R1-1 wallet chip row clipped at text 1.3; OQ-D3R1-2 R1-4 "remove the DE short key"; OQ-D3R1-3 D3-15 "contains no short key" is tested as "is the full label and never equals the short key"; OQ-D3R1-4 R1-5 copy; OQ-D3R1-5 R1-6 rarity labels are drawn as gamification; OQ-D3R1-6 R1-7 evidence is unit + static (D3-17; OQ-D3R1-7 R1-1 also changes the tab screens' `title` option from the short key to the full label (react-navigation uses it as the fallback label / web document title); counted under R1-1 (accessible name), declared here.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-03-r1/D3_R1_RECORD.md (SHA-256 F11465D374DAC06E23F8D2C87D6BF83C4536FEB0447A5E0300D1046B3BFA304D). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 review 76 (D track, 2026-10-18): D-3-R1 REPAIR_REQUIRED

- Reviewed Mobile d3 90140b49 = one commit on 9423fbdb on clean clones; Step 0 21/21 ids present, d-03-r1 hash file 232/232 re-verified (record F11465D3...304D); 1 diff 15/15 files mapped to R1-1..R1-7, 1 commit on 9423fbdb, no dependency / data I/O change, Mobile RPC names 199 = 199 and table writes 15 = 15 identical (RPC 253 unchanged); 2 R74-1 yes (own dump 4 x 5 full labels, 32 TABBAR shots), R74-2 PARTIAL (ticket-read failure on Tumu yes; reservations-read failure on Tumu not repaired: R76-1), R74-3 yes (8/8 sheet probes), R74-4 yes (DE Ent-decken at every width, 0 Suche in tab bar / nav keys), R74-5 yes (TR spec copy, EN/DE/ES as declared, A-4), R74-6 yes (rarity keys 4 languages; 157 drawn relic names, 0 name keys, carried list 157/157 equal), D-OQ-R74-2 yes (static trace: 0 persona / Host setter reachable from the + sheet over 92 files incl. the create screen; base 3; hostId route param); 3 tsc 0/0, node 817/817 (base 814/814), D3-15/16/17 each fail at 9423fbdb, D3-4 rewrite declared and encodes D-OQ-R74-2 (old body fails at head); 4 narrow gate 80 shots (tab bar 32, sheet 8, Tumu 8, organizer card 8, relics 8, + 16 reservations-failure probes): midword / truncation / contrast 0 / 0 / 0; extended detector clips: known 1 (A-1 wallet chip row) + other 0 of the same kind (5 pre-existing glyph-box trims with visible centres listed separately); negative control at 9423fbdb reproduces R74-1 79/79, R74-3 8/8, R74-4 20/20 (and R74-2/-5/-6); 5 regression 12 screens x 2 modes, 390 x 1.0: 0 new cut, 0 contrast (head = base); 6 expo export android + ios EXIT 0 (Hermes .hbc both); 7 review 74 icons / IA moves / S-HM-R not re-run.
- D-3 -> REPAIR_REQUIRED. Next D: JF027-D3-R2.
- Findings: R76-1 (P3) R74-2 half-repaired: reservations-read failure still hidden on Tümü.
- Open questions: OQ-R76-1.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review76-20261018/INDEPENDENT_REVIEW_76.md (SHA-256 F67F5A969DAF952E66F868B7E509FE2F273AE636CE91BD0DF4F726B1F179A262). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-D3-R2 implemented (D track, 2026-10-18)

- Mobile d3 5f269b42 = one commit on 90140b49 (repair of review 76). 3 files, all mapped to R2-1.
- Proofs: tsc 0/0; node 818/818 (D3-18 added, 0 removed; fails at 90140b49); lang 6/6; tokens 44/44; scanners 0; RPC 253; expo export android + ios 0; renders: reservations-failure notice 16/16, ticket-fail 2/2, both-fail 2/2 with retry re-running both reads, 4 x 320x568x1.3 notice shots cut 0 / contrast 0 outside carried; negative control at 90140b49 0/16; diff 3 files all mapped to R2-1.
- Next D: JF027-D3-INDEPENDENT-REVIEW-77 (review 77). Open: OQ-D3R2-1 one notice when both fail; OQ-D3R2-2 auth-class ticket failure signs in rather than retries; OQ-D3R2-3 inline view on Tümü vs the chip's stale strip.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-03-r2/D3_R2_RECORD.md (SHA-256 F9097F6DC44741DA1ECD7FD8342DB729B3AC056D56BB44525255BDA4B92409D3). PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 review 77 (D track, 2026-10-18): D-3-R2 NO_FINDINGS

- Reviewed Mobile d3 5f269b42 = one commit on 90140b49 on clean clones; Step 0 11/11 ids present, d-03-r2 hash file 210/210 re-verified (record F9097F6D...09D3), live ledger == d-03-r2 ledger-after (18/18 files); 1 diff 3/3 files (tickets.tsx, d3-surfaces.test.mjs, lib/wallet-section.ts) all R2-1, 1 commit on 90140b49, no dependency / config / locale file, 0 added data calls outside tests, Mobile RPC names and table writes identical, union with Web cabcc40a 253 (multi 256) = recorded 253, 0 missing / 0 extra; wallet-section.ts read in full, other callers 2 (app/venue/[id]/index.tsx, tests/venue-customer-nf09.test.ts), unchanged: 77/77 base-vs-head cases of the pre-existing exports identical, nf09 Deno test identical per test at both commits (23 pass / 1 pre-existing fail), Venue screen + section-param landing renders 4/4 identical (pixel-exact); 2 R76-1 closed: 26 own probes at 390 (reservations failure 16 = 4 lang x 2 mode x with / without tickets; tickets fail / both fail / both ok-empty tr x 2 mode; + partial venue-RPC failure and Biletler chip) 26/26 as required, notice present in every failure state, empty view only in both-ok-empty, one notice when both fail (A-2); retry trace 6/6 (Tekrar dene re-issues exactly the failed reads: reservations -> get_my_reservations_v2 + list_my_venue_reservations_v1, tickets -> get_my_tickets_v3, both -> all three); negative control at 90140b49 reproduces R76-1 (20/20 reservations-failure probes without notice, 8/8 zero-ticket probes draw the empty view, both-fail retry re-reads tickets only); 3 tsc 0/0, node 818/818 (base 817/817), D3-18 fails at 90140b49 (head test alone: import; + head util on base app code: screen-wiring assertion), D3-5 / D3-16 body changes declared and not weaker (old bodies fail at head only on the pins R2 changed; the Tumu ListEmptyComponent pin moved to D3-18, stricter); 4 narrow gate Etkinliklerim 96 shots (6 states x 390x844 / 320x568 x text 1.0 / 1.3 x 2 modes x tr + de): mid-word / truncation / contrast-outside-carried 0 / 0 / 0, A-1 chip row excluded (18 shots, all at 320), plant control 3/3 kinds detected; 5 expo export android + ios EXIT 0 (2810 / 2807 modules, Hermes .hbc both), clone clean; 6 regression 6 D-3 screens (Rezervasyonlar chip, Biletler chip, ME-ORG host, MGMT-HOST, RELICS, PROFILE) x 2 modes, tr, 390 x 1.0: 12/12 identical to 90140b49 (text, detector results, pixels); 7 items closed by review 76 not re-run.
- D-3 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE. Next D: JF027-D3-OWNER-ACCEPTANCE.
- Findings: none.
- Open questions: OQ-R77-1.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review77-20261018/INDEPENDENT_REVIEW_77.md (SHA-256 A6E96ECF7B2A72395195D21456E358961F554D654E950C76A924E802CCC6A6B6). PRODUCTION NOT_APPLIED for migrations 121-185.

D3-ACCEPT recorded: D-3 ACCEPTED_BY_OWNER at Mobile 5f269b42 (mobile_accepted_head; web d0f8336d unchanged; G6 Web >= d0f8336d, Mobile >= 5f269b42, not reached while S-FEED-CHIP-1 is open); next D JF027-D-NEXT (D-EC / D-4 packages pending).

S-OPS-1 recorded (S track): operations cleanup stages 1-3 IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW (31 zips archived + removed, 44 DELETE rows, 11 review dirs (r64-clone empty root locked), docker 39 containers / 47 volumes removed); EV-JF027-SOPS-1-20261018; S pointer unchanged; OQ-SOPS1-5/-6/-7 carried to S-OPS-2 / Packet C, OQ-SOPS2-1/-2 open.

S-OPS-2A recorded (S track): final-integrated-mobile-v1 fast-forwarded 74a80fad -> 5f269b42 (OQ-D3-ACCEPT-1; Web / Platform integration branches unchanged); handbook .gitignore ignores .env / .env.* (commit 6466e6b7, OQ-SOPS1-6 handbook part; platform repos with P3); EV-JF027-SOPS-2A-20261018; no status, pointer, accepted head or G6 change.

SOPS-RULINGS recorded (S track): 16 Owner decisions (D-OQ-SOPS1-1..8, D-OQ-SOPS1-PGTEST, D-SOPS-1-OWNER-CLOSE, D-SOPS-2A-CLOSE, D-SOPS-2B-CLOSE, D-LEDGER-SNAPSHOT, D-LEDGER-EOL, D-SOPS-IMAGES, D-SOPS-2-SCOPE); S-OPS-1 CLOSED_BY_OWNER_RULING (no independent review); handbook .gitattributes makes the ledger byte-exact (commit 2be9ccd3); EV-JF027-SOPS-RULINGS-20261018; S pointer JF027-S-PW; no other status, pointer, accepted head or G6 change.

P3-RULINGS recorded (AE track): 13 Owner decisions for P3 = migrations 186-190 (D-P3-RENUMBER-7, D-186-SPEC, D-187-SPEC, D-187-CLIENT, D-188-SPEC, D-189-SPEC, D-190-SPEC, D-OQ-SDB-3-RULED, D-P3-PROOF, D-P3-ORDER, D-P3-OUT-OF-SCOPE, D-P3-GAP-CLOSE, D-P3-OWNER-GATE; brief says 14, section 2 names 13; D-OQ-SDB-3 recorded as D-OQ-SDB-3-RULED because the gate rejects duplicate ids); EV-JF027-P3-DOSSIER-20261018 and EV-JF027-SFEED-DOSSIER-20261018 registered (READ_ONLY); AE pointer JF027-P3 brief issued (P3-RULINGS); no status, accepted head or G6 change; PRODUCTION NOT_APPLIED for migrations 121-185.

# HANDOFF - JF-CLOSE-027 JF027-P3 implemented (AE track, 2026-10-18)

- Platform p3-platform e96c6518 da5373ca 350e546b 66e2fe7c 1e41d70c (five commits 186-190 on 268f1745); Web p3-web e80eacb4 (one commit on d0f8336d). P3 -> IMPLEMENTED_AWAITING_INDEPENDENT_REVIEW. PASS IS NOT CLOSURE. No sub-agents.
- Proofs: chain wN/rN/tN/gN rc 0 x5, catalogue EQUAL w185; 028E +5 rows, 49 plants, battery 401/410 caught 0 missed; contracts 1,206 pass (3 pre-existing failing files); 187 timing 215 / 283 / 3.8 ms; Web e80eacb suites green, PG 4/4, scanners 0, sweep AE 0; flows 9/9, r1 14/14, p2b 17/17, perf max 338 ms, review-75 probes 6/6 (P1 no partial / no overwrite).
- Open: OQ-P3-1, OQ-P3-2, OQ-P3-3, OQ-P3-4, OQ-P3-5, OQ-P3-6, OQ-P3-7, OQ-P3-8, OQ-P3-9, OQ-P3-10, OQ-P3-11 (record).
- Next: JF027-P3-INDEPENDENT-REVIEW (review 79; clean session): independent review of JF027-P3 at Platform p3-platform 1e41d70c (five commits 186-190 on 268f1745: e96c6518 da5373ca 350e546b 66e2fe7c 1e41d70c) and Web p3-web e80eacb4 (one commit on d0f8336d) against D-186-SPEC .. D-190-SPEC, D-187-CLIENT, D-P3-PROOF, D-P3-ORDER; the 24 open-items rows; perf on a quiet bench (D-PERF-BENCH); OQ-P3-n to the Owner. Acceptance per D-P3-OWNER-GATE. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-190.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p3-20261018/TASK_RECORD_JF027_P3.md (SHA-256 969075EC2817555881877D9D338FB94E0FE2F9E8700607C2741563A6AA182DD0)

# HANDOFF - JF-CLOSE-027 independent review 79 of JF027-P3 (AE track, 2026-10-19)

- Verdict: REPAIR_REQUIRED. Findings R79-2 (P2, repair: one-call split / merge of an area with a Sold-here product refused PRODUCT_AREA_MAPPING_FAILED on the production-order (TEST_ONLY-substitute) chain), R79-1 (P3, repair: a wall opened by open_city_wall_v1 refuses every client upload: geo_required with no location), R79-3 (P4: record / comment / ledger accuracy). Everything else verified: chains, 186 Step 0 and (a)+(d), A-1 cells pass on the substitute chain (O02, R04 MA), 187 own tests 30/30 and timing on a quiet bench, 188, 189 matrix and lock re-check, 028E, contracts, Web suites, gates, flows and own probes. P3 -> REPAIR_REQUIRED.
- R79-2 (proposed P2, repair): On the production-order chain (TEST_ONLY-substitute full chain, which runs 20260917120006) a one-call split or merge of an area that has a Sold-here product is refused PRODUCT_AREA_MAPPING_FAILED: save_event_area_plan_v2 applies p_products after the operations, so set_event_area_products_v1 writes allowed_section_keys that still name the area the same call deleted, and 20260917120006's trigger _sync_event_ticket_product_areas_trigger_v2 refuses a key with no area. The 10-skip chain skips 20260917120006, so every P3 proof passed there. Repro: out/item4/R79_187_FULLCHAIN_SPLIT_MERGE_run1.txt (scripts/r79/r79_187_fullchain.py): substitute_f190 merge_one_call and split_one_call FAIL PRODUCT_AREA_MAPPING_FAILED, control_v1_order_separate_calls PASS; 10skip_w190 all PASS. Raiser: _sync_event_ticket_product_areas_v2 line 14 <- trigger <- set_event_area_products_v1 line 76 <- save_event_area_plan_v2 line 418 (logs/r79_187_run5_f190_console.txt, out/item4/R79_187_RESULTS_run5_substitute_chain.txt B04; out/item8/behaviour/area_plan_save_v2_behavior_on_f190.txt).
- R79-1 (proposed P3, repair): open_city_wall_v1 creates the wall Event without a location and with geo_required = true (the events column default), so every client upload to a wall opened by 190 is refused by create_event_media_v2: GEO_REQUIRED without coordinates, EVENT_MISSING_LOCATION with the city centre's coordinates. The city relic is never awarded through the client path on such a wall. Repro: out/item7/R79_190_GEO_run1.txt: W08 FAIL (wall Event geo_required true, location_lat / location_lng null, location_radius_m 1000; create_event_media_v2 -> GEO_REQUIRED / EVENT_MISSING_LOCATION); W09 control PASS (the same client upload on a wall that carries the city's location succeeds and awards relic_city_istanbul).
- R79-3 (proposed P4, routed to record / comment correction in the next AE pass (JF027-P3-R1)): Accuracy: (a) the task record says the 028E passing rows go 68 -> 73; the implementer's own files and review 79's runs show 67 -> 72 (w185 PASS 67, w190 PASS 72, FAIL 6 on both); (b) Web dashboard/src/pages/area-plan/api.ts names migration 187 as 'Platform p3-platform 663535f0', a commit of the first, re-created set that is no longer on the branch (the 187 bytes are identical to da5373ca); (c) the ledger's P3 node (CHECKLIST.json jf027_p3_20261018_jf027_p3.deviations) lists 8 deviations and omits the record's deviation 4 (D-KEEP-LOGS: contracts run 1 overwritten), which the record itself declares; its proofs.028e repeats '68 -> 73'. Repro: out/item8/028E_SUMMARY.txt; p3-20261018/out/186/028e/028E_w185.txt and out/190/028e/028E_w190.txt; git -C web show e80eacb4:dashboard/src/pages/area-plan/api.ts (line 2); CHECKLIST.json at handbook commit 2ce7569 (task JF-CLOSE-027, key jf027_p3_20261018_jf027_p3).
- Open questions: OQ-R79-1: production legacy wall. The production Izmir wall (Event 537f24b1..., kept live by 20260605_restore_izmir_city_memory_wall.sql and matched by title) is backfilled by 190 only if it carries a city_id (D-190-SPEC: 'with a city_id'). If it does not, open_city_wall_v1(Izmir) creates a second Izmir wall Event (shown with a seeded NULL-city wall: out/item7/R79_190_run3.txt W06). Is a production data check / title backfill wanted before S-FEED? | OQ-R79-2: idx_events_one_per_city is unique on city_id for every system-managed Event, not only city_memory. A system-managed Event of another type (e.g. 'system') with a city_id makes open_city_wall_v1 for that city fail with a raw unique_violation (23505) instead of a CITY_* code (W06). Accept as data-dependent, or guard? | OQ-R79-3: the 10-skip chain's skip set depends on the reference worktree's mixed CRLF / LF bytes (an all-LF checkout skips 3, implementer deviation 2; review 79 had to mirror 574 files to reproduce the review-59 w185 catalogue). Should the test chain's bytes be pinned (e.g. an archived byte set) so D-TESTCHAIN-SKIP10 is reproducible from git alone? | OQ-R79-4: R79-2 shows behaviour that differs between the 10-skip chain and the production-order chain beyond the two A-1 cells. Should P3's behaviour proofs be required on the TEST_ONLY-substitute chain before acceptance (not only at the Packet C restored-production-clone gate)? | OQ-R79-5: flow P on a quiet bench: 1 of 162 samples over three runs exceeded 500 ms (567 ms, "plan name", run 1: 53/54); runs 2 and 3 54/54 (max 401 / 361 ms). Does D-P3-OWNER-GATE's "perf budget met on a quiet bench" read as met?
- Next: JF027-P3-R1 (AE track; brief pending, Owner): repair of review 79 R79-2 (187 order on the production chain; Owner ruling on D-187-SPEC (3) first) and R79-1 (190 wall Event geo; Owner ruling on the geo policy), R79-3 corrections; OQ-R79-1..4 to the Owner. PRODUCTION NOT_APPLIED for migrations 121-190.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review79-20261019/INDEPENDENT_REVIEW_79.md (SHA-256 65CC50F13C13492CB32F5BAE2EB596BDAF50087663826675D4F7ECD7346DD65C); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review79-20261019.

P3R79-RULINGS recorded (AE track): 9 Owner decisions after review 79 (D-R79-RATINGS, D-187-SPEC-3A, D-190-SPEC-1A, D-P3-PROOF-2, D-R79-CARRY, D-P3-R1-SCOPE, D-OQ-R79-1, D-OQ-R79-2, D-OQ-R79-4; source "review 79 bridge"); EV-JF027-P3R79-RULINGS-20261019 registered; AE pointer JF027-P3-R1 brief issued (P3R79-RULINGS; next AE after R1 = JF027-P3-INDEPENDENT-REVIEW-80 per D-P3-R1-SCOPE); P3 stays REPAIR_REQUIRED; no status, accepted head or G6 change; PRODUCTION NOT_APPLIED for migrations 121-190.

# HANDOFF - JF-CLOSE-027 JF027-P3-R1 implemented (AE track, 2026-10-19)

- Platform p3-platform 9e6a8381 dc6d8e76 120409cc (three commits on 1e41d70c); Web p3-web 0a7a1206 (one commit on e80eacb4). P3 stays REPAIR_REQUIRED. PASS IS NOT CLOSURE. No sub-agents.
- Proofs: both chains: 187 38/38, 190 18/18 behaviour rows; review-79 repro 6/6; timing w/f 237.8/221.2, 295.2/295.2, 3.9/3.6, split 324.7/349.7 ms; 028E [p3-*] 51/51 per chain; contracts 1,207 (same 3 prior failures); Web 618 / 899 / 114, flows 14/14 both worlds, P max 291 / 355 ms
- Open: OQ-P3R1-1, OQ-P3R1-2, OQ-P3R1-3, OQ-P3R1-4, OQ-P3R1-5, OQ-P3R1-6, OQ-P3R1-7 (record).
- Next: JF027-P3-INDEPENDENT-REVIEW-80 (review 80; clean session): independent review of JF027-P3-R1 at Platform p3-platform 120409cc (three commits on 1e41d70c: 9e6a8381 dc6d8e76 120409cc) and Web p3-web 0a7a1206 (one commit on e80eacb4) against D-187-SPEC-3A, D-190-SPEC-1A, D-P3-PROOF-2 (both chains), D-P3-R1-SCOPE (the declared 188 / 189 hash-pin commit), D-R79-CARRY (OQ-P3-4 characterisation); OQ-P3R1-n to the Owner. PASS IS NOT CLOSURE. PRODUCTION NOT_APPLIED for migrations 121-190.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p3-r1-20261019/TASK_RECORD_JF027_P3_R1.md (SHA-256 873EBC3D02572D1E598D7E3C1837E70667A739AA2D9E3DE4CDE7527A60B4838C)

# HANDOFF - JF-CLOSE-027 independent review 80 of JF027-P3-R1 (AE track, 2026-10-19)

- Verdict: PASS. No P1 / P2; R80-1 P3, R80-2..6 P4; both chains rebuilt from scratch, every catalogue EQUAL the record; 187 order per D-187-SPEC-3A; review-79 repro 6 / 6; 190 geo 5 / 5 and race CITY_WALL_CONFLICT on both chains; timing within budget; flows-r1 14 / 14 both worlds; 028E 412 / 403 / 0 both. P3 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R80-1 (proposed P3): A backfilled title-only city_memory wall (the production İzmir shape) keeps no location and geo_required true; client uploads to it are refused EVENT_MISSING_LOCATION on both chains (R79-1 symptom remains for backfilled walls; per D-190-SPEC-1A)
- R80-2 (proposed P4): P3-R1-PINS dc6d8e76 also changes the manifest sha256 and the runbook PIN of 188 / 189 (file-SHA pins forced by the literal change), not declared in the record; 188 / 189 themselves change only 3 literals on 2 lines each
- R80-3 (proposed P4): P3-R1-187 commit message says 55 widened contract tests; counted 53 (52 + runbook contract test)
- R80-4 (proposed P4): Inline (ii) matches set_event_area_products_v1 on 15 / 15 parity inputs; a non-uuid area_id answers INVALID_EVENT_LAYOUT_AREA {index:null} instead of 22P02; no committed parity test (drift caught only by body-md5 pins)
- R80-5 (proposed P4): A p_products entry may name an area the same call deletes; accepted, one revision step, mapping silently removed in (iii)
- R80-6 (proposed P4): Swapping Sold-here products between two existing areas in one call is refused PRODUCT_SECTION_MAPPING_ORPHANED in either entry order (per-entry orphan check in (ii))
- Open questions: OQ-R80-1: does A-PINS cover the forced file-SHA pins of 188 / 189 (manifest, runbook, contract tests)? | OQ-R80-2: commerce mode reads single-key client patches ({ticketSales:true} / {reservation:true}) as none for all 12 callers incl. 188 public_cta; helper or writers? | OQ-R80-3: substitute-chain buckets should be created by the builder (Packet C harness)
- Next: JF027-P3-ACCEPT: Owner acceptance of P3 (186-190 at Platform 120409cc, Web 0a7a1206) per D-P3-OWNER-GATE; rate R80-1..6 and rule OQ-R80-1..3, OQ-P3R1-1..7 and A-6 (D-R79-CARRY); record A-PINS. PRODUCTION NOT_APPLIED for migrations 121-190.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review80-20261019/INDEPENDENT_REVIEW_80.md (SHA-256 B8CA7C5C1A7F240B5CDE00A2E1268F9990B76301F9E9EA867094FD701E9C2CED); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review80-20261019.

P3-ACCEPT recorded (2026-10-20): P3 (186-190) ACCEPTED_BY_OWNER at Platform 120409cc / Web 0a7a1206; G6 Platform >= 120409cc, Web >= d0f8336d, Mobile >= 5f269b42 (D-G6-MINIMUMS-7, not reached while S-FEED-CHIP-1 is open); next AE SFEED-RULINGS; P4-PLATFORM carries migration 191 (R80-1). PRODUCTION NOT_APPLIED for migrations 121-190.

SFEED-RULINGS recorded (2026-10-20): 11 ids (D-FEED-1, D-MEDIA-1, D-EDITOR-REMOVAL, D-VIEWER-1, D-UGC-REPORT-FLOW-DESIGN, D-CITY-WALL-CLIENT, D-RELIC-NAMES, D-VIDEO-STATES, D-SFEED-SCOPE, D-SFEED-PROOF, D-SFEED-REVIEW); S-FEED RULED · implementer next on d1a-mobile 5f269b42, next S-FEED then review 81; P3 / AE -> P4-RULINGS (16 P4-PLATFORM rows compiled); OQ-R80-2 / OQ-R80-3 pending. PRODUCTION NOT_APPLIED for migrations 121-190.

S-FEED implemented (2026-10-20): Mobile sfeed fdfccec2 (5f269b42 + S-FEED-1..8, 0 sub-agents); unit 32/32, behaviour 44/44, narrow 4/4 x 2 + CHIP-1, e2e 13/13, tsc green, lint 0 new, expo export android + ios; 10 deviations, OQ-SFEED-1..17; IMPLEMENTED · awaiting review 81 (pointer REVIEW-81); record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-feed-20261020/TASK_RECORD_JF027_S_FEED.md. PRODUCTION NOT_APPLIED for migrations 121-190.

P4-RULINGS recorded (2026-10-20): 13 ids (D-P4-SCOPE, D-P4-RETIRE, D-P4-PROOF, D-OQ-P3-4, D-OQ-R80-3-BUCKETS, D-OQ-P3-3, D-OQ-P3-6, D-OQ-P3-7, D-OQ-P3-9, D-RELIC-NAMES-1A, D-FEED-1A, D-FEED-1B, D-DESIGN-D4D7-1); P4-PLATFORM RULED · implementer next on p3-platform 120409cc (migrations 191-196 + parity test), then review 82; P4-11..16 -> P5-RETIRE; OQ-P3-3/4/6/7/9 and OQ-R80-2/3 closed; AE pointer P4-PLATFORM. PRODUCTION NOT_APPLIED for migrations 121–196.

# HANDOFF - JF-CLOSE-027 independent review 81 of JF027-S-FEED (S track, 2026-10-20)

- Verdict: REPAIR_REQUIRED. 0 P1, 1 P2 (R81-1 viewer own-media menu), 4 P3, 5 P4; all proofs re-ran green (unit 32/32, node 850/850, behaviour 44/44, e2e 13/13, narrow 4/4 x 2 + CHIP-1, expo export android + ios EXIT 0, lint 20 = base, i18n 322 new keys 4/4). S-FEED -> REPAIR_REQUIRED.
- R81-1 (proposed P2): D-VIEWER-1 own media ⋯ (Gizle / Sil) not wired in the Event gallery and city wall viewers: the uploader's ⋯ shows only Vazgeç (X1a, X1c)
- R81-2 (proposed P3): Focal probe selects events.cover_focal; D-P4-SCOPE 194 rules event_media.focal_x/focal_y via the media write RPC param, so the S-FEED probe never flips on
- R81-3 (proposed P3): Organizer grid Bildirilen / Bildirimleri gör need report_count / report_reasons, supplied only by the plant's P3 extension; not at 120409cc and not in P4 193
- R81-4 (proposed P3): Video > 60 s: range UI + 5 candidates, then only the still is published and the video is not uploaded (D-MEDIA-1: in-app range trim; DEV-SFEED-7)
- R81-5 (proposed P3): Profile Bildir and message long-press still open the legacy 4-reason ReportSheet (D-UGC-REPORT-FLOW-DESIGN: one 7-reason sheet; DEV-SFEED-6)
- R81-6 (proposed P4): D-FEED-1A cross-fade (150 ms) runs on every first frame, also when the cover is the first frame (visual no-op)
- R81-7 (proposed P4): Two test edits beyond the sanctioned one: count pins 236/119 and 432 (declared DEV-SFEED-2 / -8; necessary consequents)
- R81-8 (proposed P4): Feed first render ~1.4-1.6 s dominated by a ~0.93 s idle pre-existing boot gate (appDataReady) before the session + feed reads; feed RPC 17-21 ms
- R81-9 (proposed P4): Unknown uploader name renders 'Birisi' in block copy ('Birisi kişisini engellemek ister misin?')
- R81-10 (proposed P4): 8 host-scoped relics (165 in code) have no relic_name key; literal fallback (identical English)
- Open questions: OQ-R81-1: should P4 193 also return report_count / report_reasons for the organizer grid (R81-3)? | OQ-R81-2: P4 193 submit_report_v1 should keep the check order kind -> reason -> existence so the S-FEED nil-uuid probe reads REPORT_TARGET_UNAVAILABLE; add a P4 behaviour row? | OQ-R81-3: move the focal probe to the 194 param in S-FEED-R1 or at P4 integration (R81-2)? | OQ-R81-4: production line wording 121-190 (brief) vs 121-196 (P4-RULINGS) for later bridges?
- Next: S-FEED-R1: repair of review-81 finding R81-1 (P2: D-VIEWER-1 own-media Gizle / Sil in the Event gallery and city wall viewers) on Mobile sfeed fdfccec2; the Owner rules R81-2..5 (P3) fix-or-carry and OQ-R81-1..4; then independent review. PRODUCTION NOT_APPLIED for migrations 121-190.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review81-20261020/INDEPENDENT_REVIEW_81.md (SHA-256 FE3630DA07A60A9F79BF6A604BC79B6C29780949024F8CBA2B9A1E7268686D21); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review81-20261020.

# HANDOFF - JF-CLOSE-027 S-FEED-R1 repaired (S track, 2026-10-20)

- Mobile sfeed 8a7c5d2d = fdfccec2 + S-FEED-R1-R81-1..6 (0 sub-agents): R81-1 / -2 / -4 / -5 / -6 fixed, R81-3 tolerated (carry to P4), R81-7..10 carried.
- Proof: unit 38/38, node 856/856, behaviour 44/44 + R1 UI tap 7/7 + no plant 2/2, e2e 13/13, narrow 4/4 x 2 + CHIP-1, expo export android + ios EXIT 0.
- 6 declared deviations; OQ-SFEED-R1-1..6 (OQ-SFEED-R1-5: review 82 number shared with D-P4-PROOF). OQ-R81-1 / -3 answered, OQ-R81-2 needs Owner.
- S-FEED -> REPAIRED · awaiting review 82; next S / global = REVIEW-82. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-feed-r1-20261020/TASK_RECORD_JF027_S_FEED_R1.md (SHA-256 629ACF55BB27EA061CF3CEC7EF92DD3F6C478B7E6E87F0D6337C93F7071DF335). PRODUCTION NOT_APPLIED for migrations 121-196.

# HANDOFF - JF-CLOSE-027 independent review 82 of JF027-S-FEED-R1 (S track, 2026-10-20)

- Verdict: PASS. R81-1 Gizle / Sil work from the Event gallery and the city wall (R1 tap 7/7 rerun; reviewer UI 9/9 incl. non-owner absence, Sil without Gizle, unhide, server FORBIDDEN for non-owners); R81-2 probe event_media.focal_x/y off at 120409cc, on with a probe-only plant, no client focal write; R81-3 chip absent without report_count, present with the number when planted; R81-4 > 60 s refused, range picker UI gone; R81-5 one 7-reason sheet from profile and message long-press, old sheet gone with 0 importers; R81-6 conditional, fades in practice (no feed data names the cover frame); R81-7..10 unchanged; proof rerun green (unit 38/38, node 856/856, behaviour 44/44, e2e 13/13, narrow 10/10, expo export android + ios EXIT 0). Findings P1 0 / P2 0 / P3 1 / P4 2.
- Findings: R82-1 (proposed P3): after a viewer Sil the deleted photo stays in the Event's Oylama module until a reload (onOwnMediaChanged refreshes only the gallery); R82-2 (proposed P4): 15 messages:report.* strings x 4 locales of the deleted sheet have no code consumer (kept only by a Deno pin; OQ-SFEED-R1-6); R82-3 (proposed P4): R1 tap test: gallery Sil criterion confounded by the preceding Gizle; no non-owner case (covered by the reviewer's X1-X6)
- S-FEED -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE; next S / global = S-FEED-ACCEPT. Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review82-20261020/INDEPENDENT_REVIEW_82.md (SHA-256 A2AF2632D30B11C2BA96F56BA58B256EEBABC8A5921B35E77EFBB104AFA49090). PRODUCTION NOT_APPLIED for migrations 121-196.

S-FEED-ACCEPT recorded (2026-10-20): S-FEED ACCEPTED_BY_OWNER at Mobile sfeed 8a7c5d2d; S-FEED-CHIP-1 closed; G6 Mobile >= 8a7c5d2d, Web >= d0f8336d, Platform >= 120409cc (D-G6-MINIMUMS-8); 10 ids (D-SFEED-OWNER-ACCEPTANCE, D-G6-MINIMUMS-8, D-R81-RATINGS, D-R82-RATINGS, D-OQ-SFEED-R1-1, D-OQ-SFEED-R1-3, D-OQ-SFEED-R1-5, D-P4-PROOF-1A, D-OQ-SFEED-R1-6, D-P4-SCOPE-1B); R82-1 fix in D-2; next S / global D2-RULINGS (Owner-pending: OQ-SFEED-R1-2, OQ-SFEED-R1-4, OQ-R81-2, OQ-SFEED-1, OQ-SFEED-2, OQ-SFEED-3, OQ-SFEED-4, OQ-SFEED-5, OQ-SFEED-6, OQ-SFEED-8, OQ-SFEED-9, OQ-SFEED-10, OQ-SFEED-12, OQ-SFEED-13, DEV-SFEED-1, DEV-SFEED-5, DEV-SFEED-9). PRODUCTION NOT_APPLIED for migrations 121–196.

# HANDOFF - JF-CLOSE-027 P4-PLATFORM implemented (AE track, 2026-10-20)

- Platform p4 ea73673c = 120409cc + P4-191 / P4-192 / P4-PINS / P4-193 / P4-194 / P4-195 / P4-196 / P4-PARITY (0 sub-agents): migrations 191-196 (versions of D-P4-SCOPE), the parity test.
- Both chains: rc 0 per step (substitute: verbatim PREIMAGE_DRIFT, neutralized copy applied); catalogue deltas identical; behaviour 0 regressions; timing 192 / 193 within budget; 028E [p4-*] 41/41 caught each chain; contracts as at 120409cc.
- Owner answers in session: 193 seven reasons, report_count open only, 194 historical preflights not edited, 196 no new column. 11 declared deviations; OQ-P4-1..12.
- P4-PLATFORM -> IMPLEMENTED · awaiting review 83; next AE = REVIEW-83; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p4-platform-20261020/TASK_RECORD_JF027_P4.md (SHA-256 5BF87840A3B58E3646606C3BC11B95D0ADBA879B714CD138E2255960C83D9BD4). PRODUCTION NOT_APPLIED for migrations 121-196.

# HANDOFF - JF-CLOSE-027 independent review 83 of JF027-P4-PLATFORM (AE track, 2026-10-20)

- Verdict: PASS. 0 P1, 0 P2, 2 P3, 4 P4 (R83-1..R83-6); both chains from scratch: rc 0 per step 191-196 (substitute: verbatim PREIMAGE_DRIFT, neutralized applied), catalogues EQUAL to the record and review 80, deltas 0/2/27/12/3/1, skip-set differences 29/186; behaviour 887 cells 0 regressions; contracts 149/152 files 1,262 tests, P4 43/43, 3 pre-existing failures identical at 120409cc; 028E 453/444/0/8 both, [p4-*] 41/41; timing 192 <= 0.029 ms median, 193 max 10.1 ms P4-PLATFORM -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R83-1 (proposed P3): 193 behaviour row R193_media_deleted_by_the_host_auto_resolves is nondeterministic (status order by created_at, id within one transaction); fails 3/8 (w196) and 4/8 (f196); behaviour correct
- R83-2 (proposed P3): An Ops hide (ops_moderate_media_v1) sets hidden_by_host, which the Host undoes with host_moderate_media_v1 unhide; Ops takedown by hide not durable (needs Owner)
- R83-3 (proposed P4): OQ-P4-1: 192 commits on a 190 chain only where 191 is a no-op; 191 then refuses forever (ledger gap); runbook mode-192 comment overstates the guard; moot under ordered application
- R83-4 (proposed P4): ops_moderate_media_v1 refuses OPS_REQUIRED with 42501 while the sibling report Ops RPCs use P0001 (same predicate and message)
- R83-5 (proposed P4): Media reports of a soft-deleted Event stay open; ops_list_reports_v1 refuses the resolved_target_deleted filter (OQ-P4-4 / -7 family)
- R83-6 (proposed P4): Ledger P4 node carries no snapshot hash; snapshot 1ef77ed0 identified from handbook history
- Open questions: OQ-R83-1: Ops hide durable against the Host (separate flag) or Host-reversible? (R83-2) | OQ-R83-2: fix the nondeterministic 193 row at P4-ACCEPT / P4-R1 or carry to Packet C? (R83-1) | OQ-R83-3: Packet C runbook: state 191 before 192 (and correct the mode-192 comment) or give 191 a pinned footprint? (R83-3 / OQ-P4-1) | OQ-R83-4: accept the timing run on a bench with another session's d2-* stack up (CPU 8.8 %), or re-time at Packet C?
- Next AE: P4-ACCEPT: Owner acceptance of JF027-P4-PLATFORM at Platform p4 ea73673c (review 83 PASS: 0 P1, 0 P2, 2 P3, 4 P4 (R83-1..R83-6); both chains from scratch: rc 0 per step 191-196 (substitute: verbatim PREIMAGE_DRIFT, neutralized applied), catalogues EQUAL to the record and review 80, deltas 0/2/27/12/3/1, skip-set differences 29/186; behaviour 887 cells 0 regressions; contracts 149/152 files 1,262 tests, P4 43/43, 3 pre-existing failures identical at 120409cc; 028E 453/444/0/8 both, [p4-*] 41/41; timing 192 <= 0.029 ms median, 193 max 10.1 ms); the Owner records D-P4-SCOPE-1A there and rates R83-1..6. PRODUCTION NOT_APPLIED for migrations 121-196.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review83-20261020/INDEPENDENT_REVIEW_83.md (SHA-256 55AA0FB05CC0B484D657B70669C201A8BB2E4C82F112E7FA80A8CFE156CECFB2); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review83-20261020.

# HANDOFF - JF-CLOSE-027 D-2 implemented (D track, 2026-10-20)

- Mobile d2 e28aea1c = 8a7c5d2d + 15 commits (d13f509 D2-10 (1), ff04276 D2-1, d8246b5 D2-2, 22f8f40 D2-3, 7763c06 D2-4, bbde91e D2-5, ef937e2 D2-6, d7bf9b9 D2-7, 6ed7095 D2-8, 7eceda3 D2-9, 242c564 D2-10 (2), 1e9446f D2-3 (fix), 7208983 D2-1 (fix), f3dd34c D2-7 (fix), e28aea1 D2-2 (fix)); 0 sub-agents; not pushed.
- Proof: unit 38/38, suite identical to base, tsc 0, lint 0 new, behaviour 12/12, e2e 11/11, narrow 8/8, R82 9/9, expo export ok; map first render 2068-2775 ms (E4), detail 914 ms.
- deps: expo-calendar ~15.0.8 only; 26 declared deviations; OQ-D2-1..10.
- IMPLEMENTED · awaiting review 84; next S: REVIEW-84. D2-RULINGS is folded into D-2-ACCEPT. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-2-20261020/TASK_RECORD_JF027_D2.md (SHA-256 2B3F8B8B631406DFE6FC70AE72E2365FA33E121CE7F38812C8E25FF4C0F0EE05).
- PRODUCTION NOT_APPLIED for migrations 121-196.

P4-ACCEPT recorded (2026-10-20): P4-PLATFORM (191-196 + parity) ACCEPTED_BY_OWNER at Platform p4 ea73673c; G6 Platform >= ea73673c, Mobile >= 8a7c5d2d, Web >= d0f8336d (D-G6-MINIMUMS-9); 7 ids (D-P4-OWNER-ACCEPTANCE, D-G6-MINIMUMS-9, D-P4-SCOPE-1A, D-R83-RATINGS, D-OQ-P4-2, D-OQ-P4-6, D-OQ-R83-4); R83-1..5 carried to P5, R83-6 recorded here; next AE P5-RULINGS (Owner-pending: OQ-P4-4, OQ-P4-5, OQ-P4-7, OQ-P4-10, OQ-P4-11, OQ-P4-12, OQ-R83-2, OQ-R83-3). PRODUCTION NOT_APPLIED for migrations 121–196.

# HANDOFF - JF-CLOSE-027 independent review 84 of JF027-D-2 (D track, S pointer, 2026-10-20)

- Verdict: REPAIR_REQUIRED. 1 P1 (R84-1, dossier hash mismatch, P1 by the brief's rule; D-2 code unaffected), 0 P2, 2 P3, 6 P4 (R84-1..R84-9); on Platform ea73673c: unit 38/38, suite 894/894, behaviour 12/12, e2e 11/11, narrow 8/8, export ok; OQ-D2-6 = 10-skip chain harness (production-order chain issues free and paid plan tickets) D-2 -> REPAIR_REQUIRED.
- R84-1 (proposed P1): Dossier input hash mismatch: D2_DOSSIER.md bytes D9422326 (CRLF) vs recorded 0780D071 (LF content); generate_dossier.py hashes the LF string, writes text mode; P1 by the brief's rule, D-2 code unaffected
- R84-2 (proposed P3): Board Purchase 8 drawn only in its map: the v5 seat picker keeps the legacy chrome (Yer Seçimi header, indigo 1/1, A6 pills, EUR 35.00 dock, indigo '1 Bilet Satın Al' CTA); the record's 'only the v5 path follows the boards' is inaccurate for the seat picker
- R84-3 (proposed P3): Adopted R82-3 X7 is gated on report_count in the RPC body, not on its precondition; on ea73673c (193) it runs in the no-plant world without a reported e2 item and fails: adopted set 9/10 on every stack >= the accepted Platform
- R84-4 (proposed P4): buy-ticket calls get_event_seat_availability_v3 on every open and discards it for plan Events (undeclared); a refused call per plan purchase after P5-RETIRE
- R84-5 (proposed P4): Three of four fix-commit regression tests are source-text regex pins (7208983, f3dd34c, e28aea1); only 1e9446f is behavioural
- R84-6 (proposed P4): D-2 harness rows encode the 120409cc server: S-FEED pre B1/B2 and R1 T4 flip on ea73673c (193 widened enum, 194 focal columns); P4-aware expectations needed before Packet C reuse
- R84-7 (proposed P4): Area price tier = lowest effective price over all area products, not the basket's: a Genel EUR 35 basket sees Parter A as EUR 25 in the legend / 'EUR 25den' in the dock
- R84-8 (proposed P4): Platform (P5): get_my_ticket_by_id_v2 on the production-order chain returns empty section_label / section_type for a plan-seat ticket; wallet Koltuk row shows 'A1' without the area
- R84-9 (proposed P4): Platform (P5): get_event_seat_availability_v5 takes 2.0 s server-side on a 2,000-seat / 50-area plan (389 KB); it dominates the map first render (client JS 92 ms)
- Open questions: OQ-R84-1: dossier EOL hash (R84-1): re-emit / re-record the dossier evidence, or rule it down as an EOL-only record defect outside D-2? | OQ-R84-2: fix R84-2 (board-8 chrome) and R84-3 (X7 gate) in D-2-R1, or carry? | OQ-R84-3: Packet C proves the paid path end to end on the production-order chain (webhook -> payments_apply_confirmed_payment_v1 -> plan-seat ticket -> wallet QR); should the D-2 world run on that chain (no plants needed)? | OQ-R84-4: get_my_ticket_by_id_v2 to return the plan area name as section_label (P5)? | OQ-R84-5: a P5 budget for get_event_seat_availability_v5 on a 2,000-seat plan (2.0 s today), or areas-first / seats-per-area reads?
- Next S: D-2-R1: repair / Owner ruling of JF027-D-2 at Mobile d2-mobile e28aea1c (review 84 REPAIR_REQUIRED: 1 P1 (R84-1, dossier hash mismatch, P1 by the brief's rule; D-2 code unaffected), 0 P2, 2 P3, 6 P4 (R84-1..R84-9); on Platform ea73673c: unit 38/38, suite 894/894, behaviour 12/12, e2e 11/11, narrow 8/8, export ok; OQ-D2-6 = 10-skip chain harness (production-order chain issues free and paid plan tickets)); the Owner rates R84-1..9 and records the folded D2-RULINGS (D-D2-*, D-OQ-R80-4-1A). PRODUCTION NOT_APPLIED for migrations 121-196.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review84-20261020/INDEPENDENT_REVIEW_84.md (SHA-256 7A243D1572DFC12FF79BB11D8163FEE56DBA70A2C45B8D1AD8672BC6859A485F); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review84-20261020.

P5-RULINGS recorded (2026-10-20): 4 ids (D-P5-SCOPE, D-P4-RETIRE-1A, D-P5-PROOF, D-PROD-COMPUTE-1); P5 RULED · implementer brief after review 84: migrations 197-199 (20270214120000..20270216120000) on p4 ea73673c + R83-1 test-only + R83-3 doc commits, review 85; retire -> P6-RETIRE after D-2 and D-8 acceptance; Packet C PC-IN-2, PC-OPS-1 (compute -> micro in the apply window); closed OQ-P4-12, OQ-R83-2, OQ-R83-3; Owner-pending P5-ACCEPT: OQ-P4-4, OQ-P4-5, OQ-P4-7, OQ-P4-10, OQ-P4-11. PRODUCTION NOT_APPLIED for migrations 121–199.

# HANDOFF - JF-CLOSE-027 D-2-R1 repaired (D track, 2026-10-20)

- Mobile d2 5492b357 = e28aea1c + D2-R1-R84-2..4 (0 sub-agents; not pushed): R84-2 board-8 chrome, R84-3 X7 own precondition, R84-4 v3 only after v5 none; R84-1 ruled down; R84-5..9 carried.
- Proof on Platform ea73673c (d2-* stack, w196): unit 42/42, node 898/898, behaviour 12/12, e2e 11/11, narrow 10/10 (incl. N5 seat picker), adopted R82 10/10, expo export android + ios EXIT 0.
- 9 declared deviations; OQ-D2-R1-1..5 (two ungated v3 sites: TicketSalesModule, seat-occupancy); OQ-R84-1 / -2 / -5 answered, OQ-R84-3 / -4 need Owner.
- D-2 -> REPAIRED · awaiting review 85; next S = REVIEW-85 (global pointer unchanged). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-2-r1-20261020/TASK_RECORD_JF027_D2_R1.md (SHA-256 851F65D3B4A0687A74EAD9053404E2B5092CC0311F0899E2E2C77279263F12F4). PRODUCTION NOT_APPLIED for migrations 121-196.

# HANDOFF - JF-CLOSE-027 independent review 85 of JF027-D-2-R1 (D track, S pointer, 2026-10-20)

- Verdict: PASS. 0 P1, 0 P2, 0 P3, 2 P4 (R85-1 inventory pin weaker than declared, R85-2 stale P5-RETIRE comments); R84-2/3/4 fixed as ruled, R1 files only; on own stack Platform ea73673c (191-196 replayed): unit 42/42, suite 898/898, behaviour 12/12, e2e 11/11, narrow 10/10, adopted R82 10/10, export ok; board-8 probe 6/6, buy-ticket RPC probe 2/2 D-2 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R85-1 (proposed P4): D2-R1d's v3/v4 inventory pin counts only inside named files: a new site in another file passes (probe), contrary to the record's 'a new v3/v4 site fails the test until it is declared'; the inventory itself is accurate (7 = 7)
- R85-2 (proposed P4): Two D-2 comments (lib/event-layout-seat-supabase-v2.ts:9, lib/seat-availability-v5.ts:12) still name the retire packet P5-RETIRE (now P6-RETIRE, D-P4-RETIRE-1A); comment-only, pre-existing at e28aea1, not an R1 defect
- Open questions: OQ-R85-1: R85-1 (repo-wide v3/v4 inventory guard) and R85-2 (P6-RETIRE wording): in D-8, where these legacy paths move to v5, or at D-2-ACCEPT as carried notes?
- Next S: D-2-ACCEPT: Owner acceptance of JF027-D-2 (+ D-2-R1) at Mobile d2-mobile 5492b357 (review 85 PASS: 0 P1, 0 P2, 0 P3, 2 P4 (R85-1 inventory pin weaker than declared, R85-2 stale P5-RETIRE comments); R84-2/3/4 fixed as ruled, R1 files only; on own stack Platform ea73673c (191-196 replayed): unit 42/42, suite 898/898, behaviour 12/12, e2e 11/11, narrow 10/10, adopted R82 10/10, export ok; board-8 probe 6/6, buy-ticket RPC probe 2/2); the Owner rates R85-1..2, records the pending review-84 rulings (D-R84-RATINGS, OQ-D2-R1-1..3) and the folded D2-RULINGS (D-D2-*, D-OQ-R80-4-1A). PRODUCTION NOT_APPLIED for migrations 121-196.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review85-20261020/INDEPENDENT_REVIEW_85.md (SHA-256 D60264346AABD1F3A3E284EBC86A777B22BD0AB01B5A5242713F60C9B4007526); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review85-20261020.

D-2-ACCEPT recorded (2026-10-20): D-2 ACCEPTED_BY_OWNER at Mobile d2 5492b357; G6 Platform >= ea73673c, Web >= d0f8336d, Mobile >= 5492b357 (D-G6-MINIMUMS-10); 16 ids (D-D2-OWNER-ACCEPTANCE, D-G6-MINIMUMS-10, D-D2-SCOPE, D-D2-CTA, D-D2-HOLD-15, D-D2-PAY-REDIRECT, D-D2-CALENDAR, D-D2-MODULES, D-D2-RES-TIME, D-D2-VENUES, D-D2-ICONS, D-OQ-R80-4-1A, D-R84-RATINGS, D-R85-RATINGS, D-OQ-D2-R1-3, D-OQ-D2-R1-1/-2); D2-RULINGS folded into this acceptance; seven legacy v3/v4 sites, R84-5..9, R85-1/-2 -> D-8; S, D and global -> D8-RULINGS (31 OQs compiled). PRODUCTION NOT_APPLIED for migrations 121–200.

D8-RULINGS recorded (2026-10-20): 4 ids (D-OQ-SFEED-BATCH-1, D-OQ-D2-BATCH-1, D-P6-SCOPE, D-D8-SCOPE); 31 OQs disposed (closed 14, post-launch 4, routed P6 10, routed D-8 3); D-8 node RULED · implementer next (Mobile base 5492b357); P6 node RULED · after P5 acceptance and D-8 acceptance (201 additive + 202 retire); S, D and global -> D-8; AE P5 unchanged. PRODUCTION NOT_APPLIED for migrations 121–200.

# HANDOFF - JF-CLOSE-027 D-5 implemented (D track, Web, 2026-10-20)

- Web d5 07ce6313 = 0a7a1206 + 11 commits D5-1..D5-10 + D5-1-R (0 sub-agents; not pushed): tokens + dark mode, six Event tabs, editor 390 px preview, Ops reports / account / audit, Rezervasyonlar / Ekip / Mesajlar / Ayarlar.
- Proof on Platform ea73673c (d5-* stack, P5 Ops minimum planted on the test world only): tsc 0, node 621/621, vitest 912+11, web 114/115, flows A-I 9/9, D-5 flows 9/9 + no-P5 1/1.
- 9 declared deviations; OQ-D5-1..21. Next for D-5: REVIEW-87 (independent review). D / S / global pointers stay at D-8 (Owner answer in session).
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-5-20261020/TASK_RECORD_JF027_D5.md (SHA-256 199E8F396E2FE3D7294BD8BB33B5F07011EFED1A2817F8AF8FBA96E363695417). PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 independent review 87 of JF027-D-5 (D track, D-5 node, 2026-10-20)

- Verdict: REPAIR_REQUIRED. 0 P1, 2 P2 (R87-1 audit page queries ops_audit_log_v1 on the plant's p_kind / range contract: every kind filter returns 0 rows on real P5; R87-2 the P5 presence probe writes an audit.read row on every Ops page load), 2 P3 (R87-3 media report count always 1; R87-4 a suspended account's fresh sign-in shows no suspension copy), 2 P4; on own r87-* stack with REAL P5 197-200 (p5-platform 8a2a9a82): flows A-I 9/9, D-5 flows 9/9 + no-P5 1/1, review flows 4/7 (3 failures = findings), media actions 4/4, node 621/621, vitest 912+11, web 114/115, tsc 0, scanners / sweep = base D-5 -> REPAIR_REQUIRED; next for D-5: D-5-R1.
- R87-1 (proposed P2): Ops audit page sends target kinds as p_kind and an unbounded range: on real P5 (action / dotted-prefix p_kind, <= 93-day window) every kind filter returns 0 rows and > 93 days fails (OpsAuditPage.tsx:13-14, :37)
- R87-2 (proposed P2): probeOpsP5 calls ops_audit_log_v1(now, now), which real 200 accepts and audits: every Ops page load writes an audit.read row no person made (K1: 0 -> 1 -> 2); OQ-D5-8's claim held neither on the plant nor on P5
- R87-3 (proposed P3): Media report detail always shows '1 bildirim': the count reads target_media_id from list rows, which ops_list_reports_v1 never returns (OpsReportsPage.tsx:251; K2: DB 2, UI 1)
- R87-4 (proposed P3): A suspended account signing in afresh never sees the suspension copy: user_banned maps to generic in signInFailure.ts; on real P5 the login page says 'Bağlantı yok' (GoTrue 500, OQ-R87-1); copy only within the live token's lifetime
- R87-5 (proposed P4): Unsuspend requires a reason that real ops_unsuspend_user_v1(p_user_id) discards; repeat suspend / unsuspend (already_suspended / was_suspended false) shown as success
- R87-6 (proposed P4): Record / harness accuracy: OQ-D5-8 statement; D-5 harness flows assert the plant's audit action names and sign the guest in after the suspension (would not run on real P5)
- Open questions: OQ-R87-1 (Platform, for review 86 / P5-R1): ops_suspend_user_v1 sets auth.users.banned_until = 'infinity'; GoTrue v2.196.0 cannot scan it and answers 500 'Database error querying schema' on sign-in instead of user_banned (logs/gotrue_banned_until_errors.log) | OQ-R87-2: R87-4 is a plant mismatch (P2 by the brief's rule) but proposed P3 on its merits; Owner to rule | OQ-R87-3: with P5 landed, should D-5-R1 keep or drop the P5 presence probes (dropping also removes R87-2's cause)?
- D / S / global pointers stay at D-8. Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review87-20261020/INDEPENDENT_REVIEW_87.md (SHA-256 DA52C2A1F8C7D242B8E822EB8FA2680726304F19C7E8C19715029FA9728B401E); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review87-20261020. PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 D-5-R1 repaired (D track, Web, 2026-10-20)

- Web d5 5e255284 = 07ce6313 + 7 commits (REAL, R87-1..5, R87-4 proxy; 0 sub-agents; not pushed), on the real P5 p5-platform 8a2a9a82: probes / plants removed.
- Proof: tsc 0, node 625/625, vitest 930+11, web 114/115, flows A-I 9/9, D-5-R1 flows 10/10 on the real P5. R87-3 count path is an OQ (P6 201); the suspended sign-in copy on the real stack awaits P5-R1 (OQ-R87-1).
- 3 declared deviations; OQ-D5-R1-1..6; OQ-D5-2/4/11/14/16/20 need Owner at D-5-ACCEPT. Next for D-5: REVIEW-89. D / S / global pointers stay at D-8.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-5-r1-20261020/TASK_RECORD_JF027_D5R1.md (SHA-256 40899A89E442B8358D21FE211F6C4F8636245F7E985B949A484E9D2991633241). PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 JF027-P5 implemented (AE track, 2026-10-20)

- Platform p5 04aea419 = ea73673c + P5-197 / P5-198 / P5-199 / P5-200 / P5-PINS / P5-TEST / P5-DOC (0 sub-agents): migrations 197-200 (versions 20270214120000..20270217120000), the R83-1 test fix, the R83-3 doc fix + PC-IN-2.
- Both chains: rc 0 per step (substitute: verbatim PREIMAGE_DRIFT, neutralized copy applied); catalogue deltas identical; behaviour 990 cells 0 regressions, P5 files 36/8/17/42 on both chains; v5 median 122 ms (w) / 123 ms (f) (byte-identical answers); 028E state rows w 78->82 / f 74->78, full battery 481/493 caught 0 missed 0 errors on each chain; contracts 1,298 pass (same 3 pre-existing failing files as ea73673c).
- Owner answers in session: Q1 suspension = flag + GoTrue ban + PostgREST pre-request; Q2 unpublish = governed cancel + marker (removed_by_ops); Q3 warn_uploader = new type content_moderated. 17 declared deviations; OQ-P5-1..15.
- P5 -> IMPLEMENTED · awaiting review 86; next AE = REVIEW-86; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p5-platform-20261020/TASK_RECORD_JF027_P5.md (SHA-256 AB91C8C0E34659C776DA618BE56F3920C29729DD6873D3CE488BB36C22078525). PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 independent review 89 of JF027-D-5-R1 (D track, D-5 node, 2026-10-21)

- Verdict: PASS. Every R87 item fixed and holding on the final P5 04aea419 (real suspension: GoTrue 400 user_banned, no 500); scope dashboard-only, proxy fix header-only; proof = record (tsc 0, node 625/625, vitest 930+11, web 114/115, flows A-I 9/9, D-5-R1 flows 10/10, mutants 6/6); P1 0 P2 0 P3 1 P4 3. D-5 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE; next for D-5: D-5-ACCEPT.
- R89-1 (proposed P3): Ops shell nav "Hesaplar" links the unrouted /ops/users: a visible dead link (Sayfa bulunamadi, shell gone); fix OpsLayout.tsx:53 -> /ops/accounts (OQ-D5-R1-5)
- R89-2 (proposed P4): Suspension copy differs across surfaces: Ops sign-in in English, live-session body without destek@join-folk.com
- R89-3 (proposed P4): An exact 93-calendar-day audit window crossing a DST fall-back is refused (consistent with the server; presets unaffected)
- R89-4 (proposed P4): Record / harness accuracy: R87-4 "500 still" superseded by 04aea419; mutant script not kept; D-5-R1 proxy process left running
- Open questions: OQ-R89-1 one suspension wording across Organizer sign-in, Ops sign-in and live session? (needs Owner) | OQ-D5-R1-1/-2/-3/-5 answered (-5 -> R89-1); OQ-D5-R1-4 / -6 needs Owner | OQ-D5-2/4/11/14/16/20 needs Owner at D-5-ACCEPT
- D / S / global pointers stay at D-8. Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review89-20261021/INDEPENDENT_REVIEW_89.md (SHA-256 940EEB145AAE04ADC5F9332CEB8711CBE8418A87B55CA37580180578A4480D61); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review89-20261021. PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 independent review 86 of JF027-P5 (AE track, 2026-10-21)

- Verdict: REPAIR_REQUIRED. 0 P1, 1 P2, 3 P3, 4 P4 (R86-1..R86-8); both chains from scratch on r86-skip / r86-sub: rc 0 per step 197-200 (substitute: verbatim PREIMAGE_DRIFT, neutralized applied), catalogues EQUAL except the skip-set 29/186, deltas 50/1/6/56 identical on both chains; behaviour 990 cells 0 regressions; contracts 156 files 1,298 tests, P5 28/28, runbook 36/36, negctl 35/35, 3 pre-existing failures identical at ea73673c; 028E 493/481/0 missed/11 n.a./0 errors both, [p5-N] 37/37; v5 byte-identical on E4 + 2 own plans, median 106 / 105 ms (baseline 1,415 / 1,401 ms); suspension HTTP 13/13; cron 0 4 * * * / */5, latency 120 / 121 s; R193 45/45 x8 both. Repair: R86-1 (the Ops unpublish marker is Host-writable) P5 -> REPAIR_REQUIRED.
- R86-1 (proposed P2): The Ops unpublish marker (events.ops_unpublished_at / _by / _reason) is writable by the Host through the events table UPDATE grant and events_update_policy_v1: erased after an Ops unpublish (holders read removed_by_ops false) and forged on a published Event (holders read removed_by_ops true); republish itself stays blocked
- R86-2 (proposed P3): A suspended user's live access token still uploads / downloads at the Storage API (HTTP 200) until it expires (<= JWT exp, 1 h here); the db_pre_request covers PostgREST only (Owner Q1 wording: every request)
- R86-3 (proposed P3): 197's pseudonymization trigger closes the pseudonymized REPORTER's reports on live content as resolved_target_deleted, while 193 keeps a deleted reporter's report open (addendum: 'like deleted accounts'); needs Owner
- R86-4 (proposed P3): The Ops actor's user id (ops_unpublished_by) and the free-text unpublish note are readable by ticket holders through the events row
- R86-5 (proposed P4): get_my_tickets_v3 keeps the 'Genel Giri┼ƒ' mojibake fallback title (pre-existing since 144 / 20261223120000; 200 re-creates the body verbatim)
- R86-6 (proposed P4): auth_request_authority_v1 refuses a service_role JWT carrying a suspended user's sub (keys on auth.uid(), not the role); standard keys pass
- R86-7 (proposed P4): v5's unstamped path answers 485 / 494 ms median on the 2,000-seat plan (budget edge; the budget is ruled for the stamped plan)
- R86-8 (proposed P4): Record precision: deviation 15's branch wording (p5-superseded-pins-d426f7ed holds 8a2a9a82); the evidence-file hash only in the truncated bridge; a four-argument attach re-attach clears the cover time
- Open questions: OQ-R86-1: R86-1 fix shape (column-list UPDATE grant without the three marker columns, or a guard trigger) and its packet (P5-R1) | OQ-R86-2: suspension vs Storage / Realtime: accept and document the <= access-token-lifetime window, or add NOT auth_user_suspended(auth.uid()) to the storage.objects write policies (R86-2) | OQ-R86-3: OQ-P4-7 on the reporter side: should a pseudonymized reporter's reports on live content stay open (as a deleted reporter's) (R86-3) | OQ-R86-4: pg_net.ttl on hosted Supabase (ALTER SYSTEM needs the platform superuser): who runs it, and its Packet C step id next to PC-OPS-1 (OQ-P5-3) | OQ-R86-5: may buyers see the Ops unpublish reason (copy)? the Ops actor id should not reach them (R86-4)
- Next AE: P5-R1: repair of JF027-P5 at Platform p5 04aea419 (review 86 REPAIR_REQUIRED: 0 P1, 1 P2, 3 P3, 4 P4 (R86-1..R86-8); both chains from scratch on r86-skip / r86-sub: rc 0 per step 197-200 (substitute: verbatim PREIMAGE_DRIFT, neutralized applied), catalogues EQUAL except the skip-set 29/186, deltas 50/1/6/56 identical on both chains; behaviour 990 cells 0 regressions; contracts 156 files 1,298 tests, P5 28/28, runbook 36/36, negctl 35/35, 3 pre-existing failures identical at ea73673c; 028E 493/481/0 missed/11 n.a./0 errors both, [p5-N] 37/37; v5 byte-identical on E4 + 2 own plans, median 106 / 105 ms (baseline 1,415 / 1,401 ms); suspension HTTP 13/13; cron 0 4 * * * / */5, latency 120 / 121 s; R193 45/45 x8 both. Repair: R86-1 (the Ops unpublish marker is Host-writable)); the Owner rates R86-1..8 and records D-P5-SCOPE-1A at P5-ACCEPT. PRODUCTION NOT_APPLIED for migrations 121-200.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review86-20261020/INDEPENDENT_REVIEW_86.md (SHA-256 0108FF19D8D1BD0B6691A3D1EC6BB429A9074D196D2F77AA7E8C1F58549C20F5); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review86-20261020.

D-5-ACCEPT recorded (2026-10-21): D-5 ACCEPTED_BY_OWNER at Web d5 5e255284; G6 Web >= 5e255284, Mobile >= 5492b357, Platform >= ea73673c (D-G6-MINIMUMS-11; D-5 needs Platform >= 04aea419, pending P5-ACCEPT); 11 ids (D-D5-OWNER-ACCEPTANCE, D-G6-MINIMUMS-11, D-D5-SCOPE, D-D5-CORRECTIONS, D-D5-TABS, D-D5-SETTINGS, D-D5-P5-REAL, D-LEDGER-POINTERS-1, D-R87-RATINGS, D-P6-SCOPE-1A, D-R89-RATINGS); R89-1/-2/-3 -> first commits of S-PW, R89-4 -> S-OPS-2; OQ-R87-1..3 closed; 13 OQs compiled; D-5 node pointer -> SPW-RULINGS; track pointers unchanged (D-8; AE P5-R1). PRODUCTION NOT_APPLIED for migrations 121–200.

# HANDOFF - JF-CLOSE-027 D-8 implemented (D track, Mobile, 2026-10-21)

- Mobile d8 27bae9eb = 5492b357 + D8-1..10 + 3 declared fixes (0 sub-agents; not pushed): D-FEED-1C, D-EC Step 1 + cover as event_media, Bildirimler, Mesajlar, v5 completion, 195/196, Keşfet scheme, P6 consumers 6/6 behind probes, locale cleanup, D-3 carried.
- Proof on Platform ea73673c (d8-* stack; P5 not applied; P6 shapes planted on the test world only): unit 27/27, node 925/925 worktree (archive failing set = base), behaviour 12/12 (P6) + 12/12 (no P6), e2e 10/10, narrow 8/8, expo export EXIT 0 (android 2887 / ios 2884 modules); Step 1 open 304 ms, feed first render 1574 ms (S-FEED 1613).
- 13 declared deviations (incl. H-D8-CLOCK world clock shift, one hung e2e attempt kept); OQ-D8-1..17. Relic subtitles carried (CSV absent).
- D-8 -> IMPLEMENTED · awaiting review 88; next global / D / S = REVIEW-88 (AE unchanged). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-8-20261020/TASK_RECORD_JF027_D8.md (SHA-256 138E8EFB86E557AF940827A2CD89E9FF55DB2C83CCFC372CBC886A814B0531E6). PRODUCTION NOT_APPLIED for migrations 121-200.

# HANDOFF - JF-CLOSE-027 independent review 88 of JF027-D-8 (D track, D-8 node, 2026-10-21)

- Verdict: REPAIR_REQUIRED. 0 P1, 1 P2 (R88-1: an ended Event's detail shows the ticket holder a permanent ticket-module read failure, v5 raises EVENT_NOT_FOUND where v3 answered data), 3 P3 (R88-2 cover_time never written by the create flow; R88-3 content_moderated copy Turkish in every language; R88-4 D-9 section 9 icons 7/15), 3 P4. Scope, RPC delta, D8-9 test, parity, D-FEED-1C / 1A / 1B, P6 consumers 6/6 (hidden on no-P6), v5 guard, 195/196, Keşfet scheme, contrast hold; suites equal the record; behaviour 22/24 on 04aea419 (B2 probe-off row only), e2e 10/10 x3 + 8/10 x1 (harness tap flake), hangs 0/4, narrow 8/8. D-8 -> REPAIR_REQUIRED; next for D-8: D-8-R1.
- R88-1 (proposed P2): Ended Event detail: the ticket holder sees a permanent 'Bilet ayrıntıları yenilenemedi · Tekrar dene' error; D8-5's v5 read raises EVENT_NOT_FOUND for Events not open for ticket sales, where base v3 answered it as data (seat-availability-read.ts:12-17 -> TicketSalesModule.tsx:105-121; also EventVenuePreview)
- R88-2 (proposed P3): cover_time_ms is never written for any create-flow video on 04aea419 (probe ON): the only call site (CreateEventScreen.tsx:2508) passes stream:event:<id>, which 199 refuses; D-8 B2 fails on the final P5 (OQ-D8-1)
- R88-3 (proposed P3): content_moderated (real P5 warn) renders as the moderation kind but its title/body are the server's Turkish strings in every language: not a template type, no notifications:type.content_moderated keys (197 names them D-8's)
- R88-4 (proposed P3): D-9 section 9 icons not completed app-wide (D-D8-SCOPE 9): 7/15 spot-checked sites; 8 still MaterialIcons / IconSymbol / emoji, incl. Step 1 'Mevcut konumumu kullan' (emoji) that D8-2 moved
- R88-5 (proposed P4): Latent: coverTimePlan sends p_thumb_url / p_duration_ms null, so a file-path cover-time write clears the stored thumb and duration (RC4: duration 10041 -> NULL)
- R88-6 (proposed P4): D-8 ledger write moved the global / D / S track pointers D-8 -> REVIEW-88 against D-LEDGER-POINTERS-1 (in force at its ledger time); left unchanged by this review
- R88-7 (proposed P4): Records / harness precision: relayed bridge line truncated (files on disk complete); D-2 order-body plant blocks 197 on the D-8 world (H-R88-3); e2e X3 photo tap flaky 1/4
- Open questions: OQ-R88-1 (R88-1): fix shape for ended Events - client maps v5 EVENT_NOT_FOUND on a visible Event to 'sales closed', or P6 gives v5 a closed answer (as v3 did)? Packet D-8-R1 | OQ-R88-2 (R88-2 = OQ-D8-1): cover time for managed Stream videos - 199 / P5-R1 accepts stream paths, P6 adds a stream write, or D-D8-SCOPE drops cover_time_ms? | OQ-R88-3: 197 writes content_moderated with target persona personal; a Host-mode inbox never lists a warning on the Host's own gallery photo - intended, or follow the media's persona (P6)? | OQ-R88-4 (R88-7): D-2-lineage worlds (S-DE / Packet C) need the order-body plant removed before P5 197 applies - who owns that step? | OQ-R88-5 (records): P5-R1 committed 20270218120000 (the 201st migration, p5 8bb97f82) during this review while D-P6-SCOPE / D-P6-SCOPE-1A name P6's migrations 201 / 202; D-8 probes by presence (unaffected); the P6 numbering needs stating | OQ-D8-1..17: answered 5 (OQ-D8-3, -10, -14, -16, -17) / needs Owner 12
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review88-20261021/INDEPENDENT_REVIEW_88.md (SHA-256 BDB4F01542777D10537B3068665F45DC86EA375705F0E7D18B8E1FDA511148AD); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review88-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-8-R1 repaired (D track, Mobile, 2026-10-21)

- Mobile d8 04d8ad2c = 27bae9eb + 6 commits (0 sub-agents; not pushed): D8-R1-R88-1 ead384db230d411a260ee23eed2baabb6925dbad, D8-R1-R88-2 e9f8551edd7ae9f5dd1814b74f2aa090ea79ec24, D8-R1-R88-3 4f56484e4289aac28bb2cfd3123c8a9f70702b90, D8-R1-R88-4 cde3c7ea842d194a7ca08871e995209455f9cc95, D8-R1-R88-1 (fix) ab6af985051edd9701efcc5085f6578e0fabaab2, D8-R1-R88-4 (fix) 04d8ad2cf6627bc06e34f1e4fe3e28964d80851d.
- Review 88: R88-1 fixed (closed sale = data; holder / stranger / missing rows), R88-2 carried to P6 202 (D-P6-SCOPE-1D; B2 declared FAIL on 04aea419), R88-3 fixed (4 languages), R88-4 fixed (icons + emoji lint test), R88-5 note, R88-6 track pointers restored, R88-7 tap stabilised.
- Proof on Platform p5-platform 04aea419 (d8-* stack; D-2 order-body plant removed; P6 shapes planted on the test world only): unit 33/33, suite 931/931, behaviour 22/24, new rows 15/15, e2e 10/10 x2, narrow 8/8, expo export ok.
- 12 declared deviations; OQ-D8-R1-1..8; OQ-D8 / OQ-R88 Owner-pending items quoted for D-8-ACCEPT.
- D-8 -> REPAIRED · awaiting review 91, node pointer REVIEW-91; global / D / S track pointers restored to D-8 (R88-6; AE unchanged). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-8-r1-20261021/TASK_RECORD_JF027_D8_R1.md (SHA-256 FA364F48A07ACC2665D9FF32ED7B5598BA68593C2FE5611686DFEDBEDB32B1A0). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 JF027-P5-R1 repaired (AE track, 2026-10-21)

- Platform p5 9f872e3a = 04aea419 + P5-R1-201 / P5-R1-PINS / P5-R1-DOC (0 sub-agents): migration 201 20270218120000 "P5 hardening" (review 86 R86-1..R86-4 fixed as the brief rules; R86-5..8 carried).
- Both chains: rc 0 (substitute: verbatim PREIMAGE_DRIFT, neutralized copy applied); catalogue deltas identical; behaviour 1,036 cells, 0 regressions 200 -> 201, the 201 file 46/46 on both chains; 028E state rows PASS to w201 83 / f201 79, [p5r1-201] 18/18 both, full 511 plants 499 caught 0 missed 11 n/a 0 errors both; contracts 157 files / 1,308 pass (same 3 pre-existing failing files as 04aea419); suspended token refused at the Storage API (upload 403 RLS, private download 404) and allowed after unsuspend; predicate 0.01 ms.
- 9 declared deviations; OQ-P5-R1-1..10; OQ-R86-1..5 answered by the rulings; OQ-P5 needs-Owner (11) Owner-pending at P5-ACCEPT.
- P5 -> REPAIRED · awaiting review 90; next AE = REVIEW-90; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p5-r1-20261021/TASK_RECORD_JF027_P5_R1.md (SHA-256 E5168BC6E8A4C081DF48F053D7D15CE54AEEC7345DC19E2B4919B8FFA1E4000B). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 91 of JF027-D-8-R1 (D track, D-8 node, 2026-10-21)

- Verdict: REPAIR_REQUIRED. The six commits are in scope and every claimed proof reproduces (unit 33/33, archive suite 919/931 = base set, behaviour 22/24 with B2 failing as declared, new rows 10/10, rendered 5/5, e2e 10/10 x2, narrow 8/8); R88-2 / R88-3 / R88-4 (code) / R88-6 / R88-7 hold. The Owner-intent check fails: buy-ticket, area-select and seat-picker show an error + retry on an Event no longer on sale (R91-1), the Event page's ticket bar offers a live 'Bilet al' on an ended Event (R91-2), and the holder of a cancelled Event still meets R88-1's exact error (R91-3, get_event_sessions_v3 EVENT_ACCESS_DENIED) - three P2. D-8 -> REPAIR_REQUIRED; next for D-8: D-8-R2.
- R91-1 (proposed P2): buy-ticket, area-select and seat-picker show an error + retry on an Event no longer on sale (ended; cancelled for its holder): they read v5 directly, not through R88-1's closed-sale answer (OQ-D8-R1-1 confirmed)
- R91-2 (proposed P2): The Event page's bottom ticket bar offers a live 'Bilet al' on an ended Event (over keyed on events.status only); pressing it lands on R91-1's error (OQ-D8-R1-2 confirmed)
- R91-3 (proposed P2): R88-1 not closed for a cancelled Event: its holder still gets 'Geçici olarak kullanılamıyor · Tekrar dene' in Bilet Satışı (get_event_sessions_v3 EVENT_ACCESS_DENIED treated as a read failure)
- R91-4 (proposed P3): Pictographs still drawn on the 31 R88-4 screens through locale values (14 keys tr/en/de, 15 es); the code lint cannot see them (OQ-D8-R1-6)
- R91-5 (proposed P4): D-8-R1's proof could not catch R91-2 / R91-3: UR2's buy check is case-sensitive and no row opens a cancelled Event
- R91-6 (proposed P4): Pre-existing: 16 mojibake strings in locales/es/feed.json drawn on share-photo / Fotoğraflar
- Open questions: OQ-R91-1: the stream reference form P6 202 must accept (client sends stream:event:<event id>; D-P6-SCOPE-1D text says stream:<uid>) | OQ-R91-2: one closed-sale rule for every buyer entry point (hide the buy path vs a closed state inside buy-ticket / area-select / seat-picker) | OQ-R91-3: get_event_sessions_v3 refuses the holder of a cancelled Event (EVENT_ACCESS_DENIED): client tolerance only, or P6 answers it as data
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review91-20261021/INDEPENDENT_REVIEW_91.md (SHA-256 B17F692A60B0458D4A3181F69EC09616C5011D8C6ED613489767F5C23D55C317); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review91-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-8-R2 repaired (D track, Mobile, 2026-10-21)

- Mobile d8 9c778dce = 04d8ad2c + 6 commits (0 sub-agents; not pushed): D8-R2-SALESTATE b5debd4fb6d48df2bdfded9afb3918843cce545d, D8-R2-R91-4 633a3e2878e6d232a5dae0e7dda41ffcd03a4218, D8-R2-R91-5 75d3ecc66cb08b2302f84a11d20cefb332b766ee, D8-R2-R91-6 87325c47e04074cd9e60aa75f6cf903b6ca42d3c, D8-R2-OQ1 9e70fe1933ac65c73936a9c8496c2bc2a37c4eb0, D8-R2-SALESTATE (fix) 9c778dcedbf9e773ad1c584af272b79c8b8b4b28.
- Review 91: R91-1/2/3 fixed by D-CLOSED-SALE-1 (one resolveSaleState for the bar, the module, buy-ticket, area-select, seat-picker and their deep links; sessions refusal on a closed / cancelled Event is data), R91-4 fixed (locale glyphs + lint), R91-5 fixed (journey tests, case-insensitive buy check, cancelled rows), R91-6 fixed (16 Spanish strings), OQ-R91-1 stream:<uid> (B2 still declared FAIL on 04aea419).
- Proof on Platform p5-platform 04aea419 (d8-* stack): unit 41/41, suite 939/939, behaviour 22/24, closed-sale rows 20/20 (deep link yes, missing yes), e2e 10/10 x2, narrow 8/8 (+6/6), expo export ok.
- 15 declared deviations; OQ-D8-R2-1..8; 14 Owner-pending OQs quoted for D-8-ACCEPT.
- D-8 -> REPAIRED · awaiting review 92, node pointer REVIEW-92; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-8-r2-20261021/TASK_RECORD_JF027_D8_R2.md (SHA-256 D872F2E47976CBD2C527F1B4F7701E26DD58D5DB85CA2BE381E25AC30BC06817). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 S-DE-A staging phase A ready (S track, 2026-10-21)

- Staging = Dashboard clone joinfolk-staging of the 2026-10-21 02:32 UTC production backup (ref in C:/dev/.secrets/staging.env); ledger head 20260917120027, PG 17.11.
- Done (D-SDE-A-READY, option b): steps 1-5, 8, 9 - pseudonymized (scan 0/0/0, 48 users on the staging password), Auth (localhost:5173 + joinfolk:// redirects, email only, built-in mailer), 13/13 functions from 04aea419 + 11 secrets, buckets 8 match, pg_net ok, client env files in C:/dev/.secrets, 4 hard-coded production-ref sites listed.
- S-DE-B (after P5-ACCEPT): apply migrations 121-201 to staging, then run step 6 (Stream signed playback) and step 7 (Stripe paid path) first; cron job 8 stays paused until then.
- Clone contact: job 8 called production push-dispatch 95x (all processed 0) before it was paused; rotation = PC-OPS-3. PC-OPS-4: deploy functions with --import-map supabase/functions/deno.json. OQ-SDE-A-21 (errorReasonCode) -> P6 fix.
- S-DE -> STAGING_READY (phase A) · phase B after P5-ACCEPT · playback + paid path in B, node pointer S-DE-B; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-a-20261021/TASK_RECORD_JF027_SDE_A.md (SHA-256 CCC34DF1D1D80B356BC2758E59001F3071B72FB511654F5FA377468B0BA8632E). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 90 of JF027-P5-R1 (AE track, 2026-10-21)

- Verdict: PASS. no P1 / P2; P3 3 (R90-1 state:169 strip admits a public-role policy with 201's clause that breaks anon reads, undetected by 028E; R90-2 the events column-grant side effect not recorded as a P6 / Packet C invariant and unguarded; R90-3 'Bildiren: silinmiş hesap' not shown by the Web Ops console), P4 3; every R86-1..4 row re-derived on own chains and over HTTP; client writes lost: none P5 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R90-1 (proposed P3): 028E state:169's clause strip (P5-R1-PINS) also strips public-role policies: a public read policy carrying 201's clause passes state:169 and state:201 and breaks every anonymous public-bucket read
- R90-2 (proposed P3): The events column-grant side effect of R86-1 (a later column has no client UPDATE) is recorded only as OQ-P5-R1-2 / runbook text, not as a P6 / Packet C invariant, and no gate detects a violation
- R90-3 (proposed P3): 'Bildiren: silinmiş hesap' is not shown by the Web Ops console (5e255284 renders '—'; reporter_deleted unread); Platform part only (carry to a D-5 follow-up)
- R90-4 (proposed P4): The marker guard admits any non-client role carrying the flag, an ordinary custom GUC: a SECURITY DEFINER writer called after set_config would pass (not reachable today)
- R90-5 (proposed P4): state:201 counts ten compliant authenticated storage policies rather than requiring every one; an 11th unchecked policy is caught only by state:169's whole-set hash
- R90-6 (proposed P4): Pin / record notes: four undeclared equivalent comparison-form changes; unconditional 201-body admissions (D-P3-R1-PINS pattern); lock set 82 vs 83 rows; mode 201 8.9 s under another session's load
- Open questions: OQ-R90-1: fix R90-1 / R90-5 in a pins-only commit now or with P6's pins (202), before Packet C either way | OQ-R90-2: record the events column-grant invariant at P5-ACCEPT (D-P6-SCOPE addendum) and require a mechanical check in P6 | OQ-R90-3: route 'Bildiren: silinmiş hesap' to a D-5 follow-up (Web) or to S-PW
- Next AE: P5-ACCEPT: Owner acceptance of JF027-P5 (+ P5-R1) at Platform p5 9f872e3a (review 90 PASS: no P1 / P2; P3 3 (R90-1 state:169 strip admits a public-role policy with 201's clause that breaks anon reads, undetected by 028E; R90-2 the events column-grant side effect not recorded as a P6 / Packet C invariant and unguarded; R90-3 'Bildiren: silinmiş hesap' not shown by the Web Ops console), P4 3; every R86-1..4 row re-derived on own chains and over HTTP; client writes lost: none); the Owner rates R90-1..6 and records D-P5-SCOPE-1A, D-R86-RATINGS and D-P6-SCOPE-1B at P5-ACCEPT. PRODUCTION NOT_APPLIED for migrations 121-201.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review90-20261021/INDEPENDENT_REVIEW_90.md (SHA-256 E715640EBA31E56C3541B250483C549348AB5B8C2493F9881A9A592FE4A63810); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review90-20261021.

# HANDOFF - JF-CLOSE-027 P5-ACCEPT (AE track, 2026-10-21)

P5 + P5-R1 ACCEPTED (Owner) at Platform p5 9f872e3a (migrations 197-201; D-P5-OWNER-ACCEPTANCE, review 90 PASS). 197-201 deliver: 197 moderation follow-ups (event_media.hidden_by_ops, soft-deleted / pseudonymized targets auto-resolve, Ops report target ids, warn_uploader notice); 198 cron schedules (trashed-draft cleanup, push dispatch) + net.ttl note; 199 poster video cover time; 200 seat-availability v5 performance + the Ops launch minimum (suspend / unsuspend with ACCOUNT_SUSPENDED, Ops unpublish with removed_by_ops, Ops audit log read); 201 hardening (the unpublish marker writable only by ops_unpublish_event_v1, Ops actor / reason kept from holders, suspended tokens refused by the storage policies, a reporter's deletion keeps the report open). G6 Platform >= 9f872e3a, Web >= 5e255284, Mobile >= 5492b357 (D-G6-MINIMUMS-12). Next: S-DE-B (migrations 121-201 on staging, then steps 6 signed playback and 7 paid path) and the P6 rulings brief (D-OQ-P5-BATCH-1 on the 19 OQs in OWNER_QUEUE_P5.md; P6 = 202 / 203 with D-P6-SCOPE-1E / -1F and D-EVENTS-GRANT-1). Packet C steps: PC-OPS-2 (ALTER DATABASE postgres SET pg_net.ttl = '1 hour', rehearsed in S-DE-B), PC-OPS-3 (rotate the production push-dispatch secret before apply), PC-OPS-4 (Edge deploy with --import-map supabase/functions/deno.json), PC-IN-3 (every migration adding a client-written events column grants UPDATE on it in the same migration). P5 node and AE pointer -> P6. PRODUCTION NOT_APPLIED for migrations 121–201.

# HANDOFF - JF-CLOSE-027 independent review 92 of JF027-D-8-R2 (D track, D-8 node, 2026-10-21)

- Verdict: REPAIR_REQUIRED. The five ruled entry points (bar, module, buy-ticket, area-select, seat-picker) draw the closed / cancelled / not-found state in every state both ways in (20/20 cells, cold deep links 5/5), the helper semantics hold, R91-4/5/6 and OQ-R91-1 are done and every claimed proof reproduces; but session-picker, the sixth entry point named by D-CLOSED-SALE-1A, is not gated: a cancelled Event (holder and stranger) and a refused sessions lookup draw an error with Tekrar dene, an ended Event draws the Session list (R92-1, P2 by the Owner's answer). D-8 -> REPAIR_REQUIRED; next for D-8: D-8-R3.
- R92-1 (proposed P2): session-picker (sixth buyer entry point, D-CLOSED-SALE-1A) is not gated by resolveSaleState: cancelled Event (holder and stranger, in-app and cold deep link) and a refused sessions lookup draw 'Buna erişimin yok · Tekrar dene'; an ended Event draws the Session list ('Açık', disabled 'Devam et') instead of 'Satış kapalı'
- R92-6 (proposed P3): API unreachable on a buyer screen: a back-less spinner for >= 6 s, then 'Etkinlik bulunamadı' even for an open Event (OQ-D8-R2-6; base drew the screen's own load error with a retry)
- R92-2 (proposed P4): streamCoverRef anchors the 32-hex last path segment but not the scheme or host (foo:<uid>, https://example.com/<uid> yield stream:<uid>)
- R92-3 (proposed P4): One new ESLint import/first warning at app/(tabs)/event/[id].tsx:96 (DEV-D8R2-15)
- R92-4 (proposed P4): D8-R2-6's pattern misses the Â· mojibake: feed:memory_meta_loc_time still garbled in en/es feed.json:35 (OQ-D8-R2-3)
- R92-5 (proposed P4): Pre-existing, outside D-8-R2: the Checklist module draws 'Buna erişimin yok · Tekrar dene' to a stranger on an ended Event's page
- Open questions: OQ-R92-1 (R92-1): if session-picker keeps a list on a closed sale, hide the per-Session 'Açık' badge when purchase_open is false? | OQ-R92-2 (R92-2 / OQ-D8-R2-4): tighten streamCoverRef to the Cloudflare upload host now, or let P6 202 bind the UID to the Event's Stream asset? | OQ-R92-3 (R92-5): the Checklist module's refusal for a non-participant - D-next, or out of JF-CLOSE-027?
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review92-20261021/INDEPENDENT_REVIEW_92.md (SHA-256 6F2E468B8E5148ED1EF0B6CD948302F8CE5075AB0954EC07C596CE5D32E43AA2); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review92-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 S-DE-B staging train TRAIN_FAILED at #87 (S track, 2026-10-21)

- Rehearsal of PC-IN-2 on the staging clone: the train from head 20260917120027 is manifest #45-#201 (157 migrations). Pre-train dump in C:/dev/staging-backups (35.7 MB).
- #45-#86 applied in 1:10.29 (psql per file; the runbook has no apply mode below 129). #87 20261103150000 refused: JF010_AUTHORITY_PREIMAGE_DRIFT on public._is_event_participant_or_host (its pin is the Baseline V3 mojibake body; production has the correct UTF-8 body); 21 function + 16 policy pins of #87 differ. Production would refuse the same way.
- Staging stays at head 20261103140000 (no repair); cron job 8 paused; pg_net.ttl not changed; steps 4-8 (post-train proof, playback, paid path, Ops smoke) not run. Gate 2 shows DRIFT_STOP on request_ticket_v2 / claim_ticket_v1 / transfer_gift_ticket_v1_legacy_v4 (#121-#123 class).
- Next: P-track / Owner decision OQ-SDE-B-1 (#87 pre-image pins), then a re-run (restore from the dump or continue from #87, OQ-SDE-B-7). Node pointer set to S-DE-C as the brief says (OQ-SDE-B-6).
- S-DE -> TRAIN_FAILED at 20261103150000 (#87) · 42/157 applied · playback + paid path not run, node pointer S-DE-C; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-b-20261021/TASK_RECORD_JF027_SDE_B.md (SHA-256 B4942F8A8AE792BE118CC95B413D902B8855C83310DC0A478BCC4B64E8BA46F6). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-8-R3 repaired (D track, Mobile, 2026-10-21)

- Mobile d8 7238b028 = 9c778dce + 8 commits (0 sub-agents; not pushed): D8-R3-SESSIONPICKER d12426d12efdae24713d917a6e17bc0bd3da493c, D8-R3-UNAVAILABLE 0337c0cb8f7a70784171222fe4b9ff666cf55bb2, D8-R3-R92-2 7708cdc4472b65bfb0c0fe466a5e17f50f37c9b1, D8-R3-R92-3 fc10b4de7bac18e2c9a326ba277bc594f5b00d80, D8-R3-R92-4 e91778160987ee30ad72b70b378d1622910a80eb, D8-R3-R92-5 0e9d4076d5d7631098fb0414afead3bacc18d1dc, D8-R3-UNAVAILABLE (fix) 289cc4e85b5f254caaa7ce237c821d81737a78d3, D8-R3-UNAVAILABLE (fix 2) 7238b028d2494f01d09a262a1b9ce449cead6c81.
- Review 92: R92-1 fixed (session-picker gated by resolveSaleState, D-CLOSED-SALE-1A), R92-6 fixed (unavailable state: transport failure = error + retry + back within 6 s, never not-found; back on every buyer loader; D-CLOSED-SALE-1C), R92-2 fixed (Stream upload host + https), R92-3 fixed (import/first), R92-4 fixed (Â· strings + U+00C2 test), R92-5 fixed (ChecklistModuleV2.tsx:156, 3 lines).
- Proof on Platform p5-platform 04aea419 (d8-* stack): matrix 24/24 in-app / 24/24 deep link, session-picker rows 5/5, airplane rows 4/4, back-on-loader 6/6; unit 47/47, suite worktree 945/945 (archive 933/945 = base set, same 12), behaviour 22/24 (B2 declared) + 10/10, e2e 10/10 x2, narrow 8/8 (+10/10 closed-sale + session-picker), expo export ios/android EXIT 0.
- 17 declared deviations; OQ-D8-R3-1..7; OQ-R92-1..3, OQ-D8-R2 and OQ-D8 pending quoted for D-8-ACCEPT.
- D-8 -> REPAIRED · awaiting review 94, node pointer REVIEW-94; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-8-r3-20261021/TASK_RECORD_JF027_D8_R3.md (SHA-256 C5D6257893589CFA5966ADA979BD8F1E781B846E097B99D1F97C078DC8B62B97). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 S-DE-B-R1 staging restored to 120027 + preimage pin inventory (S track, 2026-10-21)

- Staging clone restored to the pre-train state (D-SDE-B-RERUN) by a targeted logical restore from the pre-train dump (one transaction; post-restore dump = pre-train dump, 0 differences incl. data). Head 20260917120027, cron 8 paused, pg_net.ttl unchanged, logins / functions OK.
- Pin inventory of the train #45-#201 for P7-PREIMAGE (PIN_DRIFT_INVENTORY.md): 6,953 pins / 115 migrations / 132 families; 67 INHERITED mismatches = 46 normalized-equal (28 comments, 18 encoding; mojibake also in string literals) + 17 policy pins equal except the hash environment (deparsed with auth on search_path) + 3 semantic + 1 unexplained.
- First stop #87; then (each earlier drift normalized) #88 #94 #96 #100 #101 #102 #105 #108 #112 #138 #142 #144 #145 #148 #149 #179. Semantic: #87 get_event_reservations_v1 / update_reservation_status_v1 (production newer); #142 trigger set (the proof chain skipped 20260917120006, production has it). #146 refuses on its post-image audit (production-only objects): projection boundary.
- Also for Packet C: #129 / #135 need privileges hosted postgres lacks; #137 needs the 022S17 data reconciliation (137 events). The gate 2 DRIFT_STOP of S-DE-B was positional (PRE / POST_REPAIR at its position).
- S-DE -> RESTORED 120027 · PIN INVENTORY 67 drift (46 normalized-equal + 17 hash-environment, 3 semantic, 1 unexplained) · awaiting P7-PREIMAGE, node pointer S-DE-B-R2; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-b-r1-20261021/TASK_RECORD_JF027_SDE_B_R1.md (SHA-256 9C07082AF1D96853FD8953FAD5A4D384ADF412BD4FCB6516B0D6518D01E1DBFA). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 94 of JF027-D-8-R3 (D track, D-8 node, 2026-10-21)

- Verdict: PASS. Session-picker is gated like the other buyer screens: the 6 x {ended, cancelled} x {holder, stranger} matrix passes 48/48 (in-app 24/24, cold deep link 24/24) with no forbidden copy on the whole page, sessions refusal 8/8, missing 6/6; offline on an on-sale Event the four buyer screens draw the shared error + retry + back in 5.05-5.15 s (never 'Etkinlik bulunamadi') and recover on reconnect + retry; 403 -> unavailable, 404 / 22P02 -> not found, loaders 6/6 with a back from the first frame; R92-2/3/4/5 done; every claimed proof reproduces. One P3 by the Owner's OQ-D8-R3-2 answer (401 -> retry only, R94-1, fix-or-carry to S-DE-C) and one P4 note (R94-2). D-8 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE; next for D-8: D-8-ACCEPT.
- R94-1 (proposed P3): 401 on the buyer screens' detail read draws 'Sunucuya ulasilamiyor - Tekrar dene - Geri' (retry repeats, no sign-in on the screen); the app's signed_out path is reached only via Geri -> Home (OQ-D8-R3-2: P3, fix-or-carry to S-DE-C)
- R94-2 (proposed P4): the 5 s budget covers three sequential round trips and an overrun is drawn as offline ('Cevrimdisisin'): at 2.0 s per-request latency an on-sale Event cannot be opened for purchase (1.5 s passes)
- Open questions: OQ-R94-1 (R94-1): fix the 401 path in a D-8-R4 (one classification + signInHref on ClosedSaleState) or carry to S-DE-C? | OQ-R94-2 (R94-2): keep the whole-read 5 s budget with the offline copy, budget the detail read only, or draw an overrun as 'Sunucuya ulasilamiyor'? | OQ-R94-3: the four airplane rows ran on the web export (no iOS simulator here): device-run pending (S-DE-C)
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review94-20261021/INDEPENDENT_REVIEW_94.md (SHA-256 79146CD5BAFAAB138EC665A3C8556A64BA6922E15681937439AB9D777A22F6A7); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review94-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-8-ACCEPT (D track, 2026-10-21)

D-8 ACCEPTED (Owner) at Mobile d8 7238b028 (D-8 + R1 + R2 + R3; D-8-OWNER-ACCEPTANCE, review 94 PASS). Closed-sale rule (D-CLOSED-SALE-1 / -1A / -1B): one helper `resolveSaleState` decides open / closed / cancelled / missing for all six buyer entry points (Event detail bar, ticket-sales module, buy-ticket, area-select, seat-picker, session-picker) and their cold deep links; an ended Event is closed by time whatever its status; closed -> "Satış kapalı" (holder "Biletin var ✓ · Satış kapalı"), cancelled -> holder "Etkinlik iptal edildi" + refund line, stranger "Etkinlik bulunamadı"; always a back action, never an error, retry, session list or live "Bilet al"; a refused sessions lookup on a closed Event is not an error. Unavailable state (D-CLOSED-SALE-1C): a transport failure (offline, timeout, 5xx, 403) is `unavailable`, not missing: the screen shows the shared error + "Tekrar dene" + back within 6 s; `missing` only on a not-found answer (no row / 404 / PGRST116 / 22P02); every loader has a back from its first frame. D-8-R4 (before the TestFlight internal build) fixes R94-1 (P3: a 401 / invalid session goes to session-refresh, then a sign-in prompt with return-to; never a retry loop) and R94-2 (P4: the 5 s budget times the detail read only, follow-up reads get 5 s each; an overrun shows "Sunucuya ulaşılamıyor · Tekrar dene · Geri", "Çevrimdışısın" only when the OS reports offline). Device runs pending S-DE-C: the four airplane rows (OQ-R94-3; run on the web export so far); OWNER_QUEUE_D8.md (19 OQs) is ruled at the S-DE-C rulings. B2 stays a declared failure until P6-ACCEPT (202 accepts `stream:<uid>`). D-P6-B-GO: P6-B (migration 203, retire) may be implemented against Mobile 7238b028 / Web 5e255284. G6 Platform >= 9f872e3a, Web >= 5e255284, Mobile >= 7238b028 (D-G6-MINIMUMS-13). D-8 node pointer -> D-8-R4; track pointers unchanged. PRODUCTION NOT_APPLIED for migrations 121–201.

# HANDOFF - JF-CLOSE-027 P7 stopped / P7-R1 re-pinned the never-applied train (AE track, 2026-10-21)

- P7 (+p7) STOPPED at item 2: no accept-list mechanism without editing 1-201; the Owner ruled D-REPIN-1. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p7-platform-20261021/TASK_RECORD_JF027_P7.md (SHA-256 411FDC5BCB3402B577A406960A6568875BCBC73B67F663548546FEF084D642CC).
- P7-R1 (+p7-r1): Platform p7 6f052898 = 5a4bb23f + 8 commits, one per class: harness (train applied as postgres only), d mojibake (294 runs / 20 files), b readers (+3 production-only client functions in 22 allow-lists), c hardened reservation functions (search_path pg_catalog), e hosted storage (#129-#137, PC-OPS-5), a re-pin (1,512 literals traced V3 -> V4), runbook (one apply path #45-#201, gates positioned), plants.
- Proof on V4 as postgres: 157 applied, 0 neutralized / refused / warnings, 73/73 REAPPLY exit 0 - with the local TEST_ONLY assumption A1: 9 Supabase realtime functions flagged by every reader audit from #146 are outside class (b) (OQ-P7-R1-1); on hosted the train stops at #146 until the Owner rules. The 10-skip chain refuses at #142 by construction (OQ-P7-R1-2).
- Owner at review 95: the #137 clean-up (tool v4 default mode: 137 events, 254 canonicalise / 26 clear; viewers see no change, the poster renderer shows 137 changed backgrounds). 028E state:201: 81 PASS / 13 FAIL, all explained (P6 / P7 merge items).
- Node P7 -> IMPLEMENTED (re-pinned) · awaiting review 95, pointer REVIEW-95; AE and all track pointers unchanged. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p7-r1-20261021/TASK_RECORD_JF027_P7_R1.md (SHA-256 F98D993D0C7D96D7229AC2D1AC2CD156C03906EA1B1C2C4E4C4EE9F09D12EED0). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-8-R4 repaired (D track, Mobile, 2026-10-21)

- Mobile d8 eacef31d = 7238b028 + 2 commits (0 sub-agents; not pushed): D8-R4-R94-1 f1e5d1e32b36f01f40871eb2ff1b46e379811787, D8-R4-R94-2 eacef31d78937a81c7aa453567a2b1b15970dbae.
- D-R94-RATINGS: R94-1 fixed (401 -> one session refresh -> silent re-read; refused -> sign-in prompt with return-to the same route, typed intent buyer_return; no retry loop), R94-2 fixed (5 s per read: detail, availability, sessions; overrun -> Sunucuya ulaşılamıyor; Çevrimdışısın only from NetInfo; new dependency @react-native-community/netinfo 11.4.1, a native build is needed).
- Proof on Platform p5-platform 04aea419 (d8-* stack): R94-1 rows 5/5 (34 cells: faked 401 7/7, real 401 expired JWT 5/5, refresh succeeds 7/7, refresh fails -> sign-in 6/6, after sign-in -> same route 4/4), R94-2 rows 3/3 (11 cells: 2 s/request opens 4/4, one read 6 s -> unreachable not offline 5/5, OS offline -> offline 2/2), matrix 48/48 (24/24 in-app + 24/24 deep link), offline 4/4; unit 54/54, suite worktree 952/952 (archive 940/952 = base set, same 12), behaviour 22/24 (B2 declared) + 10/10, e2e 10/10 x2, narrow 8/8 (+10/10 closed-sale + session-picker), expo export ios/android EXIT 0.
- 17 declared deviations; OQ-D8-R4-1..6 (OQ-D8-R4-1: screen_return also passes `screen`, the param expo-router dropped for buyer_return).
- D-8 -> REPAIRED · awaiting review 96, node pointer REVIEW-96; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-8-r4-20261021/TASK_RECORD_JF027_D8_R4.md (SHA-256 80A5B2731668121353F3FD35D282576CA8E5EE002D54E9991A11BAA239EEE253). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-10 phase 1 implemented (D track, Mobile, 2026-10-21)

- Mobile d10 b0dcef63 = 7238b028 + 8 commits (0 sub-agents; not pushed; parallel with D-8-R4, D-10-PARALLEL): D10-CLOSED-REASON 646ed37e3317641cc1ab6bef3026e0930f8df674, D10-HOME-EMPTY 2f453f36fb2fa93efc2a3f96efac7e8d47518508, D10-SESSION-BADGE 11783671e284d1a887854c963beb5c8e8a98ae15, D10-BELL-FILL 13ba8fed505774bb1bba6e1626a358e4e83bef1c, D10-FREE-TIER-PIN 4c6aadb5cbf0402dc880d4135baaa08f8fb9e04c, D10-HOME-EMPTY (fix) af4e2efcfda8bcc4c612a128d1ad3b46968ded65, D10-CLOSED-REASON (fix) a31f2f9b7777f7714694624a674341fd3284b29a, D10-SESSION-BADGE (fix) b0dcef63fd10998b1c769c9d04e0d3ba95ec5f76.
- Items (D-OQ-D8-BATCH-1): closed reason yes (matrix 52/52: 48 cells + 4 sales-closed rows = 24 cells); Home empty yes (H1); session badge yes (SB1); bell fill yes in code (unit D10-4; rendered row BF1 not reachable, OQ-D10-1); DM slot none (DM1); R84 P3 0 done, P4 listed 4 (R84-6, R84-7, R84-8, R84-9); free-tier pin yes (D2-2f behaviour + mutant).
- Proof on Platform p5-platform 04aea419 (own d10-* stack): matrix 52/52, new rows H1 / SB1 / DM1 3/3 reachable (BF1 declared not reachable); unit D-10 6/6, D-8 47/47, D-2 42/42, suite worktree 951/951, archive 939/951 = base set (12), behaviour 22/24 (B2 declared) + 10/10, e2e 10/10 x2, narrow 8/8 + 10/10, expo export android + ios EXIT 0.
- 16 declared deviations; OQ-D10-1..5. Phase 2 waits for the Owner's message with the D-8-R4 head (after review 96).
- New node D-10 (+d-10) IMPLEMENTED (phase 1, pre-rebase) · awaiting D-8-R4 head, node pointer D-10 (phase 2); track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-10-20261021/TASK_RECORD_JF027_D10.md (SHA-256 5EFE0E5761104F208DBBDF757D1EF27E03D2C728633C0AD595BF00D789380EFE). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 JF027-P6 implemented (AE track, 2026-10-21)

- Platform p6 46d02a6c = 9f872e3a + P6-202-SCHEMA / -SALESTATE / -STREAM-UID / -OPS / P6-PINS / P6-FN-STREAM / P6-DOC (0 sub-agents): migration 202 20270219120000 "P6 additive" (D-P6-SCOPE-2 minus 203; 203 is P6-B after D-8-ACCEPT).
- Both chains: rc 0 (substitute: verbatim PREIMAGE_DRIFT, neutralized copy applied); catalogue deltas identical; behaviour 1119 cells, 0 regressions 201->202, 202 file 83/83 both chains; 028E full battery 529 plants: caught 517 / missed 0 / not applicable 11 / errors 0 both chains; [r90-1] 2, [grant] 1, [p6-202] 15 caught; contracts 158 files, 1345 tests, 3 pre-existing failures identical.
- 25 declared deviations; OQ-P6-1..15.
- P6 -> IMPLEMENTED · awaiting review 93; node pointer REVIEW-93; AE pointer unchanged (P6); global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p6-platform-20261021/TASK_RECORD_JF027_P6.md (SHA-256 D00D1A7D26929E3CE217451926F267BF2471662D95F15C4E3197297043ECBC13). PRODUCTION NOT_APPLIED for migrations 121-202.

# HANDOFF - JF-CLOSE-027 P7-R2: Owner rulings on OQ-P7-R1-1..7 implemented, no test-only step left (AE track, 2026-10-21)

- Platform p7 910ea88a = 6f052898 + 6 commits: the 9 Supabase realtime functions listed by name in all 22 reader allow-lists (local revoke step removed, nothing revoked from realtime); update_reservation_status_v2 / _v3 hardened (search_path pg_catalog); the #137 clean-up as a train step (runbook 137-cleanup, backup table jf_poster_config_backup_v1 kept, 280 rows); chains full / drift-substitute (10-skip retired for V4); re-pin consequences (193 literals, 55 files #142-#201); runbook reference to MERGE_ITEMS.md.
- Proof on V4 as postgres with no test-only step: full 157/157, 0 stops, 0 warnings, 73/73 reapply; drift-substitute: planted drift before #87 refused (JF010_AUTHORITY_PREIMAGE_DRIFT, exit 2, catalogue unchanged), unplanted 0 stops. Plants 4/4, contracts 1,308 / same 3.
- 26 cleared poster places on 10 events (ids in the record) for telling organizers after launch. 028E 81 PASS / 13 FAIL = MERGE_ITEMS.md (P67-MERGE, after reviews 93 and 95).
- Node P7 -> IMPLEMENTED (re-pinned, no test-only steps) · awaiting review 95, pointer REVIEW-95; AE and all track pointers unchanged. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p7-r2-20261021/TASK_RECORD_JF027_P7_R2.md (SHA-256 FD4809D9C66A5AECA6E1BC5FC1C2FFEF61A57BFCC6667903CE5F84B4EA463316). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 96 of JF027-D-8-R4 (D track, D-8 node, 2026-10-21)

- Verdict: PASS. R94-1 and R94-2 are fixed on the review's own stack: a 401 refreshes once (faked 10/10, real expired JWT 10/10, wrong-signature 10/10), a refused refresh draws the sign-in prompt with no retry, a working back and no loop (10/10), and sign-in returns to the same route with its params (7/7); the guest CTA returns to the Event (2/2, OQ-D8-R4-1); per-read budgets: 2 s/request opens for purchase (4/4), one read held 6 s -> 'Sunucuya ulasilamiyor' at about 5 s from that read (8/8), OS offline -> 'Cevrimdisisin' (4/4); NetInfo reproducible (frozen yarn install exit 0, integrity equal, autolinked, in both export graphs); matrix 48/48, offline 4/4, refusal 8/8, missing 6/6; every proof reproduces. One P3: on Event detail the silent refresh does not re-run the modules read, so the ticket-sales module is replaced by 'erisim yetkin yok - Tekrar dene' until tapped (R96-1). Two P4 (R96-2 D-11 sheet vs screen, R96-3 unused eslint-disable). D-8 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE; next for D-8: D-8-R4-ACCEPT.
- R96-1 (proposed P3): Event detail: after a real 401 and a successful refresh only the detail read re-runs; the modules read stays 'denied', so 'Bu etkinlik ozelliklerine erisim yetkin yok - Tekrar dene' replaces the ticket-sales module until tapped (app/(tabs)/event/[id].tsx:636-640, 798-834, 1276-1290)
- R96-2 (proposed P4): 401 sign-in prompt is a screen + redirect, D-11 M-003b/c targets a sheet with prefilled e-mail and a return toast (allowed by the D-8-R4 brief; later polish packet)
- R96-3 (proposed P4): Unused eslint-disable-next-line no-control-regex at lib/buyer-return-auth-intent.ts:26 (warnings 687 -> 688; errors unchanged)
- Open questions: OQ-R96-1: fix R96-1 (re-run the modules read after a successful refresh) in a small D-8-R5 / the S-DE-C batch, or carry it to S-DE-C device runs? | OQ-R96-2: schedule the D-11 MobileReauth sheet (prefilled e-mail, return toast) for the buyer-screen and Event detail signed_out views | OQ-R96-3: native NetInfo and the 401 rows on a device / simulator in S-DE-C (with OQ-R94-3)
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review96-20261021/INDEPENDENT_REVIEW_96.md (SHA-256 5D334041AD121FEDC0BD303F17F4EFB655C0DC359DB024F9E76DC82F4AD4BD4B); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review96-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 95 of JF027-P7-R1 + P7-R2 (AE track, P7 node, 2026-10-21)

- Verdict: REPAIR_REQUIRED. The first apply is sound: V4 as postgres 157/157, 0 stops, 73/73 reapply #129..#201 (21:38); every class a row audited (1,705): old values reproduced on V3 1,703, new values on V4 1,696, no semantic difference between a production object and what the train assumes outside the known set; drift plants (#87 function, own #164 policy) refused exit 2 with the catalogue unchanged; b / c / d / e and the #137 clean-up as claimed; 028E 81 / 13 = MERGE_ITEMS; plants 4/4; contracts 1,308 / same 3.
- R95-1 (proposed P1): 26 literals are not the V4 values (21 post-image literals in #87 / #88 / #102 / #103 / #109 / #112, 5 state labels #162..#166): a REAPPLY / re-run of those six files on the train's own state refuses *_PREIMAGE_DRIFT. List with the V4 values: STALE_LITERALS.csv.
- R95-2 (proposed P2): P7-R1 deviation 9 kept that path out of the proof. R95-3 (proposed P2): gate 2 before #121 says DRIFT_STOP for request_ticket_v2 (8106517a, class d of #108), not in the records.
- P3: R95-4 runbook fingerprint broken for #45..#131; R95-5 the warning counter is vacuous (own trace: 0); R95-6 the loader sha check does not bind the restored file. P4: R95-7..R95-13.
- Node P7 -> REPAIR_REQUIRED (+review-95), pointer P7-R3; AE and all track pointers unchanged. Report C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review95-20261021/INDEPENDENT_REVIEW_95.md (SHA-256 641E961295A1C647F5B5463A5B95B357D4577459BB05A459BE14B6A2CD754BAC); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review95-20261021. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 D-10 phase 2 rebased on eacef31d (D track, Mobile, 2026-10-21)

- Mobile d10 5d781858 = eacef31d + 14 commits (0 sub-agents; not pushed): D10-CLOSED-REASON f4c022367708faec86401a71cef0238e2bdc7f42, D10-HOME-EMPTY e5188e6c1bc9f1cedb89a8737280dcb3c289213a, D10-SESSION-BADGE b26aefc9ac6027dc8dca3955379b0c7a2e1e5368, D10-BELL-FILL 2674e66a50f637d11ae8e6f7501fd8cc7b97356f, D10-FREE-TIER-PIN 75a43082516e87cf5f60d31b99b6a0a76ce86186, D10-HOME-EMPTY (fix) a0e1c61c6e19a4443755ae79e9df7a860f2f6359, D10-CLOSED-REASON (fix) a7a7eb730227137f8e751bb2b962f83886b0c67a, D10-SESSION-BADGE (fix) cffb738919fdca49495c11715080fa9293993e66, D10-P2-REASON-FOLD e9e2de9f9e0883a4685187db08a28d19326d5950, D10-P2-SOLD-OUT de7c8b4c4600399e219c40af3a7dce99fac93171, D10-P2-FEED-REMINDER e4a186d82b0ac8075baac88483f77cb29e898ae5, D10-P2-BELL-REVERT d3b555a30166e38eefc64f7c26416f47a35ed456, D10-P2-R96-1 34a4e432aabc633773a984e614c4db8489830390, D10-P2-R96-3 5d7818584e845a10a848b52a420ad9378d22143b.
- Owner rulings applied: OQ-D10-1 FeedPosterArea deleted, item 12 moot (Bell fill vendoring reverted); OQ-D10-2 reason folded into the sale read (one request); OQ-D10-3 sold out = Tükendi, Kapalı with capacity left; R96-1 fixed (module read repeats after a silent refresh); R96-3 fixed.
- Proof on Platform p5-platform 04aea419 (own d10-* stack): matrix 52/52, session rows SP 5/5, R4 rows R94-1 5/5 + R94-2 3/3 (+ offline 4/4, loaders 6/6), new rows H1 / SB1 / SB2 / BF0 / DM1 5/5 + R96-1 1/1 (4 cells; pre-fix 0/4); unit D-10 7/7, D-8 54/54, D-2 42/42, suite worktree 959/959, archive 947/959 = base set (12), behaviour 22/24 (B2 declared) + 10/10, e2e 10/10 x2, narrow 8/8 + 10/10 (final2; final 9/10 declared), expo export android + ios EXIT 0.
- 12 declared deviations; OQ-D10-P2-1..2.
- D-10 +d-10-p2 REBASED on eacef31d · awaiting review 97, node pointer REVIEW-97; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-10-20261021/phase2/TASK_RECORD_JF027_D10_P2.md (SHA-256 8917A66BC1D6389DF31F13F3016BD9CC549BA679DFAF42E9D28877A057BAA9E8). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 93 of JF027-P6 (AE track, 2026-10-21)

- Verdict: REPAIR_REQUIRED. P1 0 / P2 1 / P3 4 / P4 5: R93-1 (P2) the home-feed keyset cursor skips and repeats Events on equal starts_at (page 1 and the cursor pages use different orders); R93-2..5 (P3, Owner answers) get_event_ticket_products_v1 without sale_state, refusals carry sale_state in DETAIL, ops_unsuspend_user_v1 without p_reason, deno.lock uncommitted; both chains, catalogues, contracts, behaviour (0 regressions), 028E (529 / 517 / 0 / 11 / 0 both chains) and timing as the record P6 -> REPAIR_REQUIRED.
- R93-1 (proposed P2): The home-feed keyset cursor skips and repeats Events: page 1 orders live-first / starts_at / updated_at desc, the cursor pages (starts_at, id); with equal starts_at the next page drops or repeats rows (probe_cursor_{w,f}202)
- R93-2 (proposed P3): get_event_ticket_products_v1 does not return sale_state (deviation 1; siblings 2/3); Owner answer: P3, P6-R1
- R93-3 (proposed P3): Refused v5 / get_event_sessions_v3 calls (P0001 EVENT_NOT_FOUND / EVENT_ACCESS_DENIED) carry DETAIL {sale_state} (closed / cancelled to in-audience callers, not_found otherwise); Owner answer: a refusal carries no state -> P3
- R93-4 (proposed P3): ops_unsuspend_user_v1 takes no p_reason; the unsuspend audit row has no reason; Owner answer: P3, P6-R1 adds it
- R93-5 (proposed P3): supabase/functions/deno.lock changed by the new test and left untracked; the test is deterministic with the lock (frozen runs, lock unchanged); Owner answer: P3, P6-R1 commits it
- R93-6 (proposed P4): The 10-skip chain cannot be rebuilt from the p6 worktree (CRLF checkout: 13 skips; LF clone: 3); the review rebuilt it from a byte mirror (p5 bytes + P6 blobs: 10 skips, references EQUAL); the record is unaffected (P5 DBs reused)
- R93-7 (proposed P4): sale_state vs the Mobile helper evaluated as the caller: equal except an invite-only holder (server open / helper missing), a soft-deleted Event's owner (not_found / closed), ended_at set with ends_at ahead (helper reaches closed only via v5); the implementer's client-rule row reads events as the admin
- R93-8 (proposed P4): content_moderated in push_account: no toggle silences it; actor / host / event mutes and blocks still do (event_muted row)
- R93-9 (proposed P4): stream:<uid> is bound to the Event's own Stream asset (another Event's UID refused); the refusal is PRESENTATION_MODE_CONFLICT (Mobile maps it), not STREAM_UID_MISMATCH (D-OQ-D8-BATCH-1 not in DECISIONS.md); no security finding
- R93-10 (proposed P4): Record / naming notes: [r90-1] plants are two AND plants (not OR + AND); C197 row name; errReasonText left; 202 contract test 11 tests (node pass 34)
- Open questions: OQ-R93-1 (R93-1): cursor fix shape: one total order for every page (live-first, starts_at, id) with the cursor carrying every key, or the first page's order kept and the cursor encoding it? | OQ-R93-2 (R93-3): with no state on a refusal, should v5 / get_event_sessions_v3 answer a visible Event that is not on sale on the success path (ok, sale_state closed / cancelled, as the manager path already does) so the clients need no refusal parsing? | OQ-R93-3 (R93-6): pin the 10-skip chain's byte set (an archived mirror) for P6-R1 and P67-MERGE, so D-TESTCHAIN-SKIP10 is reproducible from git alone (OQ-R79-3)? | OQ-R93-4 (R93-8): should account / safety notices (push_account) also pass actor / host / event mutes and blocks?
- Next on the P6 node: P6-R1: repair of JF027-P6 at Platform p6 46d02a6c (review 93 REPAIR_REQUIRED: P1 0 / P2 1 / P3 4 / P4 5: R93-1 (P2) the home-feed keyset cursor skips and repeats Events on equal starts_at (page 1 and the cursor pages use different orders); R93-2..5 (P3, Owner answers) get_event_ticket_products_v1 without sale_state, refusals carry sale_state in DETAIL, ops_unsuspend_user_v1 without p_reason, deno.lock uncommitted; both chains, catalogues, contracts, behaviour (0 regressions), 028E (529 / 517 / 0 / 11 / 0 both chains) and timing as the record); the P3s rated by the Owner answers (R93-2..5) are folded into P6-R1 before acceptance; the Owner rates R93-1..10 and records D-R93-RATINGS / D-OQ-P6-ANSWERS-1. PRODUCTION NOT_APPLIED for migrations 121-202.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review93-20261021/INDEPENDENT_REVIEW_93.md (SHA-256 29FA1F8C6A618825EBCAF207965B16A0ED6C1A6EF2F71C8557B65184B1A54F50); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review93-20261021.

# HANDOFF - JF-CLOSE-027 P7-R3: review 95 repaired (AE track, 2026-10-21)

- Platform p7 53a8d79a = 910ea88a + 5 commits: the 26 stale literals of review 95 (written by repin_apply.mjs, which refuses a value whose source position is not the target position); every class (a) literal re-derived on a fresh V4 chain (1,731 rows, 0 mismatches); the re-run (REAPPLY=1) path proven for all 157 files (55 / 56: verified present); gate 2 Packet C copy with the request_ticket_v2 pre-image re-pinned; fingerprint at every position, measured server warnings, #164 policy plant, the loader hashes what it restores.
- Proof on V4 as postgres: full 157/157, 0 stops, 0 warnings (measured), reapply 157/157 with 0 refusals; drift #87 and #164 refused with their codes, catalogue unchanged; gate 2 clean, gates 1 / 3 / 4 as review 95; 028E 81/97 = MERGE_ITEMS.md; plants 4/4; contracts 1,308 / same 3.
- Organizer notice (R95-7): ORGANIZER_NOTICE_137.md (10 events; 2 archived flagged: overlay images, snapshot unchanged). OQ-P7-R3-1..3 for the Owner.
- Node P7 -> REPAIRED · awaiting review 98, pointer REVIEW-98; AE and all track pointers unchanged. Record C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p7-r3-20261022/TASK_RECORD_JF027_P7_R3.md (SHA-256 0EB9811F123AF8B049D56ADBE6A9BCC5B972D5BBE49EAD93BA748E9AD3607312). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 97 of JF027-D-10 phase 2 (D track, D-10 node, 2026-10-22)

- Verdict: PASS. Every brief row reproduces on the reviewer's own r97-* stack (final P5 04aea419, worlds rebuilt from d8wt0: plant removed, 197-200, P6 plants on the P6 world): matrix 52/52; closed reason ended / sales-closed with one select=* detail read per screen open (24/24 opens, reviewer's count); session badge 3/3; Home empty light + dark 4/4 (contrast 18.13 / 15.55); no reminder bell; R96-1 4/4 (denied copy never sampled; the same row 0/4 on eacef31d); R4 rows R94-1 5/5 (+ reviewer's port 10/10 x4, return-to 7/7, guest CTA 2/2), R94-2 3/3, offline 4/4, loaders 6/6; free-tier pin fails both mutants; proofs unit 103/103, suite 959/959 (archive 947/959, same 12 as base), behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 18/18 x3 (0 blank), export iOS + Android, frozen install exit 0. One P3 outside D-10 scope (Home failed-load view unreadable in light mode, pre-existing; OQ-D10-4) and two P4 notes. D-10 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE; next for D-10: D-10-ACCEPT.
- R97-1 (proposed P3): Home failed-load view unreadable in light mode (AsyncStateView tone="dark" on the light screen: title 1.00, body 2.54; 'Tekrar dene' 4.17 in both schemes); pre-existing since a4ed42aa, outside D-10's diff; answers OQ-D10-4
- R97-2 (proposed P4): Event detail ticket-sales module draws 'Bu etkinlik özelliklerine erişim yetkin yok · Tekrar dene' when a refresh is refused; the screen-level sign-in prompt (R94-1) is the path (Owner on OQ-D10-P2-2): note only
- R97-3 (proposed P4): Phase-2 proof gaps in the implementer's runners (return-to 4 of 7 targets, no guest CTA row, H1 light only, sessions as two rows, request count by unit test only); the reviewer's runners cover each row and all pass
- Open questions: OQ-R97-1 (R97-1): fix Home's failed-load view in the S-DE-C Mobile pass before TestFlight (tone from the app scheme, as D-10 did for the empty state; recommended), or carry it to the post-launch register?
- Track pointers unchanged (D-LEDGER-POINTERS-1). Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review97-20261022/INDEPENDENT_REVIEW_97.md (SHA-256 096B149D30D3DF6D372EED947CB054FF29F8752A7B517664D7F61541E576D62C); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review97-20261022. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 98 of JF027-P7-R3 (AE track, P7 node, 2026-10-22)

- Verdict: PASS (P1 0, P2 0, P3 0, P4 4). R95-1: 26/26 literals present; own re-derivation of all 1,731 class a rows on a fresh V4-as-postgres traced walk: 0 mismatches; every guard row evaluated: 0 refusals on first apply, re-run only #55 / #56 by design.
- R95-2: reapply 157/157, 0 refusals; #55 / #56 verified present only with the pinned post-image (altered -> exit 2; without REAPPLY the refusal stands). R95-3: gate 2 copy clean before #121; gates 1/3/4 = review 95. R95-4/5/6 fixed and demonstrated.
- Chains V4 postgres: full 157/157, 0 stops, 0 warnings measured; drift #87 / #164 exit 2 catalogue unchanged; refusals 4/4; 028E 81 / 13 = MERGE_ITEMS; plants 4/4; contracts 1,316 / 1,308 / 3.
- P4 notes: R98-1 writer trusts declared source_n; R98-2 "477" and CSV line column not traceable; R98-3 warnings total = first applies; R98-4 identity-pin files in the diff.
- Node P7 -> PASS (+review-98), pointer P7-ACCEPT; AE and all track pointers unchanged. Report C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review98-20261022/INDEPENDENT_REVIEW_98.md (SHA-256 33168B7D486A938799AAB70C53A4E39F6D389DD1455444B66F302BFB8C271C4E); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review98-20261022. PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 JF027-P6-R1 repaired (AE track, 2026-10-22)

- Platform p6 6ed3da7e = 46d02a6c + P6R1-CURSOR / -SALESTATE / -OPS-REASON / -NOTICE-BYPASS / -LOCK-EOL / -DOC (0 sub-agents): migration 202 20270219120000 edited in place (never applied; D-REPIN-1's logic, logged), review 93 R93-1..10.
- Both chains: rc 0 + reapply (substitute: verbatim PREIMAGE_DRIFT exit 2, neutralized copy applied); catalogue deltas identical; behaviour 1150 cells, 0 regressions 201->202, 202 file 114/114 both chains; 028E full battery 537 plants: caught 525 / missed 0 / not applicable 11 / errors 0 both chains; [p6r1-202] 8, [p6-202] 15, [grant] 1, [r90-1] 2 caught; contracts 159 files, 1354 tests, 3 pre-existing failures identical.
- 22 declared deviations; OQ-P6-R1-1..7; OWNER_QUEUE_P6.md 7 rows (ruled at P6-ACCEPT, D-OQ-P6-BATCH-1).
- P6 -> REPAIRED · awaiting review 99; node pointer REVIEW-99; AE pointer unchanged (P6); global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p6-r1-20261022/TASK_RECORD_JF027_P6_R1.md (SHA-256 10FCA4BB18241F13956C34F864F423A3E46E5991881CD2A8AA9FD1A5743BCD47). PRODUCTION NOT_APPLIED for migrations 121-202.

# HANDOFF - JF-CLOSE-027 P7-ACCEPT (AE track, 2026-10-22)

P7 ACCEPTED (Owner) at Platform p7 53a8d79a (P7 + R1 + R2 + R3; D-P7-OWNER-ACCEPTANCE, review 98 PASS, review 95's R95-1..6 closed). What the train is now: the 157 never-applied files #45–#201 (the manifest entries after production's head 20260917120027) re-pinned once, mechanically, on Baseline V4 (the pre-train staging clone, dump 2B29C66F…) applied as `postgres` (D-REPIN-1 classes a–e, D-REPIN-1b, D-CHAIN-ROLE-1, D-FILE-IDENTITY-2), and applicable to production as it is: production's text is the truth (D-PREIMAGE-2), the reservation functions keep their hardening at the last definition (D-HARDENED-1), train mojibake removed (D-MOJIBAKE-1), #129–#137 rewritten for hosted privileges with PC-OPS-5 (verify anon / authenticated hold no TRUNCATE on storage.objects; no revoke), #137's clean-up a train step with before-copies in jf_poster_config_backup_v1 (D-137-CLEANUP-3). Runbook (D-TRAIN-RUNBOOK-1, PC-IN-2): one apply path apply_022s_migration.sh for #45–#201 as postgres; gates 4 / 1 / 2 / 3 at their positions (gate 2 = the Packet C copy RELEASE_PREFLIGHT_014S_P7.sql); 028E only after #101; full apply 23:08 alone (local), re-run path 157/157. Proof from now on (D-PROOF-V4-CHAINS, amends D-P3-PROOF-2): production-order full apply + re-run of every file + drift-substitute; the 10-skip chain is retired. Next on the Platform: P67-MERGE (p6 6ed3da7e with 202, P6-R1 awaiting review 99, and p7 53a8d79a are separate; no single Platform head yet carries both; MERGE_ITEMS.md 13 rows + 2 notes, state:189 pins -> hardened bodies, the gate-2 copy moves next to 028E); OWNER_QUEUE_P7.md (2 rows) is ruled at the P67-MERGE rulings. Next on S: S-DE-B-R2 (issued by the Owner): the staging re-run of the train from the restored pre-train state (D-SDE-B-RERUN). G6 per D-G6-MINIMUMS-14 (train 53a8d79a; 202 p6 pending; Packet C Platform head = the P67-MERGE head; Web 5e255284, Mobile 7238b028). POST_LAUNCH.md +4 (organizer notice, backup-table drop, repin_apply.mjs retirement, checkin_ticket_v2_unsafe comment in P6-B). P7 node pointer -> P67-MERGE; AE pointer P6 (unchanged). PRODUCTION NOT_APPLIED for migrations 121–201.

# HANDOFF - JF-CLOSE-027 S-DE-B-R2 staging at 201: the Packet C rehearsal of runbook 53a8d79a (S track, 2026-10-22)

- Pre-train state verified (no restore), fresh dump. Train #45-#201 through apply_022s_migration.sh <n> as postgres (session pooler): 157/157, attempt 1 each, 0 server WARNINGs, wall-clock 10:27 (the Packet C window number, gates + operator steps included); 137-cleanup 280 backup rows; 4 declared deviations, none in a migration.
- Gates at their positions: G2 no DRIFT_STOP (POST_* after #123). Packet C decision items: G1 36 C5_OWNER_OWN_EVENT, G3 1 unreconciled host chain, G4 42 paid products without a ready account / 6 seated gift orders / 35 expired pending orders.
- Operator steps: PC-OPS-2 refused by hosted (55P02) = not applicable, ttl stays 6 h; job 8 target staging, unpaused; PC-OPS-5 ok. Post-train: 028E 81 PASS / 13 FAIL = MERGE_ITEMS exactly; P7 preflight PASS; logins 3/3; RPCs 53/53; suspend / unsuspend ok.
- Stream: provider ready, but the webhook / refresh path fails (Edge defect in cloudflare-stream.ts, also on P6); signed URLs 200 once ready. Stripe: paid with 4242, the webhook never arrives (staging endpoint is not a Connect endpoint); reconcile -> paid -> ticket; Ops unpublish -> notice -> refund succeeded.
- RUNBOOK_FIXES.md 14 items for P67-MERGE (per-section operator steps missing from the order list, PC-OPS-2 text, statement_timeout, 028E job-8 schedule, Connect webhook, Ops identity provisioning, ...). OQ-SDE-B2-1..12.
- S-DE -> STAGING_AT_201 · rehearsal 10:27 · playback NOT via webhook (Edge E1; signed 200 after a diagnostic projection) · paid path via reconcile (no Connect webhook; paid, ticket, refund) · runbook fixes 14, node pointer S-DE-C; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-b-r2-20261022/TASK_RECORD_JF027_SDE_B_R2.md (SHA-256 5793D26DD8BC0094A0D846F3ED3CC03351AADCAF8E5F5E1D36AC0ACA458DC828). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 independent review 99 of JF027-P6-R1 (AE track, 2026-10-22)

- Verdict: PASS. P1 0 / P2 0 / P3 1 / P4 3: the R93-1..8 repairs are present and re-derived on own chains; R99-1 (P3, the Owner's rule for OQ-P6-R1-2) an invite-only Event's ticket holder outside its share group cannot read the Event (the events SELECT policy admits an entitlement only for ended / archived / cancelled Events) -> Mobile 'Etkinlik bulunamadı'; fix in 202 at P6-R2 (or P67-MERGE); R99-2..4 notes P6 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R99-1 (proposed P3): Invite-only Event: a ticket holder outside the share group (a transferred ticket) gets an empty detail read through PostgREST (events_select_policy_v6 admits has_event_entitlement_v1 only for ended / archived / cancelled) while v5 answers ok / open_for_sales true / sale_state not_found and products not_found; Mobile shows 'Etkinlik bulunamadı' (D-CLOSED-SALE-1B covers cancelled only). Fix: P6-R2 in supabase/migrations/20270219120000_p6_additive.sql (policy successor + its _event_sale_state_v1 copy + the 028E state:202 pin), or P67-MERGE
- R99-2 (proposed P4): The three ticket reads answer callers the events policy hides: v5 ok + products + open_for_sales true with sale_state not_found (holder outside the group); products rows to a stranger on a cancelled / draft Event (not_found) (OQ-P6-R1-3): the gate is wider than the detail read
- R99-3 (proposed P4): 202's diff = the 27 logged edits + generated header / image checks / pins + one generated function-body row not in the edit log (the reader audit v6 allowlist row of get_event_ticket_products_v1: REF_EVENTS -> CALLS_READER); record wording
- R99-4 (proposed P4): Anon receives no server sale_state (42501 on all three reads); the Mobile helper's detail-only rule answers open on 10 Events the server rates closed (e.g. ended_at set, sales window ended); Mobile note (P6-R1 deviation 10)
- Open questions: OQ-R99-1 (R99-1): which holders does the events SELECT policy admit while an invite-only Event is published / live: a valid ticket only, or any entitlement (gift reservation, participant)? | OQ-R99-2 (R99-2, OQ-P6-R1-3): align the gate of v5 / sessions / products to the detail read (refuse a caller the events policy hides), or the policy to the gate?
- Next on the P6 node: P6-ACCEPT: Owner acceptance of JF027-P6 (+R1) at Platform p6 6ed3da7e (review 99 PASS: P1 0 / P2 0 / P3 1 / P4 3: the R93-1..8 repairs are present and re-derived on own chains; R99-1 (P3, the Owner's rule for OQ-P6-R1-2) an invite-only Event's ticket holder outside its share group cannot read the Event (the events SELECT policy admits an entitlement only for ended / archived / cancelled Events) -> Mobile 'Etkinlik bulunamadı'; fix in 202 at P6-R2 (or P67-MERGE); R99-2..4 notes); R99-1 (P3, the Owner rule) is placed by the Owner: fixed in 202 at P6-R2 before acceptance, or carried to P67-MERGE; the Owner rates R99-1..4 and records D-R93-RATINGS / D-FEED-CURSOR-1 / D-OQ-P6-BATCH-1 and the review-99 answers. PRODUCTION NOT_APPLIED for migrations 121-202.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review99-20261022/INDEPENDENT_REVIEW_99.md (SHA-256 1932511559DEF721F5C15D9B3F57707A5AF80A64ED9B7355BAFFFD6C3CF0757E); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review99-20261022.

# HANDOFF - JF-CLOSE-027 S-PW implemented (D track, Web, 2026-10-22)

- Web spw a59b02d6 = 5e255284 + 14 commits (0 sub-agents; not pushed) on the spw-* stack at p6-platform 6ed3da7e (202; review 99 / P6-ACCEPT pending; acceptance targets the P67-MERGE head).
- Delivered: R89-1/2/3; Ops console D-11 OPS 1-5; Web auth W-AUTH 1-7 incl. Ops TOTP enrol / verify; public /e/:id (public_cta, v5 sale_state); legal 4 x 4 with the publish gate (drafts); marketing home; draft-only creation; staging env templates.
- Proof: clean clone a59b02d: npm ci dashboard/web 0, tsc 0/0, node 629/629, vitest 985+11, web 122+1 skipped/123, builds 0, scanners 0/0, sweep T3, prod refs 0, legal gate fails on the drafts; flows A-I 9/9, prior D-5/D-5-R1 10/10 (5 SPW-EDIT checks), S-PW 10/10 (175/175), contrast 44 captures min 4.69, Lighthouse a11y 8/8 = 100.
- OQ-SPW-1..17; OWNER_QUEUE_SPW.md 16 rows; 11 declared deviations. Next for S-PW: REVIEW-100. Track / global pointers unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pw-20261022/TASK_RECORD_JF027_SPW.md (SHA-256 98C3EECC32BCC12A3C3B3D75249A36B7E0C3276DD6BAA5621109AF788E336648). PRODUCTION NOT_APPLIED for migrations 121-202.

# HANDOFF - JF-CLOSE-027 P6-ACCEPT (AE track, 2026-10-22)

P6 (+R1) ACCEPTED (Owner) at Platform p6 6ed3da7e (migration 202 `20270219120000` additive + 028E pins + the Stream function fix + runbook; D-P6-OWNER-ACCEPTANCE; review 99 PASS, review 93's R93-1 (P2) and R93-2..5 (P3) closed by P6-R1 and re-verified). Recorded: D-R93-RATINGS, D-FEED-CURSOR-1 (one keyset (starts_at, id) on every feed page, is_live flag), D-R99-RATINGS, D-OQ-P6-ANSWERS-1, D-OQ-P6-R1-ANSWERS-1, D-OQ-P6-BATCH-1 (OWNER_QUEUE_P6.md 7/7), D-PLATFORM-CONTRACT-FORM-1 (static pins + run-time behaviour rows on both chains is the Platform contract-test convention), D-PLATFORM-FEE-1 (platform_fee_bps setting, default 0, read at checkout; launch without a fee) and D-G6-MINIMUMS-15. Next on AE: P67-MERGE (node RULED · awaiting brief; the Owner issues the brief): one Platform head from p7 53a8d79a (train #45-#201, V4) and p6 6ed3da7e (202), merge-base 9f872e3a; it carries MERGE_ITEMS.md (13 + 2), P6-B (203) folded in (D-P6-B-GO), R99-1 (P3: invite-only holder by transfer hidden by the events read policy; fix there, not P6-R2) and R99-2..4, D-OQ-P6-BATCH-1 items 1 / 2 / 4 (ops_required +1 RPC, PC-OPS-3 runbook text, feed price = lowest currently purchasable price with mixed_currency), D-PLATFORM-FEE-1 verify / implement, OWNER_QUEUE_P7.md (2) at its rulings; open: OQ-R99-1/-2, OQ-P6-R1-3/-4/-5. G6 per D-G6-MINIMUMS-15 (train 53a8d79a; 202 6ed3da7e; Packet C Platform head = the P67-MERGE head, pending; Mobile 5d781858; Web 5e255284). P6 node pointer and AE pointer -> P67-MERGE. PRODUCTION NOT_APPLIED for migrations 121–202.

# HANDOFF - JF-CLOSE-027 independent review 100 of JF027-S-PW (D track, 2026-10-22)

- Verdict: REPAIR_REQUIRED. P1 0 / P2 1 / P3 4 / P4 6: R100-1 (P2) the legal drafts are served by the public build while the publish gate fails (no 'yakında' state); R100-2 age 13 -> 16 and R100-3 user search wiring (P3, S-PW-R1 per the Owner answers); R100-4 (P3) the 8 h Ops expiry intermittently lands on the Organizer sign-in without the server logout (counted S-PW flows 9/10, 172/173, not the claimed 10/10); R100-5 (P3) TR legal drafts assert a DPO / trade register / GDPR-only framing and misstate the deleted-reporter rule; R100-6..11 notes S-PW -> REPAIR_REQUIRED.
- R100-1 (proposed P2): The legal drafts are reachable in the public build while the publish gate fails: web/src/App.tsx:29-32 routes the four pages unconditionally, LegalPage.tsx:13 bundles every web/legal/*/*.md and renders the draft with a banner; the gate only runs in build:publish, npm run build ships the drafts; no 'yakında' state exists. Fix in S-PW-R1: gate-driven build flag, 'yakında' state, drafts not bundled, test
- R100-2 (proposed P3): Sign-up age 13 (dashboard/src/lib/accountProfileContract.ts:4 MIN_SIGNUP_AGE; locales tr/en/de/es.json:3485 ageRequired) while the Owner answer, D-11 W-AUTH 3, D-7 and the legal drafts say 16 -> S-PW-R1
- R100-3 (proposed P3): Ops user search by name / handle / e-mail not wired (opsAccounts.ts filterAccounts searches the loaded rows by id / looked-up name only) -> Platform ops_search_users_v1 at P67-MERGE, Web wiring in S-PW-R1
- R100-4 (proposed P3): OpsGuard.tsx:52-58: the 8 h expiry signOut effect fires while the guard is still loading; intermittently the session is dropped without POST /auth/v1/logout and AuthGuard sends the operator to /login?next=/ops/users (no expired notice; GoTrue aal2 session and refresh token left unrevoked); counted MFA flow 8/9 + exception, S-PW flows 9/10 172/173 vs the record's 10/10 175/175; diagnostics 1/3, 2/4, 1/6, 0/4
- R100-5 (proposed P3): TR legal drafts assert a DPO (privacy.md:12, imprint.md:20), a trade register entry (imprint.md:14), GDPR/EEA-only transfer framing without KVKK / VERBİS (privacy.md:28), an unverified privacy@join-folk.com mailbox, and misstate R90-3 (privacy.md:32: reports about you, not reports you made, show 'silinmiş hesap')
- R100-6 (proposed P4): Suspension durations 7 / 30 gün shown disabled, only Süresiz sent (OpsUsersPage.tsx:219, opsAccounts.ts:91-94): no dead action -> post-launch register
- R100-7 (proposed P4): Unpublish organizer e-mail checkbox disabled (OpsEventPage.tsx:119): no dead action -> post-launch register
- R100-8 (proposed P4): Unpublish page event facts (reports, holders) '—', revenue absent (OpsEventPage.tsx:105-106): no dead action -> post-launch register
- R100-9 (proposed P4): Public cancelled state shows its own badge and no photos link (publicSaleState.ts:63) where §6h groups ended / cancelled under 'Bitti' + 'Etkinlik fotoğraflarına bak'
- R100-10 (proposed P4): OPS 2 divergences: lift as a dialog (DEV-SPW-6); header '—' for an unnamed account while OPS 1 says 'Adsız hesap' (OpsAccountPage.tsx:107); 'Askıya al' offered on an active suspension (OpsAccountPage.tsx:140)
- R100-11 (proposed P4): A guest sees the buy CTA on a sold-out Event (v5 answers signed-in callers only; publicSaleState.ts:80), declared in the record (PUB, OQ-SPW-14)
- Open questions: OQ-R100-1 (R100-4, OQ-SPW-16): should the 8 h Ops session also be ended server-side (logout of the aal2 session, or a server cap on the aal2 session age in auth_is_ops()), or does the client cap suffice for Packet C? | OQ-R100-2 (R100-5): which regime does the Turkish legal text address (KVKK 6698: veri sorumlusu, irtibat kişisi, VERBİS, Kurul) and does a GDPR DPO / EU representative exist; is privacy@join-folk.com a real mailbox? (lawyer review, Packet C) | OQ-R100-3 (R100-11): accept the guest inference on sold-out Events, or add an anon-readable sale state on the public share read?
- Next on the S-PW node: S-PW-R1: repair of JF027-S-PW at Web spw a59b02d6 (review 100 REPAIR_REQUIRED: P1 0 / P2 1 / P3 4 / P4 6: R100-1 (P2) the legal drafts are served by the public build while the publish gate fails (no 'yakında' state); R100-2 age 13 -> 16 and R100-3 user search wiring (P3, S-PW-R1 per the Owner answers); R100-4 (P3) the 8 h Ops expiry intermittently lands on the Organizer sign-in without the server logout (counted S-PW flows 9/10, 172/173, not the claimed 10/10); R100-5 (P3) TR legal drafts assert a DPO / trade register / GDPR-only framing and misstate the deleted-reporter rule; R100-6..11 notes); expected content: sign-up age 16 (R100-2), Ops user search wiring on ops_search_users_v1 from P67-MERGE (R100-3), the legal routes in the "yakinda" state while the gate fails (R100-1), the Ops 8 h expiry sign-out (R100-4), the R90-3 sentence of the privacy drafts (R100-5); the Owner rates R100-1..11 and records D-DESIGN-D11 / D-SPW-SCOPE / D-LEGAL-DRAFT-1 and the review-100 answers. PRODUCTION NOT_APPLIED for migrations 121-202.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review100-20261022/INDEPENDENT_REVIEW_100.md (SHA-256 DADADB2EE8060021F05881526317AE8723C9F29C7138BA5E4E858655F18C04E3); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review100-20261022.

# HANDOFF - JF-CLOSE-027 S-PW-R1 repaired (D track, Web, 2026-10-22)

- Web spw 5914f490 = a59b02d6 + 7 commits (0 sub-agents; not pushed) on the spw-* stack at p6-platform 6ed3da7e (202; no P67-MERGE head carries ops_search_users_v1 yet).
- Repaired: R100-1 legal routes 'Yakinda' in every build while the gate fails (drafts never bundled), R100-2 age 16, R100-3 user search behind a probe (RPC absent on 6ed3da7e), R100-4 Ops 8 h expiry 5/5 with GoTrue revocation, R100-5 draft corrections x4 languages, P4 sold-out disabled CTA (signed-in) + cancelled as ended.
- Proof: clean clone 5914f49: tsc 0/0, dashboard node 638/638, vitest 992+11, web 127+1skip, builds + legal bundle 5/5, A-I 9/9, prior 10/10, S-PW 11/11 214/214, contrast min 4.69, Lighthouse 14/14 = 100.
- OQ-SPW-R1-1..7; Owner-pending from S-PW / review 100: 11; 11 declared deviations. Next for S-PW: REVIEW-102. Track / global pointers unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pw-r1-20261022/TASK_RECORD_JF027_SPW_R1.md (SHA-256 7434ED5A76FBB652B77087CFC85BB3D1D8DB40C8B14DFDC3037AF95B62BDEA03). PRODUCTION NOT_APPLIED for migrations 121-202.

# HANDOFF - JF-CLOSE-027 independent review 102 of JF027-S-PW-R1 (D track, 2026-10-22)

- Verdict: PASS. P1 0 · P2 0 · P3 1 · P4 3 (R102-1..4); R100-1..5 fixed and reproduced on the reviewer's own stack and clean clone; P4 items as ruled; the Users search wiring does not match the P67-MERGE function being built (R102-1, carried to S-PW-R2) S-PW -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R102-1 (proposed P3): The Users search calls ops_search_users_v1(p_query) and reads {user_id, username, email, tier, suspended}; the P67-MERGE function being built is ops_search_users_v1(p_q, p_limit) answering {id, handle, email_masked, status, created_at}: on a P67 base the call is PGRST202, the probe records 'absent' and the page keeps the local filter with 'Sunucu araması henüz yok' (silent); carry to S-PW-R2
- R102-2 (proposed P4): The search probe is kept per tab (sessionStorage jf-ops-user-search-v1) and never cleared on sign-out, the 8 h expiry or a new Ops sign-in: 'once per Ops session' is 'once per tab'
- R102-3 (proposed P4): isOldEnough compares with today's UTC date: in Türkiye a user turning 16 is refused from 00:00 to 03:00 local time on the birthday (pre-existing logic; the 16 boundary itself is correct)
- R102-4 (proposed P4): Flows A-I flow F (save path <= 500 ms, untouched area-editor code) is load-sensitive: 559 ms with concurrent builds, 9/9 on a quiet rerun; the implementer saw 548 ms in an uncounted run
- Open questions: OQ-R102-1 (R102-1): in S-PW-R2, call the P67 signature as committed and treat PGRST202 on a P67+ base as a failure (or drop the probe), keep the id lookup local for a UUID, map QUERY_TOO_SHORT to a hint; and should the Users rows show the masked e-mail only (P67 returns email_masked)? | OQ-R102-2: the 16 rule is client-side only on Web (and Mobile, S-DE-C); no Platform check of the date of birth exists on 6ed3da7e (grep). Should P67 or a later Platform packet enforce it server-side?
- Next on the S-PW node: S-PW-ACCEPT: Owner acceptance of JF027-S-PW at Web spw 5914f490 (review 102 PASS: P1 0 · P2 0 · P3 1 · P4 3 (R102-1..4); R100-1..5 fixed and reproduced on the reviewer's own stack and clean clone; P4 items as ruled; the Users search wiring does not match the P67-MERGE function being built (R102-1, carried to S-PW-R2)); the Owner rates R102-1..4 and records D-DESIGN-D11 / D-SPW-SCOPE / D-LEGAL-DRAFT-1 / D-R100-RATINGS / D-LEGAL-GATE-1 and the review-102 answers; then S-PW-R2 = the Users search wired to ops_search_users_v1 as committed at P67-MERGE (R102-1 / R102-2) + the guest sold-out from the public state read (D-P67-ADD-1), a small follow-up before Packet C. PRODUCTION NOT_APPLIED for migrations 121-202.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review102-20261022/INDEPENDENT_REVIEW_102.md (SHA-256 9FA79049F544B28046FF815A26E3C3D68E0E134831792BEC059977F6919AAB38); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review102-20261022.

# HANDOFF - JF-CLOSE-027 S-DE-C phase A: TestFlight internal build 33 against staging, Stripe Connect webhook, Owner device run (S track, 2026-10-22)

- Mobile sdec e889147e = 5d781858 + SDEC-R97-1 (Home error view contrast, R97-1 fixed) + SDEC-EAS-STAGING (EAS profile staging; preview environment because the plan refuses custom environments). iOS build 33 (f349b45b) on TestFlight, Android apk 9f176a7e.
- Stripe Connect endpoint on staging (test mode, DEV Sandbox): a payment on a connected account is paid by the webhook, no reconcile (probe and on device, order 1f4f1b53). The function verifies one secret; production needs both (OQ-SDE-C-14, PC-OPS-7).
- Owner device run 42 rows: PASS 35, FAIL 3 (7, 10, 23), E1 row 37 (publish PASS, video dropped in the client), row 3 not testable by hand, 6 and 42 skipped. Main findings: create flow drops the chosen video (OQ-SDE-C-11, P2), default background as still (OQ-9), old/new create screens mixed (OQ-8), poster host literal (OQ-3, staging patched as DEV-SDEC-STAGING-1, real fix D-STORAGE-BASE-1 in P67-MERGE).
- Hosted Auth applies config changes ~10 min after the read-back changes; check exp - iat on an issued token (OQ-SDE-C-23). Row 23 stays for phase B.
- S-DE -> TESTFLIGHT_INTERNAL build 33 on staging@201 (functions 04aea419, E1 known) · device run 35/42 · phase B after P67-MERGE, node pointer S-DE-D; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-c-20261022/TASK_RECORD_JF027_SDE_C.md (SHA-256 9EC4658F743FFEF32A910E82B85B66240B25F994F86CCA336C15678580810BF5). PRODUCTION NOT_APPLIED for migrations 121-201.

# HANDOFF - JF-CLOSE-027 JF027-P67-MERGE implemented (AE track, 2026-10-22)

- Platform p67 c3b5fff3 = p7 53a8d79a + p6 6ed3da7e (P67-MERGE-BASE, 46 conflicts) + P67-PINS / -FN-E1 / -202-R99 / -203 / -RUNBOOK / -ADD / -ADD3 / -ADD3b / -DOC (0 sub-agents): one Platform head carrying the P7 train #45-#201, 202 (regenerated on V4, edited in place) and 203 (P6-B retire).
- full chain #45-#203 159/159 stops 0 warnings 0 (37:09), re-run 159/159 refusals 0, drift x2 refused exit 2; 028E at #203 114 PASS / 0 FAIL / 2 MANUAL; plants 583: 570 caught, 0 missed, 5 silence controls, 8 n/a; behaviour 3528 cells regressions 0 (201->202, 202->203), new rows 168 at 202 + 6 at 203; contracts 168 files 1406 / 1398 pass / 3 pre-existing; gates 1-4 equal to P7-R3 (decision items 36 / b69dec43 / 42 / 6 / 35).
- Owner addenda in 202: D-P67-ADD-1 (ops_search_users_v1, sold_out), D-STORAGE-BASE-1 (no production literal), D-AGE-16-SERVER (+ OQ-P67-17: BIRTHDATE_REQUIRED); POST_LAUNCH.md +AUTH-HOOK-1 (OQ-P67-16).
- 21 declared deviations; OQ-P67-1..17; OWNER_QUEUE_P67.md 22 rows (5 gate decision items with recommendations).
- P67-MERGE -> IMPLEMENTED · awaiting review 101; node pointer REVIEW-101; AE pointer unchanged (P67-MERGE); global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p67-merge-20261022/TASK_RECORD_JF027_P67_MERGE.md (SHA-256 E220102AD3CD907A6C3169B0ACCB70909B566B9D5064D32392BDDC541904C820). PRODUCTION NOT_APPLIED for migrations 121–203.

# HANDOFF - JF-CLOSE-027 D-12 implemented (D track, Mobile, 2026-10-23)

- Mobile d12 6ff3f10c = e889147e + 17 commits (0 sub-agents; not pushed): D12-ONE-CTA bd7d408c3a8c77f734255960c72c5b1e8f4f03cf, D12-TICKET-DEEP 246acccb9fc35f040966042728302406dae1634b, D12-GALLERY-SAVE fdbe96cf03efd53600417817db4cd3b07571c30b, D12-AGE-16 1ae9c8f7c0cd8198512f6c42c38db2e57251f6fd, D12-POSTER-NOT-PHOTO d1a2020090bb2cee6b8b72fca2d11ee56a77aaa3, D12-RELICS 590bc2baedd897db70001769df379a273863a7f8, D12-CITY-GEO 92cb6f58237ecc2dba4bab4be4f849f7604e5c20, D12-SESSION-PATH 9f7770716fb358e0b0a3cc5fec7432c86a534a62, D12-PAY-RETURN 710b12e6610e0ce0188329a0be04048d5bd5f79e, D12-NOTIF-ENTRY e2f3a7ec03de482e432642875a6d45e6f6672464, D12-FRIENDS 0d9f8ddab9c4ea850568b7870362840c672182af, D12-SOCIAL-MENU af3d9d36df80422df7deeb8ac5a2e6f1b12a9e7b, D12-PHOTOS-TAB 9b17256bb28a46c94994f0c2e1a5cfc5bce0657c, D12-CREATE-DEC aa4885d045611380f28ddd0a6d7595d25593fb9f, D12-VIDEO-KEEP 301e23efbb45336db1096461cfe74e3a0b74ff3b, D12-NO-DEFAULT-BG 50aafb626dae1264f6aed2adcb1589b619683242, D12 contrast test 6ff3f10c9cf39c94dce8a9e262bc2552af90fc5d.
- Proof on Platform p6-platform 6ed3da7e (own d12-* stack): matrix 52/52, R4 / D-10 rows ui_d10 103/103, R96-1 1/1 (4/4 cells), auth 5/5, budget 3/3, airplane 4/4 + loaders 6/6, D-12 rows 48/48; unit D-12 17/17 (+ D-10 7/7, D-8 54/54, D-2 42/42, S-FEED 38/38, LANG 23/23), suite worktree 978/978; archive 966/978 = base 949/961 (same 12), behaviour 22/24 (only B2, declared) + 10/10, e2e 10/10 x2, narrow D-12 24/24, D-8 8/8, closed-sale 10/10, expo export EXIT 0 (archive and clean clone), frozen install exit 0 (yarn 1.22.22, clean clone), contrast min 4.82.
- 24 declared deviations; OQ-D12-1..24.
- New node D-12 +d-12 IMPLEMENTED · awaiting review 103, node pointer REVIEW-103; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-12-20261022/TASK_RECORD_JF027_D12.md (SHA-256 78BA0FBF29E598052F3D8AC80955CB734225659D6A0F4EA46C3303605A88C7D9). PRODUCTION NOT_APPLIED for migrations 121-202.

# HANDOFF - JF-CLOSE-027 independent review 101 of JF027-P67-MERGE (AE track, 2026-10-23)

- Verdict: REPAIR_REQUIRED. P1 0 / P2 3 / P3 3 / P4 6: mode A (code and proof) holds on own V4 chains (159/0/0 34:07, re-run 0 refusals, drift x2, 028E 114/0/2, plants 583/570/0/5/8, behaviour 3528 cells 0 regressions, contracts 1398/1406 3 pre-existing, functions 55/55 + 272/2 pre-existing; 203 retires nothing a client at Mobile e889147e / Web 5914f490 calls); mode B (operator dry run of PACKET_C_RUNBOOK.md) finds three steps the operator cannot execute from the text alone: R101-1 PC-OPS-6 omits the ops_identities_v1 row and asks for a check the person's session may not run; R101-2 no 'Owner decides here' / continue-stop rule at the gate steps; R101-3 gates 1/3/4 outside the export at an unnamed root without hash pins. Repair is runbook text only (P67-R1). P67-MERGE -> REPAIR_REQUIRED.
- R101-1 (proposed P2): PACKET_C_RUNBOOK.md 0.3 (PC-OPS-6): auth_is_ops() also needs an active public.ops_identities_v1 row (V4: 2 rows) and is EXECUTE service_role only; the step names neither, its check SELECT public.auth_is_ops() is refused 42501 in the person's session, and a flagged aal2 account without the row gets OPS_MFA_SESSION_REQUIRED. Fix: add the ops_identities_v1 INSERT (as postgres) per named account and check with rpc/ops_get_session_authority_v1
- R101-2 (proposed P2): PACKET_C_RUNBOOK.md 2.4 / 2.6 / 2.13: the gate steps name the decision items (G1, G3, G4-a/-b/-c) but carry no 'Owner decides here' marker and no continue / stop rule when the production output differs from the ruled values (36 / b69dec43 / 42 / 6 / 35, reproduced exactly on V4)
- R101-3 (proposed P2): Gates 1, 3, 4 are given as JF-CLOSE-012/..., JF-CLOSE-009/..., JF-CLOSE-015/... paths relative to an unnamed evidence root, are not in the head export the runbook says every file comes from, and carry no hash pin (gate 2 is in tools/jf028e-edge/gates/ with its LF sha256). Fix: copy them next to gate 2 with pins, or name the root and pin
- R101-4 (proposed P3): 0.4 (PC-OPS-7): the 14 Stripe events are not listed (13 handled types + payment_intent.payment_failed) and 'live account' conflicts with §6.7 (test mode only at this head)
- R101-5 (proposed P3): The sign-in settings note ('confirm an Auth config change on an issued token, exp - iat; ~10 min delay', S-DE-C OQ-SDE-C-23) is absent from PACKET_C_RUNBOOK.md
- R101-6 (proposed P3): No expected wall-clock per section (only the 53a8d79a staging train time 10:27); measured local train 17:07 apply / 20:00 with gates
- R101-7 (proposed P4): Runbook wording: 3.1's expected FAIL list (vault rows already PASS after 1.5; the paused reconcile cron row FAILs), 1.5's elided TARGET_* command, 1.4's missing CLI line, 198 creates a missing cron job active, 'previous release' of the functions unnamed, the vault check header vs the runbook positions, the client minimums vs e889147e / 5914f490
- R101-8 (proposed P4): OQ-P67-9 characterised: the two unpinned refusals are 42501 auth_is_ops from the professional-application tables' policies on a direct SELECT (permission artefact, no client reads them); venue_layout_seats 63.6-69.4 ms x5 quiet (probe timeouts are load artefacts); client-shaped probers during the whole train: max wait 1.41 s (#193), 201 <= 1.12 s, 202 <= 1.04 s, nothing over 2 s
- R101-9 (proposed P4): A direct UPDATE of storage.objects as the bare supabase_storage_admin role is refused 42501 (shared_media_quarantine_v1) since #169 (pre-existing train file); service_role / authenticated pass; confirm on hosted Storage in S-DE-D
- R101-10 (proposed P4): Functions: platform_fee_bps 10000 is allowed by the CHECK but the Stripe adapter throws when the fee equals the amount; Cloudflare delete treats any 404 as already deleted without checking the error code
- R101-11 (proposed P4): Outside the train: apps/web/app/auth/reset-password/page.tsx:25 falls back to the production project URL literal when NEXT_PUBLIC_SUPABASE_URL is unset (pre-existing, not in S-DE-A's list)
- R101-12 (proposed P4): Mobile sign-up sends date_of_birth via toISOString() (UTC), so a UTC+ local midnight becomes the previous day and the server's 16-year rule can accept one day early (route to Mobile)
- Open questions: OQ-R101-1 (R101-2): the Owner's in-window rule when a production gate value differs from the ruled value (stop, or a tolerance)? | OQ-R101-2 (R101-9): S-DE-D's hosted Storage smoke should replace / move an object to show the Storage API never updates storage.objects as the bare supabase_storage_admin role | OQ-R101-3 (R101-1): are the named launch Ops accounts the two identities already in ops_identities_v1, or new ones?
- Next on the P67-MERGE node: P67-R1: repair of JF027-P67-MERGE at Platform p67 c3b5fff3 (review 101 REPAIR_REQUIRED: P1 0 / P2 3 / P3 3 / P4 6: mode A (code and proof) holds on own V4 chains (159/0/0 34:07, re-run 0 refusals, drift x2, 028E 114/0/2, plants 583/570/0/5/8, behaviour 3528 cells 0 regressions, contracts 1398/1406 3 pre-existing, functions 55/55 + 272/2 pre-existing; 203 retires nothing a client at Mobile e889147e / Web 5914f490 calls); mode B (operator dry run of PACKET_C_RUNBOOK.md) finds three steps the operator cannot execute from the text alone: R101-1 PC-OPS-6 omits the ops_identities_v1 row and asks for a check the person's session may not run; R101-2 no 'Owner decides here' / continue-stop rule at the gate steps; R101-3 gates 1/3/4 outside the export at an unnamed root without hash pins. Repair is runbook text only (P67-R1).); the repair is runbook text only (PACKET_C_RUNBOOK.md / APPLY_RUNBOOK_022S.md and the gate copies; no migration, pin or function change); the Owner rates R101-1..12 and records the P67 pending-record rulings and the review-101 answers. PRODUCTION NOT_APPLIED for migrations 121-203.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review101-20261023/INDEPENDENT_REVIEW_101.md (SHA-256 434BB2EF6A50E28251CC93AADE69AFC6B75F9426CEDA4651F589DA7F9FE2FC5F); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review101-20261023.

# HANDOFF - JF-CLOSE-027 JF027-P67-R1 repaired (AE track, 2026-10-23)

- Platform p67 59236d01 = c3b5fff3 + P67R1-RUNBOOK-OPS6 / -RUNBOOK-GATES / -RUNBOOK-TEXT / P67R1-DOC (0 sub-agents): the runbook-only repair of review 101 (R101-1..12).
- R101-1 PC-OPS-6 complete (ops_identities_v1 INSERT, verified as the account: ops_get_session_authority_v1 200 ok:true, auth_is_ops 42501 by design, ops_get_launch_dashboard_v3 200); R101-2 five OWNER DECIDES HERE boxes + D-GATE-DECISIONS-1 rule; R101-3 gates 1/3/4 in tools/jf028e-edge/gates/ with LF pins; R101-4..6 Stripe 14 events both endpoints, Auth change on an issued token (3.11), window plan + section times; R101-7..12 text / routed.
- Dry run of the repaired PACKET_C_RUNBOOK.md on a fresh Baseline V4: 73/73 steps executable from the text; train 159/159 exit 0, 0 warnings, 7:40 local with gates; 5 boxes 42/6/35 c0, 36, 0 DRIFT_STOP, T1 0/P2D 0, 1 chain b69dec43 -> CONTINUE; 028E 108/5/3 -> 114/0/2; PC-OPS-6 live 9/9 (+4 negative controls); 3.11 2/2; live smoke 7/7; box negative controls 11/11; diff c3b5fff3..HEAD only runbook files + tools/jf028e-edge/gates/ (6 files, 0 lines under supabase/); 028E sha256 E006CBCB... unchanged; no migration / pin / function change.
- 10 declared deviations; OQ-P67-R1-1..7; OQ-R101-1..3 answered in the record; D-R101-RATINGS / D-GATE-DECISIONS-1 pending record at P67-ACCEPT.
- P67-MERGE -> REPAIRED (runbook) · awaiting review 104; node pointer REVIEW-104; AE pointer unchanged; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p67-r1-20261023/TASK_RECORD_JF027_P67_R1.md (SHA-256 5D4B24F0AD32FEAF258E1A132C34B2C9BCAF2866DAEC445F68972E530D17DE2E). PRODUCTION NOT_APPLIED for migrations 121–203.

# HANDOFF - JF-CLOSE-027 independent review 103 of JF027-D-12 (D track, 2026-10-23)

- Verdict: REPAIR_REQUIRED. D-12 at Mobile d12 6ff3f10c re-measured equal on the reviewer's r103-* stack (D-12 rows 48/48, matrix 52/52, unit 17/17, suite 978/978, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, pre/post 16/16, export and frozen install ok); three P2 block phase B: the organizer's 'no limit' capacity stored and shown as 20 (R103-1), the draft losing its Katılım choice (R103-2), the Manager's pre-D-12 publish screen (R103-3); P3 x4, P4 x5 D-12 -> REPAIR_REQUIRED.
- R103-1 (proposed P2): Organizer 'no limit' capacity stored as 20 (events.capacity NOT NULL DEFAULT 20, a legacy column no function reads) and shown again as '20 kişi' on reopen; no capacity enforced server-side
- R103-2 (proposed P2): A saved draft loses its Katılım choice (organizer Biletli / Rezervasyonlu reopen as Serbest giriş; personal invitees / list not kept); no module stored
- R103-3 (proposed P2): Second, pre-D-12 publish path: an Event Manager's 'Yayınla' opens /(tabs)/publish/[id], which re-captures PosterSurface and overwrites poster_snapshot_url via publish v3 (no video-first, emoji)
- R103-4 (proposed P3): UNAVAILABLE strip uses offline wording + wifi-off icon ('Bağlantı yok') instead of D-EC 'Sunucuya ulaşılamıyor', and claims the draft is saved when the save failed
- R103-5 (proposed P3): D-EC 3 organizer: Bilet fiyatı and Koltuk düzeni select not built (OQ-D12-14)
- R103-6 (proposed P3): Fotoğraflar tab MemoryWall 17 relic pill + QR tile layers (fix at D-12-R1 if <= 30 lines); 13 '· n kişi' -> P67-R1 / post-launch per Owner
- R103-12 (proposed P3): Üyeler / Ekip screens off the D-0 tokens: always dark, old violet accent, 4.17 / 3.25 contrast, '?' glyph, Ekip empty state titled 'Üyeler'; not in D12-CONTRAST
- R103-7 (proposed P4): DOB serialised via toISOString (UTC, one day early in UTC+ at night); P67 server age rule codes have no Mobile copy (cf. R101-12)
- R103-8 (proposed P4): Cold deep link to a draft hydrates before persona / Host access resolve (blank on web; false 'draft denied' on device); in-app entry fine
- R103-9 (proposed P4): Seated Event with layout pending: bar 'Bilet al' while the module says 'henüz satın alınamaz' (pre-existing at e889147e)
- R103-10 (proposed P4): poster_video_path form (stream:event:<id>) vs attach stream:<uid> not stated in the record; coverless size measured from the stand-in
- R103-11 (proposed P4): TR dotless-I uppercase (pre-existing); 6ed3da7e mojibake fixed at P67; two ungated console logs
- Open questions: OQ-R103-1: D-12 rows not run on P67 c3b5fff3 (fallback); run on a V4 #203 Mobile world or in S-DE-D | OQ-R103-2: D-EC capacity as an enforced limit or removed (Platform / Owner) | OQ-R103-3: retire app/(tabs)/publish/[id].tsx or route a Manager publish through D-EC step 4 (Owner)
- Next on the D-12 node: D-12-R1: repair of JF027-D-12 at Mobile d12 6ff3f10c (review 103 REPAIR_REQUIRED: D-12 at Mobile d12 6ff3f10c re-measured equal on the reviewer's r103-* stack (D-12 rows 48/48, matrix 52/52, unit 17/17, suite 978/978, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, pre/post 16/16, export and frozen install ok); three P2 block phase B: the organizer's 'no limit' capacity stored and shown as 20 (R103-1), the draft losing its Katılım choice (R103-2), the Manager's pre-D-12 publish screen (R103-3); P3 x4, P4 x5; repair items R103-1, R103-2, R103-3; the P3 items fix-or-carry as rated by the Owner) before the S-DE-C phase-B TestFlight build. PRODUCTION NOT_APPLIED for migrations 121-203.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review103-20261023/INDEPENDENT_REVIEW_103.md (SHA-256 52D3BBD88AEDAA6FBC25D74F8BA0A22FA8F622B2F41A7CE4BB8654192FD106FA); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review103-20261023.

# HANDOFF - JF-CLOSE-027 independent review 104 of JF027-P67-R1 (AE track, 2026-10-23)

- Verdict: REPAIR_REQUIRED. Repair holds (R101-1..12 closed; 73/73 steps; train 159/159; 028E 108/5/3 -> 114/0/2; PC-OPS-6 live ok:true, DD-1 equivalence 11/11; pins 4/4) but two P2 in the new gate boxes: R104-1 box counts miss new classes (plants 18/25), R104-2 G4-c mechanism / PC-POST-1 missing. P67-MERGE -> REPAIR_REQUIRED.
- R104-1 (proposed P2): Gate boxes 2.4 / 2.10 / 2.13 count only some of their gate's classes: a new class reads CONTINUE where D-GATE-DECISIONS-1 says STOP (plants 18/25; all 7 misses new classes, incl. gate 2's own O2-paid Owner rule)
- R104-2 (proposed P2): G4-c: no job or scheduler processes the 35 expired pending orders at this head (count 35 after 7 min with all jobs active; payments-reconcile unscheduled, ledger gate open); PC-POST-1 of D-OQ-P67-BATCH-1 item 5 absent
- R104-3 (proposed P3): Payment environment text (0.4, 6.7, smoke 5, 022S PC-OPS-7) predates D-OQ-P67-BATCH-1 item 7 (live via P8-LIVE, else paid ticketing off): carry to P8-LIVE
- R104-4 (proposed P4): Gate 2 at verdict step 2.8 prints 14 ERROR lines the text does not announce
- R104-5 (proposed P4): Header: the RETIRE_CALLERS_GREP parenthetical appears twice
- R104-6 (proposed P4): The seeded Ops identity b69dec43 is also the owner of gate 3's unreconciled chain
- Open questions: OQ-R104-1: gates 2/3/4 class definition for the boxes (pinned reference output vs Owner-named list) | OQ-R104-2: G4-c mechanism (schedule payments-reconcile / one-time expiry / accept) and PC-POST-1 placement | OQ-R104-3: seeded Ops identity b69dec43 = G3 chain owner; rule together with OQ-P67-R1-3 and G3
- Next on the P67-MERGE node: P67-R2: repair of JF027-P67-R1 at Platform p67 59236d01 (review 104 REPAIR_REQUIRED: Repair holds (R101-1..12 closed; 73/73 steps; train 159/159; 028E 108/5/3 -> 114/0/2; PC-OPS-6 live ok:true, DD-1 equivalence 11/11; pins 4/4) but two P2 in the new gate boxes: R104-1 box counts miss new classes (plants 18/25), R104-2 G4-c mechanism / PC-POST-1 missing.); the Owner rates R104-1..6 and records the P67 pending-record rulings (D-R101-RATINGS, D-GATE-DECISIONS-1, D-OQ-P67-BATCH-1, the OQ-P67-R1 answers). PRODUCTION NOT_APPLIED for migrations 121-203.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review104-20261023/INDEPENDENT_REVIEW_104.md (SHA-256 ADCF08EAEF22981F6BDB26C4A2C289CCB1ADC6FA4BBDE4790E2CCBF8C384457D); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review104-20261023.

# HANDOFF - JF-CLOSE-027 D-12-R1 repaired (D track, Mobile, 2026-10-23)

- Mobile d12 f3c7cd63 = 6ff3f10c + 6 commits (0 sub-agents; not pushed): D12R1-CAPACITY 42583b7f7e2e2badd77f15341ca234579383a951, D12R1-DRAFT-KATILIM c3f8b0451fa5d80ed30cf829e8f23f57ea18cbb3, D12R1-ONE-PUBLISH 98e6a7a30cbb21da6785777e1bc0b0ad370d2370, D12R1-P3 d5c760a60f0270002951aaac983a4569f5643047, D12R1-P4 a8c60ace54479b69c3fb5756e6ecbe4ab6b9c003, D12R1-DOC f3c7cd63d94f5cb2d1609398e73de6a6417c8828.
- R103-1 capacity sentinel 0 = Sınırsız (invitation_config.participation), personal 1-30; R103-2 the draft keeps every Katılım choice; R103-3 one publish path (old screen deleted, stored cover kept, Manager publish-only); P3 x4 and P4 x2 fixed; R103-9..11 notes.
- Proof on p6-platform 6ed3da7e (d12-* stack): D-12-R1 rows 25/25 (capacity 4/4, draft 8/8, publish 5/5, wording 2/2, fields 2/2, deep link 1/1, birthdate 1/1, contrast 2/2); D-12 rows 48/48; matrix 52/52 (ui_d10 103/103); unit D-12-R1 5/5, D-12 17/17, D-10 7/7, D-8 54/54, D-2 42/42, S-FEED 38/38, LANG 23/23; suite worktree 983/983; archives HEAD 971/983 = base 966/978 failset (same 12); behaviour 22/24 (B2 x2 declared) + 10/10 on d8r1tp / d8r1t0 (= D-12); d12tw 8/12 + 4/5 information; e2e 10/10 x2; narrow D-12 24/24, D-8 8/8, closed-sale 10/10; export EXIT 0 (archive + clean clone); frozen install exit 0; contrast min 4.82 (incl. Üyeler / Ekip; CT1 / CT2 5.58 light, 8.19 dark); fails-before unit 3/3; rendered capacity 1/4 on 6ff3f10c, draft 0/8 on 42583b7, publish 1/5 on c3f8b04 (M0 weak, DEV-D12R1-20).
- 21 declared deviations; OQ-D12-R1-1..9; OWNER_QUEUE_D12.md 14 rows (S-DE-C rulings session).
- D-12 node +d-12-r1 REPAIRED · awaiting review 105, node pointer REVIEW-105; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-12-r1-20261023/TASK_RECORD_JF027_D12_R1.md (SHA-256 7CE41DD2C139859E16941D29D4A4FFA7E568985B7EA675FBB5627AC6F6CCA290). PRODUCTION NOT_APPLIED for migrations 121-203.

# HANDOFF - JF-CLOSE-027 JF027-P67-R2 repaired (AE track, 2026-10-23)

- Platform p67 c329d852 = 59236d01 + P67R2-RUNBOOK-BOXES / -RUNBOOK-G4C-PCPOST1 / -RUNBOOK-TEXT / P67R2-DOC (0 sub-agents): the runbook text repair of review 104 (R104-1..6).
- R104-1 boxes parse the complete gate output (D-GATE-DECISIONS-1a, gate_box parser, 5/5 box commands, plants 30/30); R104-2 G4-c -> P8-LIVE schedule, PC-POST-1 (section 4b), precondition Packet C head = P8-LIVE head (0.7); R104-3 live via P8-LIVE else paid ticketing off; R104-4 ERROR lines announced; R104-5 header; R104-6 b69dec43 note.
- Dry run of PACKET_C_RUNBOOK.md sections 2 + 4b on a fresh Baseline V4: sections 2 + 4b on fresh V4 from export 90e15454: train 8:14, 161/161 exit 0, 0 warnings, 5 boxes BOX CONTINUE, PC-POST-1 5 statements run 2.7 s (not met at this head, no P8-LIVE); diff = runbook files + plant script only, supabase/ 0 lines, 028E hash unchanged, gate pins 4/4.
- 8 declared deviations; OQ-P67-R2-1..6; OQ-R104-1..3 answered in the record; OQ-P67-R1-3 / -7 Owner-pending · P67-ACCEPT; D-R104-RATINGS / D-GATE-DECISIONS-1a / D-RUNBOOK-VERIFY-1 pending record at P67-ACCEPT.
- P67-MERGE -> REPAIRED (runbook) · awaiting P67-ACCEPT (D-RUNBOOK-VERIFY-1); node pointer P67-ACCEPT; AE pointer unchanged; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p67-r2-20261023/TASK_RECORD_JF027_P67_R2.md (SHA-256 9DBFACC82B03D518EFA1AB5235E95ABD00F4D8A8679DBE30E72C172144D6834F). PRODUCTION NOT_APPLIED for migrations 121–203.

# HANDOFF - JF-CLOSE-027 P67-ACCEPT (AE track, 2026-10-23)

P67-MERGE (+R1, R2) ACCEPTED (Owner) at Platform p67 c329d852 + the doc-only answers commit 5badfa81 (D-P67-OWNER-ACCEPTANCE): the Packet C code head for #45-#203 (the re-pinned train, 202, 203) and PACKET_C_RUNBOOK.md, after the D-RUNBOOK-VERIFY-1 check (plants 30/30, review 104's 7 former misses now STOP, diff 59236d01..c329d852 runbook files + plant script only, 028E E006CBCB unchanged, gate pins 4/4, 0 client callers of the 10 retired names at Mobile f3c7cd63 / Web 5914f490). 21 ids recorded (D-SDE-B2-RATINGS with PC-OPS-2 n/a / PC-OPS-6 / PC-OPS-7, D-MERGE-RULES, D-P6-B-SCOPE, D-R99-P67-FIXES, D-P67-ADD-1, D-STORAGE-BASE-1, D-AGE-16-SERVER, D-R101-RATINGS, D-GATE-DECISIONS-1 / -1a, D-OQ-P67-R1-ANSWERS-1, D-R104-RATINGS, D-RECONCILE-SCHEDULE, D-RUNBOOK-VERIFY-1, D-OQ-P67-BATCH-1 22/22, D-F028D3B-9a, D-G6-MINIMUMS-16). The five Owner's answer lines are filled (G1 accept, G3 accept, G4-a accept, G4-b let expire, G4-c the P8-LIVE schedule; 2.8 / 2.10 the box rule). **What Packet C now needs:** (1) P8-LIVE implemented, reviewed (review 106) and accepted at P8-ACCEPT: its head is the Packet C Platform head and must contain the answers commit 5badfa81 (p8 was branched from c329d852 before it), the 204 reconcile schedule (PC-POST-1), live mode (else paid ticketing off), the D-F028D3B-9a pin, and OWNER_QUEUE_P67B.md's 5 questions ruled; (2) S-DE-D, the staging rehearsal of the P8-LIVE head; (3) S-DE-C phase B (device run, Mobile follow-ups incl. item 20); (4) S-PW-R2 on the Web (items 15-17, 19: `{ p_q }`, the row mapping, the uuid lookup until P8-LIVE, sold-out wiring); (5) the Owner's secrets and accounts at the window: the live Stripe keys and both webhook secrets (PC-OPS-7), the named Ops accounts (OPS_ACCOUNTS.txt, PC-OPS-6), PC-OPS-3 rotation, the vault entries; Mobile / Web G6 minimums move at the S-DE-C rulings session. G6 per D-G6-MINIMUMS-16 (NOT_DONE). P67-MERGE node pointer and AE pointer -> P8-LIVE (node RULED · brief issued). Note for the running P8-LIVE session: this record wrote the ledger after p67-r2 (its after-copies are no longer the live ledger) and created the P8-LIVE node. PRODUCTION NOT_APPLIED for migrations 121–203.

# HANDOFF - JF-CLOSE-027 independent review 105 of JF027-D-12-R1 (D track, 2026-10-23)

- Verdict: REPAIR_REQUIRED. R103-1 4/4, R103-2 8/8, R103-3 entries 3/3 and Manager edit refused, but a Host-chosen cover is not stored with the draft so a Manager publish uses the placeholder (R105-1, P2); P3/P4 items hold; regression equal to the claims (D-12 48/48, matrix 52/52, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, export, frozen, fails-before 3/3) D-12 -> REPAIR_REQUIRED.
- R105-1 (proposed P2): A cover the Host chooses is never stored with the draft; a Manager publish (any entry) publishes the placeholder instead (MG2)
- R105-2 (proposed P3): MemoryWall 17 layers drawn but stacked at bottom-left over the author row and caption (board: pill left, QR right, above the caption)
- R105-3 (proposed P3): Manager Duzenle refusal copy tells a Manager already in organizer mode to switch to organizer mode; publish-only reason not said
- R105-4 (proposed P3): CityWallView openViewer misses wall?.media_count in deps (OQ-D12-R1-8, Owner-rated P3; carry S-DE-C phase B)
- R105-5 (proposed P4): Two inert allow-list literals name the deleted publish screen (OQ-D12-R1-9, Owner-rated P4)
- R105-6 (proposed P4): Host / Manager publish sends p_group_ids [] which deletes share-group links; NULL would keep them (OQ-D12-R1-6)
- R105-7 (proposed P4): Switching Biletli to Rezervasyonlu / Serbest keeps the hidden layout link and price_cents
- R105-8 (proposed P4): events.capacity keeps legacy values (empty 20, cleared 120 stays 120); never rendered; P8-LIVE D-CAPACITY-1b reads the record
- R105-9 (proposed P4): Unreachable-strip text and step-3 layout differ from the D-EC board (same meaning, all fields present)
- R105-10 (proposed P4): Harness notes: D8 chained comparison; Uyeler / Ekip contrast measured on empty-state screens only
- Open questions: OQ-R105-1: where a draft keeps its chosen cover (draft still in poster_snapshot_url vs an event_media cover row); decides what a Manager step 4 reads; the video cover (OQ-SDE-C-11) needs the same answer
- Next on the D-12 node: D-12-R2: repair of JF027-D-12-R1 at Mobile d12 f3c7cd63 (review 105 REPAIR_REQUIRED: R103-1 4/4, R103-2 8/8, R103-3 entries 3/3 and Manager edit refused, but a Host-chosen cover is not stored with the draft so a Manager publish uses the placeholder (R105-1, P2); P3/P4 items hold; regression equal to the claims (D-12 48/48, matrix 52/52, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, export, frozen, fails-before 3/3); repair items R105-1; the P3 items fix-or-carry as rated by the Owner) before the S-DE-C phase-B TestFlight build. PRODUCTION NOT_APPLIED for migrations 121-203.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review105-20261023/INDEPENDENT_REVIEW_105.md (SHA-256 5AB7E662E8277A2212944E93F89CA146613B18C396A3EB3BFBD3611346F80EBC); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review105-20261023.

# HANDOFF - JF-CLOSE-027 D-12-R2 repaired (D track, Mobile, 2026-10-23)

- Mobile d12 3eccd110 = f3c7cd63 + 5 commits (0 sub-agents; not pushed): D12R2-DRAFT-COVER 7e73b052914190f532a1126e07cc13fe43a8da94, D12R2-SHARE-LISTS 3c327ce9ca3dded3e3b620bfd3de7d9db0cca94f, D12R2-P3 100ff434a31a7acfde4769181f57d83a34d95541, D12R2-P4 83872e62b9ae1c7013b94c985520aef183c8c51a, D12R2-DOC 3eccd110098e5a7a47cd864d55fb90a6cbbb5669.
- R105-1 / D-DRAFT-COVER-1: the draft save stores the chosen cover (photo still; video Stream upload at save, upload_pending; offline / failed upload queued with a strip; no cover -> placeholder); a Manager publish and the Host reopen read it, no planted still. R105-8: publish sends NULL, not [], for no share-list ids. P3 x3 and R105-9 fixed; the unavailable strip uses the D-EC board text; the two scanner literals kept (calibration hits, declared).
- Proof on p6-platform 6ed3da7e (d12-* stack): new rows 13/13 (cover 7/7, share lists 2/2, layers 1/1, Manager copy 1/1, counter 1/1, field clearing 1/1); D-12-R1 rows 25/25 (M3 / M4 rewritten, no planted still); D-12 rows 48/48; matrix 52/52 (ui_d10 103/103, rerun after a NOT_COUNTED attempt, DEV-D12R2-9); unit D-12-R2 4/4, D-12-R1 5/5, D-12 17/17, D-10 7/7, D-8 54/54, D-2 42/42, S-FEED 38/38, LANG 23/23; suite worktree 987/987; archives HEAD 975/987 = base 971/983 failset (same 12); behaviour 22/24 (B2 x2 declared) + 10/10 on d8r1tp / d8r1t0 (= D-12-R1); d12tw 8/12 + 4/5 information; e2e 10/10 x2; narrow D-12 24/24, D-8 8/8, closed-sale 10/10; export EXIT 0 (archive + clean clone); frozen install exit 0; contrast min 4.82 (new strips 5.43); fails-before R105-1 cover rows 0/7 + R1 M4 FAIL on f3c7cd63; R105-8 S1 FAIL on 7e73b05.
- 18 declared deviations; OQ-D12-R2-1..10; Owner-pending (D-12 acceptance): OQ-R105-1, OQ-D12-R1-2, OQ-D12-R1-7.
- D-12 node +d-12-r2 REPAIRED · awaiting review 107, node pointer REVIEW-107; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-12-r2-20261023/TASK_RECORD_JF027_D12_R2.md (SHA-256 943B4BA68AF025B700C8434669381105637D3A2B3C823F9334D866A6C4AB48B0). PRODUCTION NOT_APPLIED for migrations 121-203.

# HANDOFF - JF-CLOSE-027 JF027-P8-LIVE implemented (AE track, 2026-10-23)

- Platform p8 163fddd9 = p67 5badfa81 + 12 commits (P8-LIVE-ENV, -204-SCHEDULE, -FEE-REFUND, -FEE-OPS-RPC, -PAID-SWITCH, -FEED-PRICE, -SEARCH-ID, -CAPACITY, -PINS, -RUNBOOK, -PLANTS-188, -DOC; 0 sub-agents; no live key used).
- Migration 204 20270221120000 (LF 093863DA...): live mode in the database, paid-ticketing switch, fee on the attempt + refund read, ops_set_platform_fee_bps_v1 / ops_set_paid_ticketing_v1, feed price without sold-out, search by uuid, capacity nullable + personal join limit, pg_cron payments_reconcile_15m (vault joinfolk_payments_reconcile_secret; expiry first step; created paused).
- Proof: V4 as postgres: full #45-#204 160/160, 0 stops, 0 warnings, 17:21; re-run 160/160, 0 refusals; drift #87 JF010_AUTHORITY_PREIMAGE_DRIFT / #164 JF028D3BE_PREIMAGE_DRIFT caught, catalogue unchanged, continuation 160/0/0; 028E at 204 121 PASS / 0 FAIL / 2 MANUAL / 1 INFO after the local operator steps (before: 112 / 8 FAIL (3 vault + 5 cron) / 3 MANUAL); plants 612: 598 caught, 0 missed, 8 n/a, 0 errors, 6 silence controls; [p8-204] 28 + 1 silent; 0 regressions 203 -> 204; p8_live_v1 22/22 (J8 4, L8 3, O8 3, F8 2, T8 3, P8 2, S8 1, C8 4); functions frozen 81/81 (deno.lock unchanged; incl. env matrix 6/6); all 286 / 2 failed (the 2 pre-existing, as P67); contracts 1415 / 1407 / 3 (the 3 pre-existing).
- Reconcile-scheduler gate (JF-CLOSE-015 blockers[1] / production_gates[1]) closed in code; production proof PC-POST-1 (b). 15 declared deviations; OQ-P8-1..8; OQ-P67-R1-3/-7, OQ-P67-R2-1/-2/-5 Owner-pending.
- P8-LIVE -> IMPLEMENTED · awaiting review 106; node pointer REVIEW-106; AE pointer unchanged; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p8-live-20261023/TASK_RECORD_JF027_P8_LIVE.md (SHA-256 929CD9EF0DF98C0DF408F0A07B2EB997B6B27AEE3C44D63CCE8EC53F3A530055). PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 independent review 107 of JF027-D-12-R2 (D track, 2026-10-23)

- Verdict: REPAIR_REQUIRED. R105-1 cover rows 7/7 with no planted still (Manager publish 3/3, video upload_pending, placeholder 22 KB, fails-before 0/7 reproduced), R105-6 links intact and never an empty list, P3/P4 hold, regression equal to the claims (D-12 48/48, matrix 52/52, R1 25/25, new 13/13, suite 987/987 + same 12 archive exclusions, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, export, frozen, contrast min 5.43); but D-EC requires a locally persisted draft and the app keeps none, so an app restart after an offline save loses the draft and cover while the strip says 'Taslagin cihazinda sakli' (R107-1, P2), and FC1 rests on an undeclared SQL-planted venue layout (R107-2, P2 by the Owner's plant rule) D-12 -> REPAIR_REQUIRED.
- R107-1 (proposed P2): A draft saved offline is kept nowhere on the device; an app restart before the next online save loses the draft and its cover (CV7), while D-EC 6e says drafts persist locally and the strip now reads 'Taslagin cihazinda sakli'
- R107-2 (proposed P2): FC1 'fields cleared yes' rests on an SQL-planted venue layout (harness H-R1-3) that the D-12-R2 record lists as 'planted precondition: none' and the bridge does not mark (accepted kind, undeclared)
- R107-3 (proposed P4): Wall-counter rows (CN1, CN2, CN3) pass on f3c7cd63 too; the R105-4 fix rests on the code change and ESLint -1
- R107-4 (proposed P4): MemoryWall 17: the app follows the board source geometry; the board preview PNG draws the layers over the author row; pill and QR bottoms 9 px apart
- R107-5 (proposed P4): Superseded / placeholder stills stay in the posters bucket (DEV-D12R2-8, OQ-D12-R2-5)
- R107-6 (proposed P4): Harness notes: stale ui_d12r1_rows.part.mjs keeps the retired SQL still; S1 / C3 record but do not assert payload / cover time; brief's personal-list fails-before does not hold (Host / Manager path only)
- Open questions: OQ-R107-1: for R107-1, a local draft store (repair a) or rule D-EC 6e 'drafts persist locally (existing)' descriptive and change the strip copy (repair b; then P3 carry) | OQ-R107-2: for R107-2, an undeclared plant of an accepted kind (venue layout, Dashboard-made): P2 as the brief's rule reads, or P4
- Next on the D-12 node: D-12-R3: repair of JF027-D-12-R2 at Mobile d12 3eccd110 (review 107 REPAIR_REQUIRED: R105-1 cover rows 7/7 with no planted still (Manager publish 3/3, video upload_pending, placeholder 22 KB, fails-before 0/7 reproduced), R105-6 links intact and never an empty list, P3/P4 hold, regression equal to the claims (D-12 48/48, matrix 52/52, R1 25/25, new 13/13, suite 987/987 + same 12 archive exclusions, behaviour 22/24 + 10/10, e2e 10/10 x2, narrow 24/24, export, frozen, contrast min 5.43); but D-EC requires a locally persisted draft and the app keeps none, so an app restart after an offline save loses the draft and cover while the strip says 'Taslagin cihazinda sakli' (R107-1, P2), and FC1 rests on an undeclared SQL-planted venue layout (R107-2, P2 by the Owner's plant rule); repair items R107-1, R107-2; the P3 items fix-or-carry as rated by the Owner) before the S-DE-C phase-B TestFlight build. PRODUCTION NOT_APPLIED for migrations 121-204.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review107-20261023/INDEPENDENT_REVIEW_107.md (SHA-256 6F8946473BC3F5B9A0AB8E68D50D360D9C24AC07B6DD4098992A5F26A53AD787); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review107-20261023.

# HANDOFF - JF-CLOSE-027 independent review 106 of JF027-P8-LIVE (AE track, 2026-10-23)

- Verdict: PASS. P8-LIVE holds at 163fddd9 (5badfa81 + 12): env matrix 6/6, chain 160/160 0 stops 0 warnings, re-run 0 refusals, drift x2 caught, 028E 121/0/2/1, plants 612 (598/0/8/0), lock 9/9, behaviour 0 regressions + 22/22, functions 81/81 (+2 = P67's), contracts 3 pre-existing, timing in budget; 35 -> 0 / 4 holds reproduced; no P1/P2. P3: R106-1 feed price shown with paid ticketing off (D-P8-ADD-1a), R106-2 refusal code PAID_TICKETING_OFF vs PAID_TICKETING_DISABLED, R106-3 tick expiry rolled back when the dispatch fails (vault entry missing). P8-LIVE -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R106-1 (proposed P3): Paid ticketing off: the price line is still shown (get_event_public_state_v1 and _event_feed_price_v1, joined by every feed reader); sold_out unchanged; D-P8-ADD-1a gap (OQ-P8-5); fix before Packet C if the switch is off at launch
- R106-2 (proposed P3): Paid ticketing off: checkout refuses (409) but with PAID_TICKETING_OFF, not the ruled PAID_TICKETING_DISABLED (D-P8-ADD-1a made after the implementation)
- R106-3 (proposed P3): payments_reconcile_tick_v1: the expiry step is rolled back when invoke_payments_reconcile_v1 raises (vault entry missing / duplicate): 35 before, 35 after; mitigated by the 1.5 / 3.6 vault checks; touches the launch state
- R106-4 (proposed P4): Record names the pre-operator 028E row cron:payments_reconcile_15m FAIL only as one of '5 cron rows - the operator objects'; its cause (job created paused, active=false; 3.6 unpauses) is not tied to the row
- R106-5 (proposed P4): G4C_ONE_TICK.txt (source of the runbook's 35 -> 0): producing command not kept in the P8 scripts; the file ends with its own ERROR (created_at); the number reproduced independently
- R106-6 (proposed P4): events.capacity = 0 cannot be stored (events_capacity_check 1..500 kept); D-CAPACITY-1b's '0 = unlimited' exists only as NULL
- Open questions: OQ-R106-1: refusal code - rename to PAID_TICKETING_DISABLED everywhere, or rule PAID_TICKETING_OFF (R106-2) | OQ-R106-2: tick expiry independent of the dispatch (wrap the invoke, WARNING) or carry with the 1.5 / 3.6 vault checks as the control (R106-3) | OQ-R106-3: keep events_capacity_check 1..500 (unlimited = NULL only) or allow 0 per D-CAPACITY-1b (R106-6)
- Next on the P8-LIVE node: P8-ACCEPT: Owner acceptance of JF027-P8-LIVE at Platform p8 163fddd9 (review 106 PASS: P8-LIVE holds at 163fddd9 (5badfa81 + 12): env matrix 6/6, chain 160/160 0 stops 0 warnings, re-run 0 refusals, drift x2 caught, 028E 121/0/2/1, plants 612 (598/0/8/0), lock 9/9, behaviour 0 regressions + 22/22, functions 81/81 (+2 = P67's), contracts 3 pre-existing, timing in budget; 35 -> 0 / 4 holds reproduced; no P1/P2. P3: R106-1 feed price shown with paid ticketing off (D-P8-ADD-1a), R106-2 refusal code PAID_TICKETING_OFF vs PAID_TICKETING_DISABLED, R106-3 tick expiry rolled back when the dispatch fails (vault entry missing).); the Owner rates R106-1..6, records the P8 pending-record rulings (D-LIVE-1, D-RECONCILE-SCHEDULE-1, D-FEE-REFUND-1, D-FEE-OPS-1, D-FEED-PRICE-3, D-SEARCH-ID-1, D-CAPACITY-1b, D-P8-ADD-1, D-P8-ADD-1a) and the OQ-P8 answers, and decides the P3 fix-or-carry (R106-1, R106-2, R106-3; R106-1 / R106-2 before Packet C if paid ticketing is off at launch; R106-3 touches the launch state). PRODUCTION NOT_APPLIED for migrations 121-204.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review106-20261023/INDEPENDENT_REVIEW_106.md (SHA-256 0875655D04812660C8992042687774E6B36622A7D5A75EFC27164B0AC7A9364E); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review106-20261023.

# HANDOFF - JF-CLOSE-027 S-PW-R2 implemented (D track, Web, 2026-10-23)

- Web spw d32e64f7 = 5914f490 + 9 commits (0 sub-agents; not pushed) on the spw-* stack at Platform p8 163fddd9 (204; worlds rebuilt on the V4 chain).
- Delivered: legal citations (§ 5 DDG / § 25 TDDDG) + 10 placeholders + processors + § 312g notice; /account/delete (signed in / out); DSA identity block gate (fields need P9); Ops Platform ayarları (fee, switch, audit detail fallback); P67 user search; sold_out / price mirrored; capacity NULL; local-date age; shared event-type list; no third-party origin.
- Proof: tsc 0/0; node 669; vitest 996+11; web 130+1; builds yes (Yakında); flows A-I 9/9, prior 9/10 + rerun 10/10, S-PW 10/10, R2 8/8; contrast min 4.69; Lighthouse 18x100; npm ci yes.
- OQ-SPW-R2-1..11 (needs P9: 3); 15 declared deviations. Next for S-PW: REVIEW-109. Track / global pointers unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pw-r2-20261023/TASK_RECORD_JF027_SPW_R2.md (SHA-256 FA87E12B2B9336B181D3C91A7C59A8CD7EBD9C6808F5710FD1F9892EAA33F211). PRODUCTION NOT_APPLIED for migrations 121-204.

# HANDOFF - JF-CLOSE-027 independent review 109 of JF027-S-PW-R2 (D track, 2026-10-24)

- Verdict: PASS. P1 0 · P2 0 · P3 4 · P4 4 (R109-1..8); every ruled S-PW-R2 item delivered and reproduced on the reviewer's own r109-* world (V4 #201 + 202..204 of 163fddd9) and clean clone; the four FLOW-FIXES defects fail before the fix (c364f071) and pass at HEAD; P3: the sign-up age refusal shown as 'server did not respond' at the local-date boundary, the seat-plan sold-out price not mirrored, one dark-mode contrast regression, pre-existing contrast debt on dashboard pages S-PW -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R109-1 (proposed P3): At the local-date age boundary the Web admits the visitor, the server (UTC date) refuses with AGE_BELOW_MINIMUM 500, and the sign-up page says 'Sunucu yanit vermedi' (SignupPage.tsx:94)
- R109-2 (proposed P3): Seat plan full with a product left: 204 answers sold_out true with a price; the Web shows 'Tukendi' without it (publicSaleState.ts:73, EventSharePage.tsx:274); the record's premise 'fully sold out = price null' is incomplete (OQ-SPW-R2-5)
- R109-3 (proposed P3): FLOW-FIXES' eyebrow colour change on the Event definition panel drops dark-mode contrast from 4.17 to 1.88 (EventDefinitionPanel.css; the panel stays white in dark mode)
- R109-4 (proposed P3): 'No dashboard page below 4.5' holds for primary buttons (5.58) only: 66 pre-existing text failures remain (raw --accent buttons 3.62, chips 3.21/3.8, dark legacy panels 1.11); carry
- R109-5 (proposed P4): The Ops settings unknown line reads 'okunamiyor ... kaynak yok' (not 'bilinmiyor') and prints the launch default beside it
- R109-6 (proposed P4): The signed-out deletion page does not say which data is deleted or kept; the privacy page that would is gated 'Yakinda'
- R109-7 (proposed P4): Harness: the prior battery's R87-1 row uses the local date while the app uses UTC days, so it fails 00:00-02:00 CEST
- R109-8 (proposed P4): The brief's 'ESLint errors unchanged' does not apply: no ESLint in the repo; the repo's scanners and sweep used instead
- Open questions: OQ-R109-1 (R109-1): map AGE_BELOW_MINIMUM / BIRTHDATE_* on sign-up to the age message (Web); should the server trigger use the visitor's local date (P9)? | OQ-R109-2 (R109-2): seat-plan sold-out with a server price: show it ('sold-out keeps the price') or not? (answers OQ-SPW-R2-5) | OQ-R109-3 (R109-4): is the contrast condition 'primary buttons >= 4.5' (met) or 'every text on every dashboard page' (66 pre-existing failures)? | OQ-R109-4 (R109-6): before the Play submission, privacy text final or the data / retention line on the signed-out deletion page
- Next on the S-PW node: S-PW-ACCEPT: Owner acceptance of JF027-S-PW at Web spw d32e64f7 (review 109 PASS: P1 0 · P2 0 · P3 4 · P4 4 (R109-1..8); every ruled S-PW-R2 item delivered and reproduced on the reviewer's own r109-* world (V4 #201 + 202..204 of 163fddd9) and clean clone; the four FLOW-FIXES defects fail before the fix (c364f071) and pass at HEAD; P3: the sign-up age refusal shown as 'server did not respond' at the local-date boundary, the seat-plan sold-out price not mirrored, one dark-mode contrast regression, pre-existing contrast debt on dashboard pages), folded into the next records session; Web minimum -> d32e64f7; the Owner rates R109-1..8, records D-R102-RATINGS / D-SPW-R2-SCOPE (and the pending D-DESIGN-D11 / D-SPW-SCOPE / D-LEGAL-DRAFT-1 / D-R100-RATINGS / D-LEGAL-GATE-1 / D-LEGAL-CITATIONS-1 / D-EVENT-TYPES-1) and answers OQ-R109 / OQ-SPW-R2; the needs-P9 items (OQ-SPW-R2-1 / -2 / -3 / -7 / -11) go to P9 / P8-R1. PRODUCTION NOT_APPLIED for migrations 121-204.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review109-20261024/INDEPENDENT_REVIEW_109.md (SHA-256 72407C095162151AD87F5546EDCAAA1C0B4E0AF8E5D3C283200602ED5DF4C4AC); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review109-20261024.

# HANDOFF - JF-CLOSE-027 JF027-P8-R1 repaired (AE track, 2026-10-24)

- Platform p8 c14254f6 = 163fddd9 + 5 commits (P8R1-FEED-PRICE-SWITCH (+A1), -EXPIRY-INDEPENDENT, -OPS-AUDIT-DETAIL (+A2), -PINS-RUNBOOK, -DOC; 0 sub-agents; no live key used).
- 204 amended (LF 093863DA -> DEBD1019): feed price free-only while paid ticketing is off (R106-1) and a sold-out product keeps its price (addendum 1 A1); the expiry its own job payments_expire_orders_15m (R106-3); ops_audit_log_v1 detail (OQ-P8-2); item10_cleanup_host_assets_v1 scoped to the account's own references (A2). PAID_TICKETING_OFF pinned (R106-2); scripts/pc_clear_test_bindings.sql (OQ-P8-3).
- Proof: V4 as postgres at 5d2e8b9f: full #45-#204 160/160, 0 stops, 0 warnings, 25:16; re-run 160/160, 0 refusals; drift #87 / #164 caught, catalogue unchanged, continuation 160/0/0; 028E at 204 122 PASS / 0 FAIL / 2 MANUAL / 1 INFO after the local operator steps (before: 112 / 9 FAIL (3 vault + 6 cron, active=false) / 3 MANUAL); plants 617: 603 caught, 0 missed, 8 n/a, 0 errors, 6 silence controls; [p8-204] 33 + 1 silent; runbook gate-box plants 30/30; 0 regressions 203 -> 204 (battery identical to P8-LIVE but p8_live_v1); p8_live_v1 33/33 (FS8 4, XI8 3, AD8 1, DL8 3, A1 P8 rows 2 changed); clear-bindings dry run 1/1; R106-3 real cron: vault removed: payments_expire_orders_15m succeeded, payments_reconcile_15m failed (Missing or duplicate Vault secret), 35 -> 0; restored -> dispatched; contracts 1417 / 1409 / 3 (the 3 pre-existing).
- 14 declared deviations; OQ-P8-R1-1..7 (OQ-P8-R1-1: the Mobile client omits events.capacity for unlimited instead of NULL); OQ-P67-R1-3/-7, OQ-P67-R2-1/-2/-5 Owner-pending.
- P8-LIVE -> REPAIRED · awaiting review 108; node pointer REVIEW-108; AE pointer unchanged; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p8-r1-20261023/TASK_RECORD_JF027_P8_R1.md (SHA-256 0DC1227491DA19EECB292065437F941E2384CD34F8B7B9ECB3B76DC58D269490). PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 independent review 108 of JF027-P8-R1 (AE track, 2026-10-24)

- Verdict: PASS. P1 0, P2 0, P3 0, P4 5 (R108-1..5); every repair item of review 106 and both addendum items verified on own V4 rows with fails-before on P8-LIVE's #204; chains / 028E / full plant set / lock / behaviour / functions / contracts as claimed; the T185 timing flake was not reproduced on v203 in 18 runs (R108-1, P4) P8-LIVE -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R108-1 (proposed P4): T185 timing flake not reproduced on v203 (OQ-P8-R1-6 condition unmet); the record's '204 does not touch those paths' is inaccurate (204 replaces _event_publish_readiness_v2)
- R108-2 (proposed P4): Stale text: 028E 'state:204 P8 feed price...' description still says '0 / NULL unlimited'; apply_022s mode 204 comment still says 'the feed price without sold-out products'
- R108-3 (proposed P4): Suite row J8_run_queues_payments_reconcile_with_the_vault_secret... is state-dependent: fails on a #204 state after the local operator steps (vault entry already present with another value)
- R108-4 (proposed P4): Ledger: P8-R1 left the implemented key p8_live_implemented_20261023_p8_live at review 106's VERIFIED / P8-ACCEPT while the node reads REPAIRED / REVIEW-108
- R108-5 (proposed P4): Runbook 3.3b OWNER DECIDES box is free text, not a gate_box box (no Box command); the parser and the 30 plants are unaffected
- Open questions: OQ-R108-1 (R108-1): accept the T185_readiness_exponent_plan budget miss (1/18 on v204, 0/18 on v203 here; P8-R1 saw misses on v203) as machine noise, or have P9 measure the readiness path of 204 against its 150 ms budget on a quiet machine?
- Next on the P8-LIVE node: P8-ACCEPT: Owner acceptance of JF027-P8-LIVE as repaired by JF027-P8-R1 + Owner addendum 1 at Platform p8 c14254f6 (review 108 PASS: P1 0, P2 0, P3 0, P4 5 (R108-1..5); every repair item of review 106 and both addendum items verified on own V4 rows with fails-before on P8-LIVE's #204; chains / 028E / full plant set / lock / behaviour / functions / contracts as claimed; the T185 timing flake was not reproduced on v203 in 18 runs (R108-1, P4)); the Owner rates R106-1..6 and R108-1..5, records the pending-record rulings (D-LIVE-1, D-RECONCILE-SCHEDULE-1, D-FEE-REFUND-1, D-FEE-OPS-1, D-FEED-PRICE-3 as clarified by addendum 1 A1, D-SEARCH-ID-1, D-CAPACITY-1b, D-P8-ADD-1, D-P8-ADD-1a with PAID_TICKETING_OFF, D-R106-RATINGS, D-OQ-P8-BATCH-1, addendum 1 A1 / A2) and answers OQ-P8-R1-2 / -4 / -5 and OQ-R108-1. PRODUCTION NOT_APPLIED for migrations 121-204.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review108-20261024/INDEPENDENT_REVIEW_108.md (SHA-256 2DE9E11E2DA690276339B9D028D123A27BE70B90FC804AEB2E2561055B712E4D); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review108-20261024.

# HANDOFF - JF-CLOSE-027 RECORDS-1 (AE track, 2026-10-24)

Owner acceptances recorded: P8-LIVE (+R1, addendum 1 A1 / A2) ACCEPTED at Platform p8 c14254f6 = the Packet C Platform head (#45-#204, 204 SHA-256 DEBD1019, runbook incl. 3.3b OWNER DECIDES, 028E state:204; D-P8-OWNER-ACCEPTANCE); S-PW (+R1, R2) ACCEPTED at Web spw d32e64f7 (D-SPW-OWNER-ACCEPTANCE); Mobile minimum 7238b028 -> 5d781858 (D-10-OWNER-ACCEPTANCE, D-8-R4 folded); the D-12 chain (3eccd110) stays REPAIRED · awaiting D-13 (pointer D-13; build 34 may be cut from it for the internal TestFlight only); G6 per D-G6-MINIMUMS-17 (NOT_DONE). 75 ids recorded; already recorded: D-VIEWER-1; not recorded: D-REVENUE-MODEL-1 (file missing). **What remains before Packet C:** (1) S-DE-D: the staging rehearsal of p8 c14254f6 (functions, 202-204, vault, the 204 jobs) and build 34 + device run 2 (its first run stopped at the input check: missing JOINFOLK_PAYMENT_RETURN_BASE_URL_STAGING and secret-name aliases, OQ-SDE-D-1); (2) P9 + review (before the store build, D-P9-TIMING-1 = B: city-wall activation, event types / age / affinity columns, discover search RPC, share author / persona + DSA fields, personal self-claim, the 204 readiness timing row, the Owner-pending P9 rows); (3) D-13 + review (design v1.3, the local draft store R107-1, the OWNER_QUEUE_D12 pending rows); (4) build 35 from the accepted D-13 head + device run; (5) STORE-READY (D-STORE-READY-1 rows B2-1..9, D-REVIEW-ACCOUNT-1); (6) S-PW-R3 + review (R109-1..4, the deletion page data line, 66 old contrast failures, D-WEB-PROFILE-1 after P9, OWNER_QUEUE_SPW pending rows); (7) the Owner's secrets and accounts (live Stripe keys + both webhook secrets PC-OPS-7, named Ops accounts PC-OPS-6, the review account, Stripe activation) and the lawyer review of the legal drafts. Target Packet C ~3-4 Nov. AE pointer -> S-DE-D, D pointer -> D-13. PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 S-DE-D: staging at the Packet C Platform head (S track, 2026-10-24)

- Staging is at #204 (head 20270221120000) with the 13 functions from p8 c14254f6: payment env test with both webhook secrets, paid ticketing on, fee 0, the P8 jobs payments_reconcile_15m / payments_expire_orders_15m and the runbook 3.5 jobs active. 202-204 took 00:17.
- Paid path on staging: order paid by the Connect webhook; the switch off hides the price and refuses checkout PAID_TICKETING_OFF. The planted pending order expired on the cron tick. Token lifetime 3600 confirmed on an issued token.
- 028E at 204 on staging: 121 PASS, 1 FAIL ruled PASS for staging (push delivery off by design, D-SDE-D-PUSH-1; a real gate on production), 2 MANUAL. Push on staging waits for P9 PUSH-STAGING-1.
- Ops identities on staging have no flag / MFA (S-OPS-2). The return base is still http://localhost:5173 (phase B checks the paid return on a device).
- Node S-DE-D -> DONE · staging at 204 / functions c14254f6, pointer S-DE-C-B; S pointer -> S-DE-C-B. Build 34 from 3eccd110 runs against this staging. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-d-20261024/TASK_RECORD_JF027_S_DE_D.md (SHA-256 4E79F806D6C63A10C02BD5A344AEFE069776E1C41DD14EF9E632B64C1A3AE22A). PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 S-DE-C-B: build 34 ready, device run 2 pending (S track, 2026-10-24)

- Build 34 from Mobile 3eccd110 against staging at 204 / functions c14254f6: iOS EAS 75fa5a39 (TestFlight submission finished; the Owner adds it to JoinFolkTest1), Android EAS 5605345d versionCode 3 (APK). Emulator smoke 4/4.
- DEVICE_RUN_2.md (66 rows: 42 from run 1, 8 Owner remarks, 16 new checks) is the Owner's sheet; every row names where a failure goes (D-13 section, P9, STORE-READY, note).
- Live rows with this session: 10 (server-side session close), 31-33 (paid-ticketing switch), 38 (Manager role on a named draft). E-BITTI stays ended until 20:31Z today.
- Node S-DE-C-B -> BUILD 34 READY · device run 2 pending. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-c-b-20261024/TASK_RECORD_JF027_S_DE_C_B.md (SHA-256 A2BB4B373B59E1281F50CA9505A9AB429490A0E74739723882C308CBB386D008). PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 S-DE-C-B: device run 2 filed (S track, 2026-10-24)

- Device run 2 on build 34 filed: 39 pass / 15 fail (17 items) / 5 skip; rows 9, 10 (401 flows) and 23-27 still need a device result.
- D-13 input: D13_INPUT_FROM_DEVICE_RUN_2.md (DR2-1..26). P1: seat-picker zoom crash, viewer freeze / stacked layers. P2: video cover never uploads, unclear publish refusal, sales switch off not honoured by the detail / deep link / copy, Manager cannot act on a draft.
- P9 input: Manager draft authority (OQ-SDE-CB-11), city_catalog radii, order creation refused while the switch is off (OQ-SDE-CB-10), PC-DATA-3 empty-aud count.
- OQ-SDE-D-4 closed: the paid return completes on a real device. STAGING_USER_PASSWORD was rotated (read it from staging.env); user ca549a29 deleted; user+49 added.
- Node S-DE-C-B -> DEVICE RUN 2 FILED · 39 pass / 15 fail (17 items) / 5 skip / 7 open (9, 10, 23–27) · D-13 16 · P9 2+2. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-c-b-20261024/TASK_RECORD_JF027_S_DE_C_B.md (SHA-256 98318787A4C53080652A69D2623B8D2BDC99DF2EC45985D21F1F0B65B0920FA0). PRODUCTION NOT_APPLIED for migrations 121–204.

# HANDOFF - JF-CLOSE-027 JF027-P9 implemented (AE track, 2026-10-24)

- Platform p9 f492fc5a = c14254f6 + 11 commits (P9-TYPES, -DISCOVER, -CITY, -SHARE, -OPS, -COMMERCE, -CHECKLIST, -PUSH, -ADDENDUM-1, -PINS-RUNBOOK, -DOC; 0 sub-agents; no live key used; not pushed).
- Migration 205 supabase/migrations/20270222120000_p9_store_build_server_items.sql (new; applied nowhere but local disposable databases) (LF E338919F): event type taxonomy (13 / 80), Discover filters + keyset trigram search, city wall first-opener + Ops city RPC + 45 radii, share author + Host DSA identity, Ops settings read + anonymous deletion intake, order refusal with paid ticketing off + purchasable + draft manager, personal self-claim, push allowlist; Owner addendum 1 A1-A5 (draft invitee read, society member rows, semi_pro reservation, venue location lock, go-live reminder job created paused).
- Proof: V4 as postgres at 38d39342: full #45-#205 161/161, 0 stops, 0 warnings, 17:12; re-run 161/161, 0 refusals (55 / 56 verified present); drift #87 / #164 caught, catalogue unchanged, continuation 161/0/0 (9:54); 028E at 205 128 PASS / 0 FAIL / 2 MANUAL / 1 INFO after the local operator steps (before: 117 / 10 FAIL (3 vault + 7 cron, active=false incl. the go-live job) / 3 MANUAL); at #204 122 PASS + 6 PRE_205; plants 661: 645 caught, 0 missed, 8 n/a, 0 errors, 8 silence controls; [p9-205] 42 + 2 silent; 85 suites, 0 regressions 204 -> 205 (identical t/f; 6 earlier rows widened for 205's ruled shapes, record deviation 19); P9 suite 80/80 (on #204 it aborts at its fixtures: the new columns); contracts 1427 / 1419 / 3 (the 3 pre-existing).
- Contract notes for D-13 / S-PW-R3: docs/P9_SERVER_CONTRACTS.md. 21 declared deviations; OQ-P9-1..11.
- P9 -> IMPLEMENTED · awaiting review 110; node pointer REVIEW-110; AE pointer S-DE-D -> P9; global / S / D unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p9-20261024/TASK_RECORD_JF027_P9.md (SHA-256 CC81AF04D9B1FA837109309320722C94ACA60F1FC663F9A3B0837F15B9E513C0). PRODUCTION NOT_APPLIED for migrations 121–205.

# HANDOFF - JF-CLOSE-027 independent review 110 of JF027-P9 (AE track, 2026-10-24)

- Verdict: REPAIR_REQUIRED. P1 0, P2 1, P3 2, P4 5 (R110-1..8); R110-1: the paid-ticketing order refusal is bypassed by a non-canonical product id; everything else holds on own runs: chains 161/161 0/0 (19:53) re-run 0 refusals, drift x2, 028E 128/0/2/1, plants 661: 645/0/0, lock 9/9, behaviour 0 regressions + P9 suite 80/80, functions 84/84, contracts 3 pre-existing, search timing <= 23 ms at 10k, key ids = sources, backfill 217/217, contract table 30/30 P9 -> REPAIR_REQUIRED.
- R110-1 (proposed P2): create_commerce_order_v2's paid-ticketing refusal (OQ-SDE-CB-10) compares product_id as text: an upper-case or hyphen-less product id creates a paid pending_payment order while the switch is off (rows R110_M1 / R110_M2)
- R110-2 (proposed P3): 96 of the 320 event_types_v1 labels exceed 24 characters or contain a slash, against D-EVENT-TYPES-2 item 2 (row R110_T2); the lookup is frozen and md5-pinned
- R110-3 (proposed P3): the go-live job activation (A5) is in the runbook (3.6) but not noted for staging S-DE-E, a condition of the Owner's acceptance
- R110-4 (proposed P4): deletion intake: without cf-connecting-ip the per-IP bucket is the client-chosen first x-forwarded-for entry; the 200/hour cap is global (input to OQ-P9-8)
- R110-5 (proposed P4): the draft manager's update reaches every client-updatable events column of the draft (visibility, capacity); the host_id change is refused only by an incidental privilege error
- R110-6 (proposed P4): the record names one of the two pre-existing function-test failures (event-video-stream #17 LEGACY_RAW_VIDEO_RENDER_COMPATIBILITY unnamed); both fail identically at c14254f6
- R110-7 (proposed P4): the record does not list the ~60 mechanically widened older contract tests and chain.sh (tail lists, NOT_APPLIED regex, T185 pin); verified mechanical
- R110-8 (proposed P4): the record's pre-operator 028E cause says 7 cron rows 'active=false'; 3 of them read 'no row' (created by the operator steps)
- Open questions: OQ-R110-1 (R110-5): may the draft's event-level manager change visibility / capacity (every client-updatable column), or only content / cover? | OQ-R110-2 (R110-4): per-IP bucket from cf-connecting-ip only (no XFF fallback) and a per-address cap instead of a global 200 / hour?
- Next on the P9 node: P9-R1: repair of JF027-P9 + Owner addendum 1 at Platform p9 f492fc5a (review 110 REPAIR_REQUIRED: P1 0, P2 1, P3 2, P4 5 (R110-1..8); R110-1: the paid-ticketing order refusal is bypassed by a non-canonical product id; everything else holds on own runs: chains 161/161 0/0 (19:53) re-run 0 refusals, drift x2, 028E 128/0/2/1, plants 661: 645/0/0, lock 9/9, behaviour 0 regressions + P9 suite 80/80, functions 84/84, contracts 3 pre-existing, search timing <= 23 ms at 10k, key ids = sources, backfill 217/217, contract table 30/30); the Owner rates R110-1..8, answers OQ-P9-3 / -8 / -9 and OQ-R110-1 / -2, and records the pending-record rulings (OQ-SDE-CB-10 / -11, PC-DATA-3, PUSH-STAGING-1, addendum 1 A1-A5, the Step 0 answers of REVIEW-110). PRODUCTION NOT_APPLIED for migrations 121-205.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review110-20261024/INDEPENDENT_REVIEW_110.md (SHA-256 26FCCFE422804E16AC2B2B2998339251219E59661BD18C8E6DE523DE1F7277A1); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review110-20261024.

# HANDOFF - JF-CLOSE-027 JF027-P9-R1 repaired (AE track, 2026-10-25)

- Platform p9 f8d76894 = f492fc5a + 5 commits (P9R1-UUID-GUARD, -LABELS, -INTAKE-LIMIT, -MANAGER-SCOPE, -PINS-DOC; 0 sub-agents; no live key used; not pushed).
- Migration 205 amended in place (applied nowhere, D-REPIN-1 class): LF E338919F8A28E50B15966C02EE926B5252F1458AB2EC3F0028DB07CF61AAC0E8 -> 6F6D3E2CD45AEC48DF4F944BDEE6CDDDD4570675252B576BDFAE1C6E67F94726; manifest, mode 205 PIN, PACKET_C_RUNBOOK 0.7 and the 205 contract test updated.
- Repairs: R110-1 uuid compare on the normalized basket; upper / no-hyphen / braced refused, free allowed, area-id section refused; fails-before 3; R110-2 320/320 labels <= 24 no slash, 96 trimmed, key ids unchanged; R110-3 PACKET_C_RUNBOOK 3.6 + P9_SERVER_CONTRACTS: go-live job activated on staging S-DE-E too; R110-4 cf-connecting-ip only, per-IP 5/h + total 200/h, spoofed XFF ignored; R110-5 trg_06_events_draft_manager_scope_v1: manager refused on visibility/audience and capacity 2/2; R110-6..8 record corrections in TASK_RECORD_JF027_P9_R1.md section 6.
- Proof: V4 as postgres at f8d76894: full #45-#205 161/161, 0 stops, 0 warnings, 17:43; re-run 0 refusals; drift x2 caught, unplanted 0 (161/0/0, 9:41); 028E at 205 128 PASS / 0 FAIL / 2 MANUAL / 1 INFO; plants 669: 653 caught, 0 missed, 0 errors, 8 n/a, 8 silent ([p9-205] 50 + 2 silent); 86 suites 0 regressions, P9 suite 93/93; fails-before head suite on f492fc5a state 85/8/93 (8 R1 rows); contracts 1428/1420/3 pre-existing.
- 10 declared deviations; OQ-P9-R1-1..4 (Owner-pending · P9-ACCEPT, with OQ-R110-1 / -2 and OQ-P9-3 / -8 / -9).
- P9 -> REPAIRED · awaiting review 111; node pointer REVIEW-111; AE / global / S / D pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p9-r1-20261025/TASK_RECORD_JF027_P9_R1.md (SHA-256 B58EB951BA5A15E7089C449B36179A1B2B97AEC3007DB0A95E7887CC245A140C). PRODUCTION NOT_APPLIED for migrations 121–205.

# HANDOFF - JF-CLOSE-027 independent review 111 of JF027-P9-R1 (AE track, 2026-10-25)

- Verdict: REPAIR_REQUIRED. P1 0, P2 1, P3 2, P4 3 (R111-1..6); R111-1: the draft manager still edits content / cover and the definition against the Owner's answer for OQ-P9-R1-2; the R110 repairs hold on own runs: id shapes 3/3 + 3 more refused, area-id refused, fails-before 3/3, labels 320/320 no in-group duplicates, intake gateway-keyed / spoof ignored / shared bucket, visibility / audience / capacity 3/3 refused; chains 161/161 0/0 (20:27) re-run 0 refusals, drift x2, unplanted 0, 028E 128/0/2/1, plants 669: 653/0/0, lock 9/9, behaviour 0 regressions + 93/93, functions 84/84, contracts 3 pre-existing, timing in budget P9 -> REPAIR_REQUIRED.
- R111-1 (proposed P2): under the Owner's answer for OQ-P9-R1-2 (D-OQ027-36-IMPL stands: content, cover, modules, visibility, audience, capacity stay with the owner) an event-level manager of a draft still edits title / description and the cover by a direct row update (R111_G1) and passes save_event_definition_v1 (R111_G6, pre-existing: _assert_event_definition_owner_v1 gates on can_manage_event_v1); modules / definition refused 1/2
- R111-2 (proposed P3): the draft manager cannot edit the poll (upsert_event_poll_v1 host_id only, event_polls_v1 no policy; R111_G7), which the Owner's answer allows; checklist via save_event_checklist_v4 holds; pre-existing
- R111-3 (proposed P3): the draft manager chooses the visibility at publish (publish_event_with_groups_and_snapshot_v4 with invite_only on a public draft accepted; definer RPC outside trg_06; R111_G10)
- R111-4 (proposed P4): record statements: save_event_definition_v1 said to refuse the manager (it does not); contracts doc 'content and cover unchanged'; '86 suites' where the battery has 85
- R111-5 (proposed P4): deviation 9: the venue suite fails on fixed fall-back instants 2026-10-25T00:00Z / 01:00Z now past (6 rows on every state from 01:00Z), not on the time of day; reproduced, identical on both states
- R111-6 (proposed P4): _normalize_event_layout_basket_v2 raises min(uuid) on PG 17 for the single-mapped-area and seat-derived paths (pre-existing, same on f492fc5a); v1 fails identically, so no order and no bypass; no r1 plant re-opens the area-id shape (the body md5 pin covers it)
- Open questions: OQ-R111-1 (R111-3): must a manager's publish keep the draft's stored visibility, or may the manager choose it at publish? | OQ-R111-2 (R111-1): for the fix, the draft manager's direct row update changes nothing (publish by RPC), or which columns does the manager keep?
- Next on the P9 node: P9-R2: repair of JF027-P9-R1 at Platform p9 f8d76894 (review 111 REPAIR_REQUIRED: P1 0, P2 1, P3 2, P4 3 (R111-1..6); R111-1: the draft manager still edits content / cover and the definition against the Owner's answer for OQ-P9-R1-2; the R110 repairs hold on own runs: id shapes 3/3 + 3 more refused, area-id refused, fails-before 3/3, labels 320/320 no in-group duplicates, intake gateway-keyed / spoof ignored / shared bucket, visibility / audience / capacity 3/3 refused; chains 161/161 0/0 (20:27) re-run 0 refusals, drift x2, unplanted 0, 028E 128/0/2/1, plants 669: 653/0/0, lock 9/9, behaviour 0 regressions + 93/93, functions 84/84, contracts 3 pre-existing, timing in budget); the Owner rates R111-1..6, answers OQ-R111-1 / -2, OQ-P9-R1-3 / -4, OQ-P9-3 / -8 / -9, and records D-R110-RATINGS and the Step 0 answers of REVIEW-111 (with the pending-record rulings of REVIEW-110). PRODUCTION NOT_APPLIED for migrations 121-205.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review111-20261025/INDEPENDENT_REVIEW_111.md (SHA-256 A9BA61738E0BAA2B567E1D08F45C605559EFA8DA03E42C05954680A07F95E598); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review111-20261025.

# HANDOFF - JF-CLOSE-027 JF027-P9-R2 repaired (AE track, 2026-10-25)

- Platform p9 b37e1355 = f8d76894 + 4 commits (P9R2-MANAGER-SCOPE, -BASKET-UUID, -SUITE-DATES, -PINS-DOC; 0 sub-agents; no live key used; not pushed).
- Migration 205 amended in place (applied nowhere, D-REPIN-1 class): LF 6F6D3E2CD45AEC48DF4F944BDEE6CDDDD4570675252B576BDFAE1C6E67F94726 -> BB090F777DB9320AE4C3558D784AEF0E45592D918329EE6D7BE96B73A0982ABC; manifest, mode 205 PIN, PACKET_C_RUNBOOK 0.7 and the 205 contract test updated.
- Repairs: R111-1 / R111-2 (D-MANAGER-DRAFT-1) draft manager: publish yes, checklist yes; definition / cover / modules / poll / visibility / audience / capacity refused 7/7; row update refused for every column (trg_06 on every column); definition check refuses it on drafts (published: pre-P9 rule can_manage_event_v1 then EVENT_DEFINITION_LIFECYCLE_FORBIDDEN); poll stays owner-only; fails-before 3 rows; R111-3 publish v3/v4 keep the stored visibility and audience groups for an event-level manager (OQ-R111-1); fails-before 2 rows; R111-6 _normalize_event_layout_basket_v2 (array_agg(id ORDER BY id))[1] instead of min(uuid); mapped-area and seat-derived purchases create orders 2/2; fails-before yes (3 rows); R111-5 venue timezone suite date-relative (anchors from current_date + tz database), 174/174, the 6 rows pass; R111-4 record corrections in TASK_RECORD_JF027_P9_R2.md section 3; docs/P9_SERVER_CONTRACTS.md D-13 Manager note (publish + checklist); ADD1-VIDEO-ABANDON Owner addendum 1 to P9-R2 (D-CREATE-1 C05) received after the work phase closed: routed to P9-R3 (record section 6b).
- Proof: V4 as postgres at b37e1355: full #45-#205 161/161, 0 stops, 0 warnings, 19:34; re-run 0 refusals; drift x2 caught, unplanted 0 (161/0/0, 10:47); 028E at 205 128 PASS / 0 FAIL / 2 MANUAL / 1 INFO; plants 677: 661 caught, 0 missed, 0 errors, 8 n/a, 8 silent ([p9-205] 58 + 2 silent); 85 suites 0 regressions, P9 suite 104/104, venue suite 174/174; fails-before head suite on f8d76894 state 96/8/104 (R111-1 x3, R111-3 x2, R111-6 x3); venue old file 168/6; contracts 1429/1421/3 pre-existing.
- 12 declared deviations; OQ-P9-R2-1..3 (Owner-pending · P9-ACCEPT, with OQ-P9-R1-3).
- P9 -> REPAIRED · awaiting review 112; node pointer REVIEW-112; AE / global / S / D pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p9-r2-20261025/TASK_RECORD_JF027_P9_R2.md (SHA-256 894B0641CDDB46D6A881BD45C2EA8329A64D9472F30C024A7ADF098B2ABA166E). PRODUCTION NOT_APPLIED for migrations 121–205.

# HANDOFF - JF-CLOSE-027 independent review 112 of JF027-P9-R2 (AE track, 2026-10-25)

- Verdict: REPAIR_REQUIRED. P1 0, P2 1, P3 2, P4 2 (R112-1..5); R112-1: the draft manager's publish still writes a manager-supplied poster snapshot, against OQ-P9-R2-1 as revised by D-R112-OWNER-NOTE-1; the R111 repairs hold on own runs: manager publish / checklist yes, 7/7 refused, stored visibility (incl. members) and audience groups kept, owner arguments honoured, published-Event path unchanged, fails-before reproduced; basket array_agg = min, orders 2/2, min(uuid) error reproduced on f8d76894; venue suite 174/174 x2; every chain / plant / battery / timing number reproduced P9 -> REPAIR_REQUIRED.
- R112-1 (proposed P2): the event-level manager's publish stores its own uploaded poster as the published snapshot (v3 / v4 take p_snapshot_url from the caller; R112_S1 on HEAD and f8d76894; the suite's M9 / R2_V1 / R2_V3 publish with the manager's posters/<05>/ object); contradicts OQ-P9-R2-1 as revised by D-R112-OWNER-NOTE-1 and D-MANAGER-DRAFT-1's cover refusal
- R112-2 (proposed P3): two fixed date literals remain in the venue timezone suite (lines 84 / 344, the past anchor 2026-09-20; code, not comments): the brief's grep rule; benign (past instants)
- R112-3 (proposed P3): TASK_RECORD_JF027_P9_R2.md has no ledger section and no snapshot hash (the brief takes the snapshot from the record); the ledger write itself is correct, snapshot re-derived 98e89900
- R112-4 (proposed P4): no plant drifts the v3 publish's audience-group branch (v4 only); 028E pins v3's whole body (58d931d4), so preflight still catches it
- R112-5 (proposed P4): the P9-R2 evidence manifest omits 24 files (scripts/gen/**/__pycache__/*.pyc); 1826 / 1826 listed entries verify
- Open questions: OQ-R112-1 (R112-1): once the manager's snapshot argument is ignored, may the manager publish a draft without a stored snapshot (server render), or does it stay owner-publish-only? | OQ-R112-2 (OQ-P9-R2-2): event-level staff changes are audited on no status (only event_staff_assignments written); should they be audited (as host_staff_operation_audit_v1 for Host staff)?
- Next on the P9 node: P9-R3: repair of JF027-P9-R2 at Platform p9 b37e1355 (review 112 REPAIR_REQUIRED: P1 0, P2 1, P3 2, P4 2 (R112-1..5); R112-1: the draft manager's publish still writes a manager-supplied poster snapshot, against OQ-P9-R2-1 as revised by D-R112-OWNER-NOTE-1; the R111 repairs hold on own runs: manager publish / checklist yes, 7/7 refused, stored visibility (incl. members) and audience groups kept, owner arguments honoured, published-Event path unchanged, fails-before reproduced; basket array_agg = min, orders 2/2, min(uuid) error reproduced on f8d76894; venue suite 174/174 x2; every chain / plant / battery / timing number reproduced); the Owner rates R112-1..5, answers the open questions of review 112 and OQ-P9-R1-3 / -4, OQ-P9-3 / -8 / -9, and records D-R111-RATINGS (D-MANAGER-DRAFT-1) and the Step 0 answers of REVIEW-112 (OQ-P9-R2-1..3, beyond-brief 1 / 2, the f-by-design row; ADD1-VIDEO-ABANDON routed to P9-R3). PRODUCTION NOT_APPLIED for migrations 121-205.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review112-20261025/INDEPENDENT_REVIEW_112.md (SHA-256 762C6E199A9D81F35CB59688B078306CA55C3939DE606F12475862B771937CB4); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review112-20261025.

# HANDOFF - JF-CLOSE-027 RECORDS-2a (AE track, 2026-10-25)

Records session (no acceptance): 56 rulings since RECORDS-1 recorded (S-DE-D addenda, S-DE-C-B addendum and device-run-2 disposition, the P9 chain through review 112 incl. D-MANAGER-DRAFT-1 and D-R112-OWNER-NOTE-1, D-INTENT-1, D-CREATE-1, D-EVENT-TYPES-2a = 13 groups / 80 keys, D-FIRST-USE-1, D-USER-MODEL-2, design v1.4); the Owner reference files are in `docs/reference/` (D-REFERENCE-FILES-1). Not found: D-R112-RATINGS, D-OQ-R112-1, D-OQ-R112-2 (`P9-R3.md` is not in jf-briefs). S-DE-D and S-DE-C-B (build 34, device run 2 filed) are DONE. **What remains before Packet C:** P9-R3 (R112-1 + ADD1-VIDEO-ABANDON as migration 206) -> review 113 -> RECORDS-2b (P9-ACCEPT, incl. the label review OQ-P9-R1-3) -> D-13 (brief draft v2, filled with the P9 head) -> review 114 -> S-DE-E (205 + 206 on staging, the go-live and video-sweep jobs activated, the intake IP header checked) -> build 35 + device run 3 -> S-PW-R3 -> STORE-READY / S-OPS-2 -> Packet C ~3-4 Nov. Owner items: Stripe live keys and both webhook secrets, the lawyer review of the legal drafts, TestFlight groups. AE pointer -> P9-R3, D pointer D-13. PRODUCTION NOT_APPLIED for migrations 121–205.

# HANDOFF - JF-CLOSE-027 JF027-P9-R3 repaired + migration 206 (AE track, 2026-10-27)

- Platform p9 5b51c232 = b37e1355 + 6 commits (P9R3-MANAGER-SNAPSHOT, -SUITE-PLANT, -206, -EDGE-UPLOAD, -PINS-DOC, -DOC; 0 sub-agents; no live key used; not pushed).
- Migration 205 amended in place (applied nowhere, D-REPIN-1 class): LF BB090F777DB9320AE4C3558D784AEF0E45592D918329EE6D7BE96B73A0982ABC -> 306756696D510E38C34A341EDA2EDB712B98B4D2E34B6F3CA8BB88879C1836AA; manifest, mode 205 PIN, PACKET_C_RUNBOOK 0.7 and the 205 contract test updated. Migration 206 A9552EA0F9DD6385B12062DD67A1B6EA629E4293DB985BA16F25BEF469CD035D (manifest, mode 206, runbook, contract test).
- Repairs: R112-1 (D-R112-OWNER-NOTE-1, D-OQ-R112-1) publish v3/v4: an event-level manager's four snapshot arguments ignored, the stored poster snapshot kept (and named in the followers' notification); none stored -> COVER_REQUIRED; owner path unchanged; suite M9/R2_V1/R2_V3 assert not stored, + R3_S1..S3; fails-before on b37e1355's 205 102/5 -> 107/0; plants 3 caught; R112-2 venue suite d_past and the line-344 instant derived from current_date; date grep 2 -> 0; 174/174 on #205 and #206; R112-3 this record section 9 Ledger (live = dry run, snapshot); TASK_RECORD_JF027_P9_R2_ADDENDUM.md (P9-R2 ledger: live = dry run 19/19, snapshot 98e89900); R112-4 plant p9_205_r3_publish_v3_manager_groups caught; R112-5 manifest_r3.py excludes __pycache__ (counted), python -B, --check; ADD1-VIDEO-ABANDON migration 206 per C05 (D-P9R3-206-1) + the Edge create_upload refusal; A1 D-SWITCH-READ-1 get_public_platform_flags_v1 {paid_ticketing} in 206; A2 D-HOST-PROFILE-1 update_host_public_profile_v1 in 206.
- Proof: V4 as postgres at c5b7e6a6: full #45-#206 162/162, 0 stops, 0 warnings, 18:00; re-run 0 refusals; drift x2 caught, unplanted 0 (162/0/0, 9:43); 028E at 206 132 PASS / 0 FAIL / 2 MANUAL / 1 INFO; plants 696: 678 caught, 0 missed, 0 errors, 8 n/a, 10 silent ([p9-205] 62 + 2, [p9r3-206] 13 + 2); 86 suites 0 regressions, P9 suite 107/107, 206 suite 19/19, venue suite 174/174 x2; fails-before head suite on b37e1355's 205 102/5/107 (M9, R2_V1, R2_V3, R3_S1, R3_S2); venue date grep 2 -> 0; 206 suite errors on #205; contracts 1438/1430/3 pre-existing.
- 13 declared deviations; OQ-P9-R3-1 COVER_REQUIRED vs PUBLISH_REQUIRES_SNAPSHOT, OQ-P9-R3-2 update_host_public_profile_v1 and hosts.updated_at (Owner-pending · P9-ACCEPT, with OQ-P9-R1-3); OQ-R112-2 -> P10.
- P9 -> REPAIRED · awaiting review 113; node pointer REVIEW-113; AE / global / S / D pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p9-r3-20261026/TASK_RECORD_JF027_P9_R3.md (SHA-256 57C203C55204839E541DD57D5A216891FA50B95D64E4D5D817AACF620AC8A92D). PRODUCTION NOT_APPLIED for migrations 121–206.

# HANDOFF - JF-CLOSE-027 independent review 113 of JF027-P9-R3 (AE track, 2026-10-27)

- Verdict: REPAIR_REQUIRED. P1 0, P2 1, P3 2, P4 1 (R113-1..4); R113-1: the Host profile RPC does not advance hosts.updated_at, which the Mobile club-invite Host avatar ?v= reads (OQ-P9-R3-2 -> P2); R112-1..5 hold on own runs (manager publish keeps the stored snapshot v3 + v4, COVER_REQUIRED, owner path byte-identical, fails-before 102/5 -> 107/0, venue 174/174 x2); 206 per C05 holds (2 h rule, failed 2/2, job created disabled, Edge refusal 3/3, 028E 4 rows, plants 13+2); A1 and A2 hold apart from updated_at; chains 162/162 0/0, 028E 132/0/2/1, plants 696 678/0/0, behaviour 0 regressions + 107/107 + 19/19 P9 -> REPAIR_REQUIRED.
- R113-1 (proposed P2): update_host_public_profile_v1 leaves hosts.updated_at unchanged while get_my_club_invites_v1.organizer_updated_at (COALESCE(h.updated_at, ...)) is the Mobile club-invite Host avatar ?v= (d12-mobile 3eccd110 app/social/clubs.tsx:114,187 -> lib/identity.ts:288 buildAvatarUri, D-AVATAR-1); row R113_H3: avatar edited, updated_at and organizer_updated_at unchanged (OQ-P9-R3-2 -> P2 per the Step 0 rule); fix: set updated_at = now() in the RPC + suite row + widen the five-columns plant
- R113-2 (proposed P3): Edge event-video-stream create_upload reads event_video_assets_v1 through the service-role client and answers 409 VIDEO_UPLOAD_PENDING before any owner / manager check (index.ts:184-186): an authenticated non-owner can probe whether an Event has an upload pending under 2 h; fix: owner check first, then the probe (no contract change); Owner note: with P9-R4 or carried to PAYMENTS-ON, does not block P9-ACCEPT alone
- R113-3 (proposed P3): the ledger p9_repaired_20261027_p9r3.record_sha256 carries the pre-section-9 hash 57C203C5... (first 21062 bytes, reproduced), not the committed record A43DA284...; declared (deviation 12); Owner accepted: RECORDS-2b corrects the ledger to the final hash
- R113-4 (proposed P4): d12-mobile at the accepted head 3eccd110 maps neither COVER_REQUIRED nor PUBLISH_REQUIRES_SNAPSHOT and has no REFUSAL_STEP map (OQ-P9-R3-1); expected (D-13 in flight maps COVER_REQUIRED per D-CREATE-1 section 20); review 114 checks
- Open questions: OQ-R113-1 (R113-1): should update_host_public_profile_v1 advance hosts.updated_at only when a column actually changes (a no-change call writes an audit row with empty changed_fields)? Reviewer suggests: only on change.
- Next on the P9 node: P9-R4: repair of JF027-P9-R3 at Platform p9 5b51c232 (review 113 REPAIR_REQUIRED: P1 0, P2 1, P3 2, P4 1 (R113-1..4); R113-1: the Host profile RPC does not advance hosts.updated_at, which the Mobile club-invite Host avatar ?v= reads (OQ-P9-R3-2 -> P2); R112-1..5 hold on own runs (manager publish keeps the stored snapshot v3 + v4, COVER_REQUIRED, owner path byte-identical, fails-before 102/5 -> 107/0, venue 174/174 x2); 206 per C05 holds (2 h rule, failed 2/2, job created disabled, Edge refusal 3/3, 028E 4 rows, plants 13+2); A1 and A2 hold apart from updated_at; chains 162/162 0/0, 028E 132/0/2/1, plants 696 678/0/0, behaviour 0 regressions + 107/107 + 19/19); the Owner rates R113-1..4, answers OQ-R113-1 and OQ-P9-R1-3, and records the pending-record rulings D-P9R3-206-1, D-SWITCH-READ-1, D-HOST-PROFILE-1, the REVIEW-113 Step 0 answers (OQ-P9-R3-1 / -2) and the review-113 Owner note (R113-2 P3 with P9-R4 or carried to PAYMENTS-ON; R113-3 corrected at RECORDS-2b). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review113-20261027/INDEPENDENT_REVIEW_113.md (SHA-256 7C53294C52A7B0216BCD5AAD2909AC9C5E798F9DA16FE75DFABD7F81C3819445); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review113-20261027.

# HANDOFF - JF-CLOSE-027 JF027-P9-R4 repaired (AE track, 2026-10-27)

- Platform p9 0619e58a = 5b51c232 + 4 commits (P9R4-PROFILE-UPDATED-AT, -EDGE-AUTHORITY-FIRST, -COMMENT-REPORTS, -PINS-DOC; 0 sub-agents; no live key used; not pushed).
- Migration 206 amended in place (applied nowhere): LF A9552EA0F9DD6385B12062DD67A1B6EA629E4293DB985BA16F25BEF469CD035D -> 5366FFD862B69083889251FFA69DF117AA180CD0B7828A4F0C3FEA50498C6D6B; manifest, mode 206 PIN, PACKET_C_RUNBOOK 0.7 and the 206 contract test updated. 205 unchanged 306756696D510E38C34A341EDA2EDB712B98B4D2E34B6F3CA8BB88879C1836AA.
- Repairs: R113-1 (P2, D-OQ-R113-1) updated_at and the audit row only on a change; no-op writes nothing (changed_fields []); fails-before R113_H3 reproduced on 5b51c232's 206 (FB1-FB3 f -> t); invite organizer_updated_at follows; plant profile_no_op_writes caught; R113-2 (P3) Edge authority before the pending probe; C05-4 +1 (88/88); R113-3 (P3) the record is final before the ledger write; record_sha256 = SHA-256 of the whole file; P9-R3 addendum copy notes the pre-section-9 hash 57C203C5 (final A43DA284); A1 (Owner addendum) comment reports: target_comment_id, the author as target user, ops_get_report_v1 comment object; fails-before FB4 f -> t; plants unknown_kind_accepted_by_submit / _by_check, comment_id_not_stored caught; 028E row state:206 P9-R4 comment reports; contract row D-13.
- Proof: V4 as postgres at 0619e58a: full #45-#206 162/162, 0 stops, 0 warnings, 21:58; re-run 0 refusals; drift x2 caught, unplanted 0 (162/0/0, 11:30); 028E at 206 133 PASS / 0 FAIL / 2 MANUAL / 1 INFO (132 + the new row); plants 700: 682 caught, 0 missed, 0 errors, 8 n/a, 10 silent ([p9r4-206] 4 caught); 86 suites: 84 identical to P9-R3; content_reports_media_event_and_ops_media_moderation_v1 45/0 -> 43/2 on #206 (two R193 assertions use comment as the invalid kind, made valid by A1; uncounted diagnostic with thread 45/45; OQ-P9-R4-1); P9 suite 107/107, 206 suite 29/29, venue 174/174 x2; fails-before fails_before_r4.sql on 5b51c232's 206 0/4 -> 4/4 at the head; head 206 suite errors on 5b51c232's 206; Edge head test fails type-checking on 5b51c232; contracts 1439/1431/3 pre-existing.
- 16 declared deviations; OQ-P9-R4-1 the 193 suite's invalid-kind example (comment), OQ-P9-R4-2 auto-resolve comment reports on delete / hide, OQ-P9-R4-3 ops_list_reports_v1 target_comment_id, OQ-P9-R4-4 blocks / pending deletion and comment reports (Owner-pending · P9-ACCEPT, with OQ-P9-R1-3). R113-4 is D-13s (COVER_REQUIRED mapping). The P9-R3 ledger entry keeps its pre-section-9 hash (RECORDS-2b corrects it; addendum copy in p9-r4-20261027).
- P9 -> REPAIRED · awaiting review 114; node pointer REVIEW-114; AE / global / S / D pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/p9-r4-20261027/TASK_RECORD_JF027_P9_R4.md (SHA-256 96BADC6BD85BDD7F2EA23D6DFEC11ACCA9AA694D7AF08D3375CDF054BE8BCA37). PRODUCTION NOT_APPLIED for migrations 121–206.

# HANDOFF - JF-CLOSE-027 independent review 114 of JF027-P9-R4 (AE track, 2026-10-27)

- Verdict: PASS. P1 0, P2 0, P3 1, P4 2 (R114-1..3); R113-1 holds on own rows (avatar change moves updated_at, the invite row follows, a no-op writes nothing, legal fields untouched; fails-before 2/7 -> 9/0); R113-2 holds (authority first; the old order leaks pending vs none behaviourally, the new one answers 403 without the probe; 88/88); R113-3 holds (final record hash in entry, evidence and node); A1 holds (media and memory comments accepted with comment id and author, Ops get resolves the author, unknown kinds refused by RPC and CHECK, plants 3/3, 028E row); chains 162/162 0/0, 028E 133/0/2/1, plants 700 682/0/0, behaviour identical to the implementer (only the 193 suite 43/2, A1-intended), 107/107, 29/29, venue 174/174 x2 P9 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R114-1 (proposed P3): content_reports_media_event_and_ops_media_moderation_v1 (the 193 suite) uses comment as its example of an invalid kind (lines 111 and 115); A1 makes comment valid, so R193_invalid_kind_refused and R193_kind_checked_before_reason fail on #206 (43/2; 45/45 on #205; 45/45 on #206 with the two examples swapped to thread, uncounted). Owner Step 0 (OQ-P9-R4-1): accepted as the intended change of A1; the two-line test fix is P3, carried to the next Platform packet
- R114-2 (proposed P4): REVIEW-114 brief section 1 prints the truncated new 206 hash as 5366FFD8...0C3FE0675669..., which splices in 205 (30675669...); the file, the record and the four pins carry 5366FFD862B69083889251FFA69DF117AA180CD0B7828A4F0C3FEA50498C6D6B. Brief typing artefact, no evidence mismatch
- R114-3 (proposed P4): Timing on this review host: the counted proof C had T185 f=1 in 2 of 6 plan-stamp runs (v205 run3 save 614.3 ms > 500; v206 run1 readiness 247.9 ms > 150) and an uncounted re-run 4 of 6, equally on #205 (without 206) and #206; the host ran about 2x slower than at review 113 (T185 readiness ~78 ms then, 160-250 ms now) beside other sessions' stacks (d13-*, p9r3-db, p9r4-db). 206 touches no plan-stamp or readiness code; not attributable to P9-R4. Seat v5, home feed and P9 search x3 within budget
- Open questions: OQ-R114-1 (R114-3): T185 timing on a shared host: is the implementer's counted within-budget run (73.8-91.7 ms) with review 113's enough, or does P9-ACCEPT want a re-run on an idle host? Reviewer suggests: enough (equal on #205; 206 touches no plan-stamp code).
- Next on the P9 node: P9-ACCEPT: Owner acceptance of JF027-P9-R4 at Platform p9 0619e58a (review 114 PASS: P1 0, P2 0, P3 1, P4 2 (R114-1..3); R113-1 holds on own rows (avatar change moves updated_at, the invite row follows, a no-op writes nothing, legal fields untouched; fails-before 2/7 -> 9/0); R113-2 holds (authority first; the old order leaks pending vs none behaviourally, the new one answers 403 without the probe; 88/88); R113-3 holds (final record hash in entry, evidence and node); A1 holds (media and memory comments accepted with comment id and author, Ops get resolves the author, unknown kinds refused by RPC and CHECK, plants 3/3, 028E row); chains 162/162 0/0, 028E 133/0/2/1, plants 700 682/0/0, behaviour identical to the implementer (only the 193 suite 43/2, A1-intended), 107/107, 29/29, venue 174/174 x2); the Owner rates R114-1..3 (R114-1 P3 carried to the next Platform packet per Step 0), answers OQ-R114-1 and OQ-P9-R1-3, and records the pending-record rulings D-P9R3-206-1, D-SWITCH-READ-1, D-HOST-PROFILE-1, D-R113-RATINGS, D-OQ-R113-1, the Owner addendum A1 of P9-R4 and the REVIEW-114 Step 0 answers (OQ-P9-R4-1..4). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review114-20261027/INDEPENDENT_REVIEW_114.md (SHA-256 9D5A201AA8362C68FC5C01016FEC1BF93441D3AC15EE9AB54E87244CCF27C287); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review114-20261027.

# HANDOFF - JF-CLOSE-027 RECORDS-2b (AE track, 2026-10-27)

P9 (+ R1..R4, addenda) is ACCEPTED (Owner) at Platform p9 `0619e58a` = the Packet C Platform head (#45-#206; 205 `30675669…`, 206 `5366FFD8…`; D-G6-MINIMUMS-18: Web d32e64f7, Mobile 5d781858 unchanged). The launch model is recorded: free launch with `paid_ticketing` off, the Owner as natural-person operator, UG in parallel, PAYMENTS-ON after UG + Stripe (D-ENTITY-1), D-STORE-READY-2, D-TICKET-CREATE-1, D-TICKET-UX-1, D-MARKETING-1 (D-WEB-SERVE-1, D-STORE-AFTER-WEB-1), D-DASHBOARD-1, D-ENTRY-1, D-ACCENT-FILL-1, design v1.5. **What remains before Packet C:** D-13 -> review 115 -> D-13-ACCEPT -> STORE-READY -> S-PW-R3 -> review -> S-DE-E (205 + 206 on staging, sweep cron enabled, flags RPC) -> build 35 + device run 3 -> S-OPS-2 -> Packet C (PC-WEB-1 first, then store submission, paid off). Carried: R114-1 (193-suite test fix, next Platform packet), runbook Ops line for comment reports (OQ-P9-R4-2). **Owner items:** legal texts via the generator subscription (D-LEGAL-ROUTE-1), UG founding / notary, Gewerbeanmeldung before the first paid ads, Firebase project + FCM V1 key, the review user (PC-OPS-6), store screenshots from build 35, Supabase Auth SMTP provider name (SRP-11), holding-page decision on 7 Nov if Packet C slips (MI-2). AE pointer -> S-DE-E, D pointer D-13. PRODUCTION NOT_APPLIED for migrations 121–206.

# HANDOFF - JF-CLOSE-027 S-DE-E: staging at the Packet C Platform head p9 0619e58a (AE track, 2026-10-27)

- Staging is at #206 (head 20270223120000, 162 after #44) with the 13 functions from p9 0619e58a (v7). 205 + 206 took 00:23. Paid ticketing is OFF (D-ENTITY-1); payment env test.
- Cron: 11 jobs active, incl. event_video_abandon_sweep_15m (abandoned uploads > 2 h -> failed; verified on the 14:00 tick) and joinfolk-go-live-reminder-v1.
- 028E at 206 on staging: 131 PASS, 2 FAIL ruled PASS for staging (push last_24h: delivery closed, D-SDE-D-PUSH-1 / D-SDE-E-2; password notice 7d: S-DE-C-B rotation artefacts, D-SDE-E-1, clears 2026-10-31 10:09Z), 2 MANUAL, 1 INFO.
- Checked on staging: event-video-stream non-owner 403 (R4); flags read false / true / false; host public profile update + audit + no-op + non-owner refusal; comment report with the author. Timing x3 within budget (T185 save 335.1 ms, buyer read 135.6 ms, readiness 112.9 ms).
- Push on staging stays closed (NOTIFICATION_DELIVERY_MODE unset, no Expo token, allowlist 0 rows). Ops identities still lack flag / MFA (S-OPS-2). Step 10 (device smoke on build 34) is the Owner's.
- Node S-DE-E -> DONE (Owner) · staging 206 · 0619e58a, pointer STORE-READY; AE pointer -> STORE-READY. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-de-e-20261027/TASK_RECORD_JF027_S_DE_E.md (SHA-256 460FD9F7173C662F99DD74409FF4A9FDDFDC6053A4ED8B782FC7CDE1EFD83BAD). PRODUCTION NOT_APPLIED for migrations 121–206.

# HANDOFF - JF-CLOSE-027 D-13 implemented (D track, Mobile, 2026-10-27)

- Mobile d12 ecd58d9b = 3eccd110 + 25 commits (0 sub-agents; not pushed): D13-TOKENS-ICONS 9d949b3a5d54bb87c80e4efb3f7b87d844b393e5, D13-DRAFT-STORE 2ba9ffe4bc7d92556031c06048fac50b9af0ad49, D13-VIEWER 227d75b1d2eef8af15e09168dbae4135b46a7643, D13-EVENT-DETAIL 51f200ce85084f167bc3652cad2f8e2582c5030d, D13-PURCHASE e1aeedb09fae16ffefae4b905d0c6ee464c3e679, D13-SHARE 855b2e4cfea10526c7a06d8435a319bdee886275, D13-PHOTOS 09bfd071c500e7cd963883e87b24c33c870bd142, D13-VENUE a5ed416d5bfdc610516c02693491df46d009710d, D13-TYPES-DISCOVER 776daf5a21f87347e9274c1312a04b3e52a3c547, D13-CITYWALL 1283466ff3ddb6dc6f463fc41cf56ccecf0bd2df, D13-FEED-CARD 61fc7aec3ad6abb3d9c891f761b71880f67d67e4, D13-PERSONA eeeddf4fa2a8442bd0f0accbdd8e695efc888709, D13-EVENT-MANAGE b1529fab7fa6bdffda3487056f3b510ad4a1b709, D13-PROFILE 18a21c967f2fb609747e3d33ed25cd17e17f3f9c, D13-CREATE-FIXES 60d7149d857833805cfdc82040f26410b65d14b7, D13-ENTRY 2045abc52c74d58fc1afa4c3f8ecd4e9ff12159e, D13-P9R3 ab32a74ed10d000e990f0d051fb8a04870a86942, D13-MANAGE-FIX 0161949076051a7e5f45935456b26866e89e46d9, D13-PROFILE-MENU 19c70e7f34ac939ee289ce5ab021d4a4c8401f8b, D13-CONTRAST-FIX e2e2946d7f6689bbcb48c574305ff69aed75bec0, D13-WALL-AVATAR 617c2e6590c5e853882f7f3d8e9088cb9ddeb69d, D13-COMMENT-REPORT 8d981c4129ef5b43cf34abba3fd9d72da628a594, D13-ACCENT-FILL bbecea76228d634ee66b618cf5cf5692509e891c, D13-MANAGER-ROW cc1c20d92d6630a5e5e3f27b855e58e10c010a31, D13-RELIC-TESTID ecd58d9ba6a61b021ffc69720e5e5e03f9ba96a4.
- Platform base P9-R3 5b51c232 (Owner 2026-10-27; DB to 206 on the d13-* stack). DR2 26/26 mapped; DEVICE_RUN_3.md (60 rows) for the Owner.
- Proof: new rows 123/123; D-12 rows 48/48; matrix 52/52; R1 25/25; R2 13/13 (final3; final 12/13 C5, final2 12/13 C3 kept: capture stand-in, DEV-D13-22); suite 1041/1041 (worktree); clean archive head = base: the same 12 git-history calibration fails; behaviour real206:d13tw:p6 9/12 + new rows 4/5 (B2, B8, B9, BR4 = server answers on 206, DEV-D13-17); e2e 9/10 x2 (X7, DEV-D13-17); narrow 24/24 (D-12); 8/8 (D-8); 10/10 (D-8-R3); export iOS + Android EXIT 0, archive files differing 0; frozen install yarn 1.22.22 --frozen-lockfile exit 0, lockfile 0 lines; clean-clone export android + ios EXIT 0; contrast min body 4.69, accent button label 5.58 (bound 4.5); frames 28 light + dark, side by side with the board; fails-before 32 rows fail at 3eccd110 and pass at HEAD (39 run, detail group cannot start at base); DR2-1 worklet scan 1 -> 0.
- 22 declared deviations; OQ-D13-1..20 (needs P10: OQ-D13-2, OQ-D13-3, OQ-D13-4, OQ-D13-5, OQ-D13-6, OQ-D13-7, OQ-D13-8, OQ-D13-9, OQ-D13-10, OQ-D13-11, OQ-D13-12, OQ-D13-13, OQ-D13-14, OQ-D13-15). Comment reporting: kind comment first, author fallback on REPORT_INVALID_TARGET; the kind lands in P9-R4 (OQ-D13-1, Owner 2026-10-27). D-ACCENT-FILL-1 applied (accentFill #A94D19).
- D-13 node +d-13 IMPLEMENTED · awaiting review 115, node pointer REVIEW-115 (the brief said 113; 113 = P9-R3, 114 = P9-R4: Owner 2026-10-27, DEV-D13-12); D track pointer already D-13. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-13-20261026/TASK_RECORD_JF027_D13.md (SHA-256 D16E788E862BE86FBA250DEC77967283A0711370B63BA8585F4371D94845EF8D). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 independent review 115 of JF027-D-13 (D track, 2026-10-27)

- Verdict: REPAIR_REQUIRED. D-13 holds on every counted battery at the accepted Platform head (D-13 rows 122/123 with RP1 superseded by the reviewer's RP1b, D-12 48/48, matrix 52/52, R1 25/25, R2 13/13, narrow 24/24, suite 1041/1041, export, frozen, ESLint 0 new, fails-before 14/14 sampled, the R107-1 kill test on the emulator); four P2: D-FIRST-USE-1 not implemented on city walls, two board frames off in structure (profile menu, pending host transfer) and the light-mode video-cover detail illegible at the board's frame-3 state D-13 -> REPAIR_REQUIRED.
- R115-1 (proposed P2): D-FIRST-USE-1 not implemented for walls: an empty city wall prompts a fresh user (FU4)
- R115-2 (proposed P2): Frame 10 profile menu: seven extra legacy entries in two sections vs the board's four (undeclared)
- R115-3 (proposed P2): Frame 21 owner transfer screen in the pending state lacks Tasinir / Tasinmaz, the Stripe line, the deletion note
- R115-4 (proposed P2): Frame 3 at the board state, light, video cover: host row and title 1.16:1 over the hero video layer
- R115-5 (proposed P3): Turkish capitals rendered without the Turkish locale (ICIN, POLITIKASI, KITLE, ISTEGE)
- R115-6 (proposed P3): 26 hard-coded colour literals added in 5 files (scrim duplicated)
- R115-7 (proposed P3): Board detail deviations across 20 frames
- R115-8 (proposed P4): accentFill contrast is 5.58:1, not the 6.40:1 written in tokens, commit and record
- R115-9 (proposed P4): the counted Stream stub imported event-video-stream from b37e1355, not the recorded 5b51c232
- R115-10 (proposed P4): row RP1 encodes the 5b51c232 fallback; RP1b proves the direct kind comment on 0619e58a
- R115-11 (proposed P4): B2 / B8 / B9 / BR4 / X7 are class (a): harness assumptions from planted D-12 data
- R115-12 (proposed P4): device run 3: platform head line and three rows to add
- Open questions: OQ-R115-1: if the profile menu follows spec 7d 14, where do Mesajlar / Arkadaslar / Gruplar / Takip / Taslaklar / Hatirlatmalar live? | OQ-R115-2: D-FIRST-USE-1 vs D-CITY-WALL-1: what may an empty open city wall show before the first attended Event (nothing, or a neutral state line)? | OQ-R115-3: the brief counts 16 device-run-2 defects routed to D-13; the input file at 707AE883 lists 26 in section A - all 26 were checked; confirm the count | OQ-R115-4: R115-4 is proven on the web export; is the native video layer clipped (device run 3 row 31)?
- Next on the D-13 node: D-13-R1: repair of JF027-D-13 at Mobile d12 ecd58d9b (review 115 REPAIR_REQUIRED; repair items R115-1, R115-2, R115-3, R115-4; the P3 items fix-or-carry as rated by the Owner; device run 3 rows per R115-12). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review115-20261027/INDEPENDENT_REVIEW_115.md (SHA-256 B103FE53F104DD60781485D2BFC324580FCE79DBB1495B9288394C42C3CCC98B); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review115-20261027.

# HANDOFF - JF-CLOSE-027 D-13-R1 repaired (D track, Mobile, 2026-10-27)

- Mobile d12 d8e98ad6 = ecd58d9 + 8 commits (0 sub-agents; not pushed): D13R1-FIRST-USE-WALLS 18bc0b65335aeb295f64ac504fb6b89805a5b3d0, D13R1-PROFILE-MENU b00bd4b28ec3aee4d459baa5a7c07e788db944f4, D13R1-TRANSFER-STATE 9372285b34276cdb3fb2d1751061523aaadc2be7, D13R1-HERO-SCRIM d7f51d6a62af94b74c3e43654c99fd68b00b940f, D13R1-TR-UPPERCASE d0e9a754a7ea63fea998de2a0e9cee11a9631f5d, D13R1-TOKENS 5b333790f978753e6680594a642ac72475344c7b, D13R1-FRAME-DETAILS 3e6e683d09cee862533f18f982f3009e23c6d5a1, D13R1-DOC d8e98ad68f7c3338b1933b3824d6ac48938c7e0f.
- Review 115 R115-1..12 addressed; stack d13-* rebuilt on Platform 0619e58a (206), Stream stub on the 0619e58a function. DEVICE_RUN_3.md 69 rows (+9; rows 19 / 31 / 54 / 57 amended; header Platform 0619e58a).
- Proof (counted once): new rows 135/136 (123 D-13 rows with RP1b + 13 R1 rows; FAIL MN8: the row assumed +1 on an existing unread conversation, the badge = server count of unread conversations (1 before, 1 after); page exceptions 0); D-12 48/48; matrix 52/52 (all ui_d10 rows 103/103); R1 25/25; R2 13/13; narrow 24/24; suite worktree 1053/1053 (1041 + 12 new); clean archive HEAD 1040/1053 vs base 1029/1041: base's 12 archive-only calibration failures + 1 new (D13R1-TR-UPPERCASE allow-list test reads git ls-files; no repo in the archive); tsc tsconfig + nodom exit 0; ESLint errors 20 = 20 (same multiset, 0 new); warnings 628 vs 624 (+5: profile.tsx import/first x2, share.tsx import/no-duplicates x2, d13r1.test.mjs no-unused-vars x1; -1 ControlScreen); behaviour counted 8/12 + 3/5 (class (a) B2 B8 B9 BR4 + B1 / BN1 harness fixture missing); NOT_COUNTED after the fixture copy 9/12 + 4/5 = review 115; e2e counted 3/4 x2 (harness error: fixture missing); NOT_COUNTED after the fixture copy 9/10 x2 (X7 class (a)) = review 115; export iOS + Android EXIT 0 (logs/native_export_full.log); frozen clean clone d8e98ad6 yarn 1.22.22 --frozen-lockfile exit 0, lockfile unchanged; expo export android + ios EXIT 0; contrast 28 frames light + dark, 0 failing: body 4.69 (F15 light), accent label 5.58, hero text over video (pixel probe) 4.95 (F01 light; dark 6.52); frames 28/28 PASS (light + dark, pixel probe), 28 side-by-side captures re-taken (captures/); fails-before on ecd58d9: R1 rows 1/13 (FW1, MN1-MN8, TS1, UP1, UP2 FAIL; FW2 the control PASS), frames 1-3 2/3 (F03 FAIL light hero 1.16:1); draft-kill PASS on the emulator (Small_Phone, Android 16 x86_64, release APK of d8e98ad6 sha256 D16D2FD1...): offline typed, kept-on-device strip, force-stop pid gone, relaunch offline restored, 0 server rows, online Continue -> saved, server row status draft.
- 14 declared deviations; OQ-D13R1-1..7 (needs P10: OQ-D13R1-1 (transfer requester name), OQ-D13R1-4 (friend / follow counts read)).
- D-13 node +d-13-r1 REPAIRED · awaiting review 116, node pointer REVIEW-116; D track pointer D-13 (unchanged). Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-13-r1-20261027/TASK_RECORD_JF027_D13_R1.md (SHA-256 A7B3717AC3E304CDB5A23A9F96D975BAA1F691C2170F6911AA8BDAE096C1F371). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 independent review 116 of JF027-D-13-R1 (D track, 2026-10-28)

- Verdict: PASS. D-13-R1 fixes the four review-115 P2s (fresh-user wall neutral line, the board's four-entry profile menu with the six moved entries reachable and the badge, the owner transfer screen in the pending state, the hero over the video cover at 18.13 / 15.55 at the board's state, also on the emulator) and the P3/P4 items, on every counted battery at the accepted Platform head with the fixture present; open items are P3 (two declared R115-7 reasons that do not hold, two R115-7 items not shown at the board's state, new detail deviations on frames 21 / 24, the carried archive test and warnings) and P4 notes. D-13 -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R116-1 (proposed P3): R115-7 declared 'Keşfet header keeps its pills (D-LEGACY-KEEP-1)': the ruling covers the Event detail prev/next pills, not the Keşfet header (frame 15)
- R116-2 (proposed P3): R115-7 declared 'module sub-lines (no per-module read)': the reads exist in the client (poll, checklist, votes, gallery); frames 24/25
- R116-3 (proposed P3): R115-7 remaining, undeclared: F17 current-city row and F24 'QR Tara' first action not shown at the board's state
- R116-4 (proposed P3): New detail deviations at frames now structurally right: frame 21 copy/hierarchy; frame 24 'Kapak ve poster' row absent
- R116-5 (proposed P3): Carried per Step 0: archive-suite test depends on git ls-files; ESLint +5 warnings (0 new errors) - OQ-D13R1-7
- R116-6 (proposed P4): MN8 is a row defect: the envelope badge counts conversations (MB1: two unread conversations -> 2; a 2nd message -> 2)
- R116-7 (proposed P4): Harness deviation: the implementer's counted behaviour/e2e ran without cover.jpg; with it: 9/12 + 4/5, 9/10 x2, class (a) only
- R116-8 (proposed P4): Counted D-12-R2 12/13: C5 failed on the web capture stand-in as in D-13's counted final run; NOT_COUNTED rerun 13/13
- R116-9 (proposed P4): Native hero legible at the board's state (18.13); on the AVD the 120 px strip is a blank grey fill and the video draws black
- R116-10 (proposed P4): Web hero collapse transition: title passes under the nav buttons, host row fades (avatar initial 2.44 mid-fade); board state 18.13/15.55
- R116-11 (proposed P4): Record/harness notes: 'hero dark 6.52' is F01 (frames 1-3 min 5.81); frame 2's board state not in the frames group (reviewer FR2 capture)
- R116-12 (proposed P4): MessagesListScreen.tsx:84 name initial uses toLocaleUpperCase() without a locale (pre-existing)
- Open questions: OQ-R116-1: frame 21 copy - the board's compact Taşınır / Taşınmaz + 'Devri geri al' link, or the shipped lists + 'Transferi İptal Et' (R116-4)? | OQ-R116-2: Keşfet header - the board's 'Keşfet · <place> · <radius>' or a ruling that keeps the Etkinlikler / Mekanlar segment (R116-1)? | OQ-R116-3: management page module sub-lines - wire the existing per-module reads, or accept without (R116-2, OQ-D13R1-2)? | OQ-R116-4: device run 3 row 31 - add 'the cover is drawn in the 120 px strip' to the expected result (R116-9)?
- Next on the D-13 node: D-13-ACCEPT: Owner acceptance of JF027-D-13 at Mobile d12 d8e98ad6 (review 116 PASS: D-13-R1 fixes the four review-115 P2s (fresh-user wall neutral line, the board's four-entry profile menu with the six moved entries reachable and the badge, the owner transfer screen in the pending state, the hero over the video cover at 18.13 / 15.55 at the board's state, also on the emulator) and the P3/P4 items, on every counted battery at the accepted Platform head with the fixture present; open items are P3 (two declared R115-7 reasons that do not hold, two R115-7 items not shown at the board's state, new detail deviations on frames 21 / 24, the carried archive test and warnings) and P4 notes.). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review116-20261028/INDEPENDENT_REVIEW_116.md (SHA-256 72B49CE7356848962CCF7960D5CD578B6544B7D0FBADD869A6680629BB4D9E42); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review116-20261028.

# HANDOFF - JF-CLOSE-027 STORE-READY implemented (D track, Mobile, 2026-10-28)

- Mobile d12 50de21ea = d8e98ad6 + 10 commits (0 sub-agents; not pushed): SR-LEGAL-LINKS f7417e33fff3ceb7688025da60f7b79372582b67, SR-312G 219f4b8bd9ab2903ef4af05a222eebd765076985, SR-PERMISSIONS 3c2b00381ae96e32d8db09ef31d62c9576a9a08b, SR-TABLET-OFF b3feac901cc0c224fd5bdc8f75de8e242c94cd90, SR-STORE-IDS b5692097b8a1a43edf0513cfcc8374752f52d13c, SR-COPY-RETENTION f44158cd6c8ad532a5443e51abe76bcc64aa9c5d, SR-SWITCH-GUARD a5cce97f4f01da056192f097b9108035977ab9f6, SR-ANDROID-PERMS-PROOF 22578d7ab2c1b0495df2644ffccf78cfb11b582f, SR-D13-POLISH 34e18371cb72ed6c940cd1da100b401ef86ede3b, SR-DOC 50de21ea5c54c4c0bf371998a14f72a01a7806fe.
- Legal links (Web pages, Settings Yasal + Destek, sign-up), 312g (paid only), permissions x4 / 7 blocked, tablet off, EAS secret name, retention key, switch guard, aapt / plist proof, R116-1..5. DEVICE_RUN_3.md rows 70-81 added (12).
- Proof (counted once): ui_sr 12/12 (ui_d13 group sr, counted chain final); D-13 ui_d13 147/148 = D-13-R1's 135/136 (same single MN8 FAIL, D-13-R1 record 6.1) + SR 12/12; page exceptions 0; D-12 ui_d12 48/48 after H-SR-10 (counted chain 47/48: AGE1 read the removed in-app /terms; re-run ui_d12_final_hsr10); fails-before 4/4 at d8e98ad6 (items 1-2: SR1..SR6 FAIL, ui 6/12; items 3-4: config + permissions_base); ESLint errors 20 = base 20 (identical multiset); warnings 622 vs 628 (added 0, removed 6); locales 4/4 (LANG + SR_TESTS 24/24); permissions android expected 11/11, blocked 7/7 absent (aapt, debug APK x86_64); ios 6 keys x 4 = 24, no NSMicrophone / NSReminders / NSLocationAlways (introspected); frozen yarn --frozen-lockfile exit 0, lock unchanged; expo export android + ios EXIT=0, clone clean.
- Checklist restated: READY 59 · PLACEHOLDER 3 · MISSING 10 · OWNER 53 · LAWYER 12. 15 declared deviations; OQ-SR-1..9.
- STORE-READY node +done IMPLEMENTED · awaiting review 117, node pointer REVIEW-117; track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/store-ready-20261028/TASK_RECORD_JF027_STORE_READY.md (SHA-256 D05D51358C995CF87BB0264885311F7D0771F5FFD4899882D76D26F14E248830). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 RECORDS-3 (records session, 2026-10-28)

D-13 + D-13-R1 are ACCEPTED (Owner) at Mobile d12 `d8e98ad6` (review 116 PASS; D-G6-MINIMUMS-19: Mobile d8e98ad6, Platform 0619e58a and Web d32e64f7 unchanged). Recorded: D-R115-RATINGS, D-OQ-R115-1..4, D-R116-RATINGS, D-LEGAL-EMBED-1, D-OQ-SR-1, H-SR-10, D-AREA-EDITOR-1, D-SDE-E-1..3, SRP-11 = Resend; D-OQ-R116-1..4 PENDING. Heads in docs/reference/HEADS.md; legal-final hashes in LEGAL_FINAL.md (12 files, texts not copied); LAWYER_QUESTIONS.md has question 6 only (1-5 NOT_FOUND, Owner to supply). **Next:** review 117 (STORE-READY 50de21ea) -> STORE-READY-ACCEPT -> build 35 + device run 3; S-PW-R3 -> review 118 -> S-PW-R3-ACCEPT; S-OPS-2 -> Packet C. PRODUCTION NOT_APPLIED for migrations 121–206.

# HANDOFF - JF-CLOSE-027 S-PW-R3 implemented (S-PW track, Web, 2026-10-28)

- Web spw 91d34f32 = d32e64f7 + 20 commits (0 sub-agents; not pushed) on the spw-* stack at Platform p8 163fddd9 (204; worlds rebuilt on the V4 chain).
- Delivered: S-PW-R3 complete: legal final, flag read + commerce gate, Dashboard alignment, marketing home W4/W5, entry W6 + real 404, legacy pages on tokens, W1/W2 split, the old /{lang} URLs, review-109 items, PC-WEB-1 checklist; + SPW3-ICON-FIX and SPW3-REDIRECTS-FIX (Owner-ruled overruns).
- Proof: counted on the clean clone of 91d34f3: dashboard tsc 0 / vitest 1028+11 / node 686/687, web tsc 0 / node 148 (+2 skipped) with 3 CRLF-fragile assertions failing on the autocrlf checkout (LF: all pass); legal gate pass / draft fails; parity x4; flag off -> 0 commerce surfaces, on -> back; free Event hazir; 13/80; profile round-trip; contrast all >= need except the declared danger button (3.39 / 4.27); no third-party; Lighthouse 100 / 100 / 96; wrangler: unknown 404, families 200; lang 4/4; fails-before 12/12.
- Open: OQ-SPW3-4, OQ-SPW3-10, OQ-SPW3-11; carried HOST-PROFILE-READ-1, badges / live 404 / router at PC-WEB-1. Next for S-PW: REVIEW-118. Track / global pointers unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pw-r3-20261028/TASK_RECORD_JF027_S_PW_R3.md (SHA-256 5E34D22BFA0023F3076D7D1D0D6B6A389A57047A034392A87DC30CA8735C0059). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 independent review 118 of JF027-S-PW-R3 (S-PW track, 2026-10-28)

- Verdict: REPAIR_REQUIRED. P1 0, P2 4 (R118-1 danger-button contrast = OQ-SPW3-12; R118-2 R109-1 not fixed in the real sign-up path; R118-3 Event-manager web publish still reachable; R118-4 Plus Jakarta Sans never applied), P3 4, P4 4 S-PW -> REPAIR_REQUIRED.
- R118-1 (proposed P2): OQ-SPW3-12: 'Kurulumu duzelt' danger button 3.39 light / 4.27 dark on /host, 8 rows (4 per mode)
- R118-2 (proposed P2): R109-1 not fixed: supabase-js drops GoTrue's 500 body, the age refusal still reads 'Sunucu yanit vermedi'; the test is source-only
- R118-3 (proposed P2): DI-3 incomplete: the Event-manager workspace /staff/event/:id still publishes from the web (reproduced: 204, Event published)
- R118-4 (proposed P2): Plus Jakarta Sans shipped but never applied: index.css body rule wins in the bundle; the public site renders in system-ui
- R118-5 (proposed P3): DI-2: no tab lit (no aria-current) on content / analytics / gallery / poll / checklist
- R118-6 (proposed P3): W-09: 44 locale values x4 keep emoji, 30 on launch-visible host surfaces (attendees, staff, invites, scanner, venue categories)
- R118-7 (proposed P3): undefined CSS variable --danger remains (EventActionCluster); 'undefined vars 0' was a fixed-list check
- R118-8 (proposed P3): OQ-SPW3-13: 3 CRLF-fragile assertions; product unaffected (verified on the CRLF-built dist)
- R118-9 (proposed P4): identity SSR ignores ?lang (Accept-Language only), unlike / and the W1/W2 client
- R118-10 (proposed P4): wrangler: entry.test row hard-codes port 5949; soft 404 below route families; stop the node tree
- R118-11 (proposed P4): legal notes for the lawyer: IT-Recht credit as plain text, Sie-form in the app policy push section, KVKK no longer named
- R118-12 (proposed P4): record accuracy: measure variant (no row changes), 3 vs 4 controls, ImageUploadZone strip, preview purchase line, 5 bridge claims not held
- Open questions: OQ-R118-1: R109-1 fix route - Web only (refuse on the client when the UTC date also says under 16; or read the 500 body) or Platform (a 4xx / structured refusal from the age trigger)? Reviewer: Web, stricter-of-both dates. | OQ-R118-2: the Event-manager publish tab - remove it per DI-3 (replace with 'Uygulamada yayinla') or rule it an exception? Reviewer: remove. | OQ-R118-3: admission-ticket wording with paid ticketing off ('Bilet Kodu' on attendees, the analytics 'bilet' charts) - keep (free tickets exist) or reword? Reviewer: keep.
- Next on the S-PW node: S-PW-R3-R1: repair of JF027-S-PW-R3 (review 118 REPAIR_REQUIRED: P1 0, P2 4 (R118-1 danger-button contrast = OQ-SPW3-12; R118-2 R109-1 not fixed in the real sign-up path; R118-3 Event-manager web publish still reachable; R118-4 Plus Jakarta Sans never applied), P3 4, P4 4); the Owner rates R118-1..12 and answers OQ-R118-1..3. PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review118-20261028/INDEPENDENT_REVIEW_118.md (SHA-256 2B32F525A19848504E8AAFA6F4D1AC0854C9E081A6262062A215B99C06B9387C); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review118-20261028.

# HANDOFF - JF-CLOSE-027 S-PW-R3-R1 repaired (S-PW track, Web, 2026-10-28)

- Web spw d1d42249 = 91d34f3 + 8 commits (0 sub-agents; not pushed) on the spw-* stack at Platform p9 0619e58a (206; world r3s).
- Delivered: S-PW-R3-R1: --danger tokens + a real CSS-var scan, client age refusal by local and UTC date, no web publish anywhere (Event-manager tab -> Uygulamada yayinla), Plus Jakarta Sans applied, active Event tab + aria-current, emoji-free host locale values, CRLF-safe tests, identity ?lang, wrangler port env.
- Proof: counted on the autocrlf clean clone of d1d4224: dashboard tsc 0 / node 697 pass 0 fail / vitest 1038+11, web tsc 0 / node 152 pass 0 fail; legal gate pass / draft fails; parity x4; flows 12/12, AGE 4/4, STAFF 5/5; contrast all >= need (danger 5.66 / 5.64; R109 0 below); Lighthouse 100 / 100 / 96; fails-before 8/8 + browser.
- Open: OQ-SPW3R1-1, OQ-SPW3R1-2; carried AUTH-AGE-STATUS-1, HOST-PROFILE-READ-1, R118-10b / badges / router at PC-WEB-1, R118-11 to the lawyer. Next for S-PW: REVIEW-120. Track / global pointers unchanged.
- Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/s-pw-r3-r1-20261028/TASK_RECORD_JF027_S_PW_R3_R1.md (SHA-256 6979F6E114E6B0B7D3A685174DD148E4B019FCC1221DD14FB7B2E890B2A707BA). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 independent review 117 of JF027-STORE-READY (D track, 2026-10-28)

- Verdict: REPAIR_REQUIRED. STORE-READY delivers the legal links (4 pages x 4 languages, Settings Yasal + Destek, drafts removed), the 312g notice verbatim x4 on paid baskets, the iOS purpose strings 30/30 with no forbidden key, Android blocked 7/7 with the own aapt equal to the expected 11, tablet off, the google-services guard and the D-13 polish, on every counted battery at the expected figures; repair items are the seat-picker route that draws the paid checkout with paid ticketing off (R117-1, filed by the implementer as OQ-SR-3), the Android 12-and-older viewer save broken by the SRP-9 storage block (R117-2, Owner decision) and checklist G-04 restated READY before its build-35 aapt (R117-3); P3: the cover sub-line query names a missing column (R117-4), host ticket management shows paid prices with the switch off (R117-5). STORE-READY -> REPAIR_REQUIRED.
- R117-1 (proposed P2): Switch guard: /event/<id>/seat-picker with a paid basket line draws the paid summary (EUR 35, Stripe, 312g notice, '€35 öde') with paid ticketing off; reachable by route / deep link (OQ-SR-3 is a failure)
- R117-2 (proposed P2): SRP-9 storage block: viewer 'Kaydet' requests READ_EXTERNAL_STORAGE on Android <= 12 (expo-media-library 18.2.1), undeclared -> never granted; Owner decision before build 35 (code-level)
- R117-3 (proposed P2): Checklist G-04 restated READY although its own check is aapt dump permissions on build 35 (OQ-SR-9); READY sample 9/10
- R117-4 (proposed P3): R116-4 frame 24: 'Kapak ve poster' sub-line never renders - readCoverSub selects events.poster_image_path (no such column) -> HTTP 400; record claims 'Video · 0:22'
- R117-5 (proposed P3): Host 'Bilet satışı' management lists paid prices (EUR 35.00 / 20.00) with paid ticketing off (OQ-R117-1)
- R117-6 (proposed P4): Record cites Web 00ef5c7 as the 312g copy source instead of d32e64f7 (text identical at both)
- R117-7 (proposed P4): History rewrite (commit 7 amended, commit 8 cherry-picked) and commit 5's no-undef ESLint error fixed in commit 9; declared, net delta 0
- R117-8 (proposed P4): Declared carries: MN8 (D-13 147/148); iOS evidence class expo-config (prebuild refused on Windows)
- Open questions: OQ-R117-1: at a free launch, should host ticket management hide price fields / existing paid products, or is it Dashboard-only (R117-5)? | OQ-R117-2: R117-2 remedy - storage permissions with maxSdkVersion 32, a save path without them on <= 32, or accept 'Kaydet' off on Android <= 12; and an Android <= 12 device on device row 74?
- Next on the STORE-READY node: STORE-READY-R1: repair of JF027-STORE-READY at Mobile 50de21ea (review 117 REPAIR_REQUIRED; repair items R117-1, R117-2, R117-3; the P3 items fix-or-carry as rated by the Owner). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review117-20261028/INDEPENDENT_REVIEW_117.md (SHA-256 9D4FA789C9A14BE89CE3666DE3BF0641558502A9504685895D6D76AB1D1E2E45); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review117-20261028.

# HANDOFF - JF-CLOSE-027 independent review 120 of JF027-S-PW-R3-R1 (S-PW track, 2026-10-28)

- Verdict: PASS. P1 0, P2 0, P3 1 (R120-1: 4 of the 16 'launch-hidden' emoji values x4 render on the semi_pro venue Media / Services pages with the switch off), P4 4; R118-1..12 repaired or carried as declared S-PW -> VERIFIED_BY_INDEPENDENT_REVIEW_AWAITING_OWNER_ACCEPTANCE.
- R120-1 (proposed P3): OQ-SPW3R1-2: media.title / coverSection / gallerySection + offerings.title (x4) render emoji with the switch off on the semi_pro venue Media / Services pages (SemiProGuard only, sidebar-linked)
- R120-2 (proposed P4): Sidebar language selector renders flag emoji (regional indicators) on every host page; the W-09 scans cannot see them (predates d32e64f7)
- R120-3 (proposed P4): OQ-SPW3R1-1 confirmed: /login -> central login Lighthouse 96 (target-size)
- R120-4 (proposed P4): Record accuracy / residue: 16 = 13 emoji + 3 check marks; Kurulumu duzelt 4 per mode (not 3); R118-12 carried without a named target; dead publish type / label scaffolding in EventCreatePage / EventDetailPage (no mutation)
- R120-5 (proposed P4): DEV-SPW3R1-5 confirmed: spwr1-signup-age.test.mjs fails under TZ UTC+13 / UTC+14 (local-noon fixture); product correct
- Open questions: OQ-R120-1: R120-1 - de-emoji the 4 media / offerings values x4 now (extend the W-09 locale row) or carry to PAYMENTS-ON with a ruling that the semi_pro venue Media / Services pages are out of the launch scope? | OQ-R120-2: R120-2 - are the sidebar language flags emoji under W-09 / the boards (replace with text codes) or allowed?
- Next on the S-PW node: S-PW-R3-ACCEPT: Owner acceptance of JF027-S-PW-R3 (+ S-PW-R3-R1) at Web spw d1d42249 (review 120 PASS: P1 0, P2 0, P3 1 (R120-1: 4 of the 16 'launch-hidden' emoji values x4 render on the semi_pro venue Media / Services pages with the switch off), P4 4; R118-1..12 repaired or carried as declared) = Packet C Web head. PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review120-20261028/INDEPENDENT_REVIEW_120.md (SHA-256 6DFB7F91EEB8CBBA91B979D9A3F900FFF74D339A93280829A44B2361C271ECCE); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review120-20261028.

# HANDOFF - JF-CLOSE-027 D-14 implemented (D track, Mobile, 2026-10-28)

- Mobile d12 b0ef6042 = 50de21ea + 5 commits (0 sub-agents; not pushed): D14-STORE 4c5fa373293f020ca8a611a5ac158f09cc240286, D14-SCREEN 597e8a6c55ec9308ae237cb570d1c503d3ae75b5, D14-KESFET f6ad17f006d9ac4c26f1c5231199c163baff46de, D14-SETTINGS 018d353875860840835e9ff89dfabb1b0a8ad1c9, D14-DOC b0ef6042ba49df54b96bbcbaee236e2ec2ccdfee.
- D-INTERESTS-1 (pending-record, RECORDS-4): interests screen once after the profile step (Atla = all, Devam >= 1, back = Atla); device key per user; Keşfet default filter = the stored groups; filter-sheet and Settings rows into the edit mode (Kaydet / Tümü). DEVICE_RUN_3.md rows 82-89 added (8).
- Proof (counted once): ui_d14 13/13 (ui_d13 group d14, counted chain final; page exceptions 0); D-13 ui_d13 147/148 = STORE-READY's (same single MN8 FAIL, D-13-R1 record 6.1); page exceptions 0 (ui_sr 12/12 (ui_d13 group sr)); fails-before 2/2 at 50de21ea (ui 2/13: commit 2 rows D14_1 1b 2 3 5 FAIL, commit 3 rows D14_6..9 FAIL, D14_10 12 FAIL; guards D14_4 D14_11 pass at base); ESLint errors 20 = base 20 (identical multiset); warnings 622 = 622 (added 0); locales 4/4 (LANG 23/23 + d14 parity tr/en/de/es); frozen yarn --frozen-lockfile exit 0, lock unchanged; expo export android + ios EXIT=0, clone clean; export native export 0 files differing; chip contrast min 5.58 (selected 5.58 light/dark; unselected 16.78 light, 14.20 dark; chips 44 px).
- 16 declared deviations; OQ-D14-1..7.
- New node D-14 +done IMPLEMENTED · awaiting review 119, pointer REVIEW-119; STORE-READY / D-13 node pointers and track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-14-20261028/TASK_RECORD_JF027_D14.md (SHA-256 06FDAC6A77FE1A739A03E5E49BBFF7E72AE533C35B59EFB5E9827150D1583F64). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 independent review 119 of JF027-D-14 (D track, 2026-10-28)

- Verdict: REPAIR_REQUIRED. D-14 delivers the first-run interests screen once after the profile step (existing accounts not shown; legacy incomplete profile shown once as declared), the 13 groups byte-equal to event_types_v1 with no auto-select, the Devam gate, Atla writing nothing, the device-only per-user key with no server write, the Keşfet default with the sheet row (3/13) and Tümü, 6/6 unaffected surfaces, copy x4 and rule 8's layout with chip contrast 5.58 min, on every counted battery at the expected figures (D-13 146/148: MN8 + PU2 timing); the repair item is the row-1 group chip outside the preference, which is highlighted while the list keeps the preference's Events (R119-1, OQ-D14-1 described inaccurately); P3: account deletion leaves the interests keys (R119-2). D-14 -> REPAIR_REQUIRED.
- R119-1 (proposed P2): Keşfet row-1 group chip outside the stored preference is highlighted but the list keeps the preference's types (p_types 20, lists E1/E5 under 'Gece hayatı'); OQ-D14-1 says 'shows nothing'
- R119-2 (proposed P3): Account deletion local reset (deletionSensitiveStorageKeys) leaves jf.interests.v1.<uid> and jf.interests.shown.<uid> on the device
- R119-3 (proposed P4): Interests save / Tümü: a storage rejection escapes onPress unhandled, no feedback (code reading)
- R119-4 (proposed P4): Edit mode without a preference: header (13/13) with 0 chips selected (OQ-D14-3)
- R119-5 (proposed P4): Commit 2 amended before review (fixup + autosquash, unpushed; message names only beforeRemove); declared
- R119-6 (proposed P4): Implementer rowed unaffected surfaces 5/5 (no invite, no host surfaces); reviewer rows 6/6 PASS
- R119-7 (proposed P4): No D-14 file overlaps a review-117 finding (OQ-D14-7, no rebase)
- R119-8 (proposed P4): Reviewer counted ui_d13 PU2 FAIL = blank first paint at 800 ms (timing; D-14 touches no purchase/boot file; NOT_COUNTED diagnostic 2/2 PASS); D-13 146/148
- Open questions: OQ-R119-1: R119-1 remedy - a row-1 group pick overrides the preference-derived Türler for the session, or row 1 follows the preference? | OQ-R119-2: R119-2 - add the two interests keys to the deletion reset now, or carry to the deletion-retention closeout?
- Next on the D-14 node: D-14-R1: repair of JF027-D-14 at Mobile b0ef6042 (review 119 REPAIR_REQUIRED; repair items R119-1; the P3 items fix-or-carry as rated by the Owner). PRODUCTION NOT_APPLIED for migrations 121-206.
- Report: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review119-20261028/INDEPENDENT_REVIEW_119.md (SHA-256 6DE884404D26567B0AA6B4589C6C437B3C74D42C19BEB834F11E751B033272AB); evidence C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/review119-20261028.

# HANDOFF - JF-CLOSE-027 STORE-READY-R1 repaired (D track, Mobile, 2026-10-28)

- Mobile d12 4bb5d821 = b0ef6042 (D-14 head) + 6 commits (0 sub-agents; not pushed): SRR1-SEAT-PICKER-GATE a1452a70d9dcf82e94d02df6958a2d96efc2d6a8, SRR1-STORAGE-MAXSDK 80131d73f4aca9fa2f704307c59b1bd4f2970dc3, SRR1-HOST-TICKETS-GATE da9fad7f4c691bc2747a9288b87b41240821da70, SRR1-POSTER-SUBLINE 6a50b1a7d79eff8e575934707721585569e55b2c, SRR1-P4 a83497dfe749a678a99edf04a599d48b33d13005, SRR1-DOC 4bb5d821df5aba208924844edb38e848fbedce9b.
- R117-1 purchase routes gated; R117-2 storage pair maxSdkVersion 32 (5 blocked); R117-3 G-04 PLACEHOLDER; R117-4 cover sub-line; R117-5 host tickets free-only with the switch off; R117-6 fixed, R117-7/-8 carried; OQ-R117-2 done.
- Proof (counted once): ui_sr 12/12 (SR rows of the ui_d13 battery); reviewer rows 19/19 (review 117 rows ported, group r117; RSG1 and RF24b now pass); srr1 10/10 (group srr1; with r117 29/29, page exceptions 0); ui_d14 13/13 unchanged; D-13 ui_d13 147/148 (MN8 only, carried); page exceptions 0; fails-before 3/3 commits (1, 3, 4) at b0ef6042: srr1 4/10 at base; commit 2 by aapt (base FAIL); aapt HEAD PASS (11/11 + pair maxSdk 32 x2 + blocked 5/5 absent; iOS PASS); base b0ef6042 FAIL by design (pair 0/2); API 36 PASS (no storage prompt, saved, MediaStore 0 -> 1; not requested per dumpsys); API 31 not run (system image install refused in this session; declared, device run 3 row 90); checklist READY 58 PLACEHOLDER 4 MISSING 10 OWNER 53 LAWYER 12 (G-04 -> PLACEHOLDER).
- 19 declared deviations; OQ-SRR1-1..7.
- STORE-READY node +store-ready-r1 REPAIRED · awaiting review 121, pointer REVIEW-121; D-14 node and track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/store-ready-r1-20261028/TASK_RECORD_JF027_STORE_READY_R1.md (SHA-256 510D8D8A7AB269C29D22CEC309B8DACE4807A988311E4FC913AE7F22F37062C6). PRODUCTION NOT_APPLIED for migrations 121-206.

# HANDOFF - JF-CLOSE-027 D-14-R1 repaired (D track, Mobile, 2026-10-28)

- Mobile d12 2863d382 = 4bb5d821 (STORE-READY-R1 head) + 4 commits (0 sub-agents; not pushed): D14R1-FILTER-STATE 8c12aaf1eb57abcad42cfd1890c7b153721a221e, D14R1-DELETE-KEYS fe00fb97f5c7ab931e21f87ea774ff482802bfe4, D14R1-P4 4eb9d3653300e4004e3a9d838c45b10108b69de0, D14R1-DOC 2863d3820c1372a95568bb70ed7f96b729c5b7b3.
- R119-1 rule 4a (a row-1 chip over the preference default = that group alone; the sheet row resets to the preference); R119-2 deletion clears both interests keys, sign-out keeps them; R119-3 "Kaydedilemedi" toast; R119-4 0/13 header and "· Tümü" row; R119-5..8 notes; 6th surface row.
- Proof (counted once, alone): ui_d14 13/13 (D14_9 / D14_12 read 'İlgi alanlarım · Tümü' per R119-4, H-D14R1-2); reviewer rows 11/11 (review 119 rows ported, group r119; R119_9 header (0/13) per R119-4; R119_10 recorded the old OQ-D14-1 behaviour and now reads the rule-4a result); d14r1 8/8 (group d14r1; with r119 19/19, page exceptions 0); ui_sr 12/12 (SR rows of the ui_d13 battery) unchanged; SRR1 rows r117 + srr1 29/29 unchanged, page exceptions 0; D-13 ui_d13 147/148 (MN8 only, carried; PU2 PASS); page exceptions 0; fails-before commits 1-2 at 4bb5d821: d14r1 rows 2/8 at base (D14R1_1, 2, 3 (commit 1), 4 (commit 2), 6, 7 (commit 3) FAIL; guards D14R1_5, 8 pass; base page exceptions 2 = the planted storage errors uncaught); units base 1/9 (only the DELETE-2 guard), head 9/9.
- 16 declared deviations; OQ-D14R1-1..6.
- D-14 node +d-14-r1 REPAIRED · awaiting review 122, pointer REVIEW-122; STORE-READY node and track pointers unchanged. Record: C:/dev/joinfolk-evidence/joinfolk-v3-master-closure-audit/JF-CLOSE-027/d-14-r1-20261028/TASK_RECORD_JF027_D14_R1.md (SHA-256 2B78C33260A53FF052846BC44386C39D6670D2D4EC9789EEEB93F5F247009178). PRODUCTION NOT_APPLIED for migrations 121-206.
