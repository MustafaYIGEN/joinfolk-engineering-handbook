# Repository Topology and Source of Truth

## 1. Metadata

- Status: Draft
- Version: 0.1
- Owner: Mustafa / JoinFolk
- Last reviewed: TBD
- Source confidence: local workspace structure and committed handbook workflow
- canonical: false
- Governance status: Proposed source-of-truth map
- Implementation status: Not authorized
- Production mutation status: Not executed
- Legal status: Engineering governance only; not legal advice

## 2. Purpose

This document defines the repository/workspace topology used by JoinFolk handbook, audits, decisions, patch plans, and implementation planning.

The purpose is to prevent confusion between:

- Handbook governance artifacts.
- Product source repositories.
- Supabase/migration source roots.
- Web/dashboard source roots.
- Backup/non-canonical roots.
- Temporary context files.

This is not implementation.

This does not authorize source changes.

This does not authorize SQL.

This does not authorize migration creation.

This does not authorize production access.

This does not authorize Supabase CLI.

## 3. Repository Alias Map

| Alias | Local workspace name | Canonical role | May be used as audit evidence? | May be modified by handbook tasks? | Notes |
|---|---|---|---|---|---|
| [handbook] | joinfolk-engineering-handbook | Governance / audits / decisions / patch plans / status source of truth | Yes | Yes, documentation only | Canonical handbook repo. |
| [hostos] | hostos | Mobile app + Supabase/migrations/backend source root | Yes, read-only unless explicit implementation task | No during handbook tasks | Product/source evidence root. |
| [joinfolk-web] | joinfolk-web | Web/dashboard source root | Yes, read-only unless explicit implementation task | No during handbook tasks | Product/source evidence root. |
| [joinfolk-web-backups] | joinfolk-web-backups | Backup/non-canonical historical copy | Usually no; only if explicitly approved for comparison | No | Must not override canonical source. |
| [.vscode] | .vscode | Local tooling/editor configuration | No, except tooling context | No | Not product truth. |
| [tmp-context] | tmp_context_files.txt | Temporary context file | No, unless explicitly referenced | No | Non-canonical temporary artifact. |

## 4. Canonical Source Rules

- [handbook] is canonical for governance, audits, decisions, patch plans, status gates, readiness reports, and evidence classification.
- [hostos] is canonical for mobile/Supabase/migration/backend source evidence when local source review is approved.
- [joinfolk-web] is canonical for web/dashboard source evidence when local source review is approved.
- [joinfolk-web-backups] is not canonical unless a separate comparison task explicitly authorizes it.
- Temporary files are never canonical.
- Production remains separate from local source and must not be inferred from local evidence unless explicitly production-verified.

## 5. Evidence Classification Rules

| Evidence label | Meaning | Example use | Claim boundary |
|---|---|---|---|
| Handbook evidence | Evidence from [handbook] docs | decisions, audits, patch plans | Governance truth, not runtime proof. |
| Local source evidence | Evidence from [hostos] or [joinfolk-web] source | call-site or migration review | Local-only; production not verified. |
| Local migration evidence | Evidence from [hostos] migrations | function definition or grant history | Local-only unless production parity verified. |
| Production metadata evidence | Approved read-only sanitized production metadata | exact grants/proconfig/schema state | Requires owner-approved gate. |
| Runtime behavior evidence | Manual/app/dashboard behavior observation | feature works/fails by role/lifecycle/city | Requires test record. |
| Backup evidence | Evidence from backup roots | historical comparison only | Non-canonical unless explicitly approved. |

## 6. Path Reference Convention

Future handbook documents should use aliases:

- [handbook]/...
- [hostos]/...
- [joinfolk-web]/...
- [joinfolk-web-backups]/...

Avoid absolute local paths in committed handbook documents.

Do not include hostnames, full project refs, connection strings, credentials, or secret-bearing paths.

Storage object names and storage object paths must not be committed unless a separate privacy-safe policy explicitly allows it.

## 7. Modification Rules by Root

| Root | Default permission during handbook workflow | Modification allowed only when |
|---|---|---|
| [handbook] | documentation edits allowed | within requested docs/audit/decision/patch/status scope. |
| [hostos] | read-only evidence source | explicit implementation task approved. |
| [joinfolk-web] | read-only evidence source | explicit implementation task approved. |
| [joinfolk-web-backups] | no modification | almost never; only explicit backup maintenance task. |
| [.vscode] | no modification | explicit tooling task. |
| [tmp-context] | no canonical modification | temporary local context only. |

## 8. Relationship to SecurityDefiner Workstream

The SecurityDefiner/function grant workstream uses:

- [handbook] for decisions, patch plans, status gates, and reports.
- [hostos] for local Supabase migration evidence.
- [joinfolk-web] for local web/dashboard call-site evidence.
- Production metadata only after an explicit approval gate.
- Local evidence must be labeled as local-only and not production-verified.

Current chain:

- `09_Decisions/SecurityDefinerAndFunctionGrantHardeningDecision.md`
- `08_PatchPlans/SecurityDefinerAndFunctionGrantHardeningPatchPlan.md`
- `00_Status/SecurityDefinerFunctionGrantHardeningOwnerReviewGate.md`
- `07_Audits/SecurityDefinerFunctionGrantInventoryClassification.md`
- `00_Status/SecurityDefinerFunctionGrantClassificationCompletenessReview.md`
- `08_PatchPlans/SecurityDefinerFunctionGrantMetadataCollectionPlan.md`
- `00_Status/SecurityDefinerFunctionGrantMetadataCollectionApprovalGate.md`
- `07_Audits/SecurityDefinerFunctionGrantCollectedMetadataReport.md`

## 9. Relationship to Feature Runtime Audits

Future feature/runtime completeness audits, such as Memory Wall city-specific behavior, should use:

- [handbook] for expected product/security/lifecycle rules.
- [hostos] and [joinfolk-web] for local implementation/call-site evidence.
- Runtime/manual test records for actual behavior.
- Production metadata only after explicit approval where needed.

Local source evidence can explain likely causes.

Runtime behavior evidence is required to claim a feature works or fails in production.

City-specific behavior must not be inferred from code alone.

## 10. Non-Canonical / Blocked Sources

- Backup folders unless explicitly approved.
- Temporary files.
- Screenshots alone without text/context.
- Private production data.
- Secrets or credentials.
- Storage object paths.
- Payload dumps.
- Unreviewed AI output.
- Unstaged/uncommitted source changes outside requested scope.

## 11. Future Use Requirements

Before future audit or patch work, the assistant/operator should identify:

- Which root is being read.
- Whether the root is canonical for the task.
- Whether evidence is handbook, local source, local migration, production metadata, runtime, or backup evidence.
- Whether the output claims production truth or only local evidence.
- Whether a status gate is required before execution.

## 12. Risk Position

Repository topology confusion can create false implementation assumptions.

Local evidence must not be treated as production proof.

Backup evidence must not override canonical source.

Production claims require explicit production evidence.

This document reduces process risk but does not itself make the platform launch-ready.

## 13. Implementation Authorization Status

Implementation remains not authorized.

No source change, SQL, migration, production mutation, Supabase CLI action, dashboard action, verification query, RPC invocation, metadata collection execution, or deployment action is authorized by this topology document.

A separate owner-approved implementation prompt is required for any app/dashboard/mobile/web/backend/Supabase source modification.

## 14. Explicitly Blocked Claims

- Do not claim production safe.
- Do not claim production unsafe as final conclusion.
- Do not claim launch-ready.
- Do not claim security hardened.
- Do not claim repository parity with production.
- Do not claim backups are canonical.
- Do not claim local source evidence proves production behavior.
- Do not claim implementation authorized.

## 15. No-Modification Confirmation

- No application code was modified.
- No dashboard/mobile/web code was modified.
- No Supabase tree was modified.
- No SQL or migration was created.
- No production connection was made.
- No production mutation was executed.
- Supabase CLI was not run.
- No dashboard action was performed.
- No verification query was executed.
- No RPC/function was invoked.
- No private rows were inspected.
- No storage objects were listed.
- No builds/tests/installs were run.
- No secret or environment variable value was inspected, copied, printed, rotated, or changed.
- No credentials, hostnames, full project refs, service_role keys, database passwords, connection strings, webhook secrets, API keys, environment variable values, or secrets were included.
- No files were staged or committed.
- Only `00_Governance/RepositoryTopologyAndSourceOfTruth.md` was created/modified.
<!-- JF_V1_REHYDRATION_REPO_AUTHORITY -->
## Current accepted analytics and launch source authority (2026-09-02)

- Platform repository: C:\dev\hostos; original dirty state must be preserved.
- Mobile independent repository: C:\dev\hostos\apps\mobile; original dirty state must be preserved.
- Web repository: C:\dev\joinfolk-web; original dirty state must be preserved.
- Canonical R4 Web source authority: d72857b333424e75a9e4033181ea421f7eb9ee63, tree 12e8ddf212fa8f31ea1d5dfa2527c12360b8cf68.
- Canonical R4 Mobile source authority: 45e6a663fb1dfc45c12618387131f09b328108be, tree e8ba4c16ebe357f020bba2d763e00345f318749d.
- Canonical R4 closure governance: 4802e88bf67752211750a715232c7d796c140403, tree 11a6ba58c0d4abb5e86a3abed64fd8d79cdf6ec8.
- Future analytics work touching those surfaces must inherit or prove integration of the accepted R4 commits; pre-R4 parents are not valid silent fallbacks.
- Registered invalid/retired worktrees and generated exports are not canonical by directory name. See C:\dev\joinfolk-evidence\jf-v1-launch-program-rehydration-v1\worktree_inventory.json.

<!-- JF_V1_FILESYSTEM_AUTHORITY_NORMALIZATION -->
## Release filesystem authority normalization (2026-09-03)

This section is the accepted release-reconstruction authority. It supersedes older general topology examples where they conflict.

| Repository | Canonical release worktree | Branch | Commit | Tree |
|---|---|---|---|---|
| Web / Dashboard | C:\dev\joinfolk-worktrees\e-public-venue-web-v1 | feat/v1-public-venue-v1 | 2629b51e36329cc92d1a423d2e853a1f7e6397c2 | bedcce89e453b021089100399e277892b5721a8f |
| Mobile | C:\dev\joinfolk-worktrees\g-media-social-mobile-v1 | fix/v1-media-social-interaction-v1 | 4ad99f40a6fe087617ad64f77f78b6df31c40f37 | fd15972a1ede81e4565f629d50109766a9bcdfba |
| Platform / public Web / migrations | C:\dev\joinfolk-worktrees\e-public-venue-platform-v1 | feat/v1-public-venue-authority-v1 | fe5b59c1d2f58d2fb3706a1e9ca1b2dfd520d09a | 6526a2096151e4f4e861fc42aabef08cbc002c82 |
| Handbook | C:\dev\joinfolk-engineering-handbook | master | normalization checkpoint commit | recorded by Git |

- Canonical repository object stores remain C:\dev\joinfolk-web, C:\dev\hostos\apps\mobile, C:\dev\hostos, and C:\dev\joinfolk-engineering-handbook.
- C:\dev\joinfolk-evidence is immutable evidence authority; evidence is not runtime source.
- C:\dev\joinfolk-worktrees contains development isolation. A worktree path is not authority without the commit/tree binding above.
- Four worktrees are active/required. Thirty-five are retained historical worktrees and nine are dirty unresolved worktrees. None met every safe-retirement precondition in this checkpoint.
- Six prepared migrations under the Platform authority are ordered from 20260902090000 through 20260902220000 and remain unapplied.
- Cross-repository tests use explicit JOINFOLK_PLATFORM_RELEASE_ROOT and JOINFOLK_MOBILE_RELEASE_ROOT bindings; they do not pin arbitrary historical worktree paths.
- JoinFolk source must live in canonical Git repositories/worktrees. Temporary Codex/LLM files outside those roots are non-authoritative and may never become build/runtime dependencies.
- Tool caches/configuration remain tool-managed. Historical evidence, dirty worktrees, unique loose artifacts, and unknown artifacts must not be deleted by inference.
- Current invariants: one release authority per source repository; zero active external source dependencies; zero nonportable active project dependencies; zero unresolved duplicate active authorities; zero unknown critical program paths.
- Full inventory: C:\dev\joinfolk-evidence\jf-v1-release-filesystem-normalization-v1.
<!-- JF_V1_NEW_RC_V2_AUTHORITY -->
## New Release Candidate V2 authority (2026-09-03)

This RC authority supersedes the filesystem-normalization commit bindings while preserving their ancestry and invariants.

| Repository | RC worktree | Commit | Tree |
|---|---|---|---|
| Web / Dashboard | C:\dev\joinfolk-worktrees\e-public-venue-web-v1 | 2629b51e36329cc92d1a423d2e853a1f7e6397c2 | bedcce89e453b021089100399e277892b5721a8f |
| Mobile | C:\dev\joinfolk-worktrees\g-media-social-mobile-v1 | e3cfc23cfb76abe94c8a96937b8af3625149e644 | 75d8b570bbabb3c0637637407697cbfec6a0794c |
| Platform / public Web / migrations | C:\dev\joinfolk-worktrees\e-public-venue-platform-v1 | 8befe24301558f5e7685d3b7a222c8a41cf1dd5e | 25bcfeef733eb4f5900535fe925ec2a3f9d173c0 |

The Mobile delta restores only the accepted environment-bound signup legal-version metadata foundation. The Platform delta makes legal-authority tests consume the explicit `JOINFOLK_MOBILE_RELEASE_ROOT`. Neither change creates an external source dependency, legal-content approval, or production mutation. Release reconstruction remains confined to canonical Git worktrees plus documented toolchain/environment configuration.
