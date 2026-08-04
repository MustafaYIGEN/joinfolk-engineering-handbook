# Mobile Source Of Truth And Release Identity Decision

## 1. Metadata

- Status: Active
- Owner: Mustafa / JoinFolk
- Decision type: mobile source-of-truth / parent repository binding / release identity
- Scope: mobile (Expo/React Native) application source identity and shipped-build traceability
- Evidence date: 2026-08-04
- Evidence gate: `JOINFOLK_C51_MOBILE_SOURCE_OF_TRUTH_AND_SURFACE_INVENTORY_READONLY_GATE_V1_MOBILE_GOVERNANCE_BINDING_GAP_P1`
- Canonical: true for mobile source-of-truth selection, superseded-tree classification, and release identity binding

## 2. Decision Outcome

- `MOBILE_SOURCE_OF_TRUTH: C:\dev\hostos\apps\mobile`
- `MOBILE_REMOTE: github.com/MustafaYIGEN/joinfolk-web.git`
- `MOBILE_ACTIVE_BRANCH: release/ios-v17-media-performance`
- `MOBILE_REPO_KIND: INDEPENDENT_GIT_REPOSITORY`
- `MOBILE_PARENT_TRACKING: NOT_TRACKED_BY_HOSTOS`
- `MOBILE_PARENT_BINDING: COMMITTED_MANIFEST_PIN`
- `JOINFOLK_WEB_MOBILE_TREE: SUPERSEDED_MOBILE_SNAPSHOT`
- `SUPERSEDED_TREE_DELETION: NOT_AUTHORIZED`
- `RELEASE_IDENTITY_RECORD: REQUIRED_PER_SHIPPED_BUILD`

## 3. Accepted Contract

### 3.1 Active mobile source

The single authoritative mobile application source is:

- working path: `C:\dev\hostos\apps\mobile`
- remote: `https://github.com/MustafaYIGEN/joinfolk-web.git`
- active branch: `release/ios-v17-media-performance`

This path is an **independent Git repository** with its own branch, history, upstream, and working tree.
It is fully under version control.

### 3.2 The naming hazard (binding note)

`C:\dev\hostos\apps\mobile` and `C:\dev\joinfolk-web` are **two working copies of the same remote
repository** (`joinfolk-web.git`), checked out on different branches:

| Working path | Branch | Carries |
|---|---|---|
| `C:\dev\hostos\apps\mobile` | `release/ios-v17-media-performance` | the active mobile application |
| `C:\dev\joinfolk-web` | `refactor/joinfolk-stabilization-p0` | dashboard + public web, plus a stale mobile snapshot |

Proof of shared object graph: the tags `joinfolk-v1-rc2.2-mobile` (`2b5181d6c0`),
`joinfolk-v1.1-mobile-ui-completion` (`a11ccb97e6`), `password-reset-hotfix-13` (`1628b9a1df`) and
`build-16-rc` (`e8a6eb016b`) resolve to **byte-identical SHAs in both working copies**.

`C:\dev\hostos` is a *different* repository (remote `joinfolk-platform.git`).

**Binding rule:** the mobile application lives in a repository *named* `joinfolk-web`. The directory
named `joinfolk-web` is NOT the mobile source. Any audit, patch, or release action MUST resolve the
mobile source by remote + branch + commit, never by directory name.

### 3.3 Superseded mobile tree

The mobile code under `C:\dev\joinfolk-web` — specifically `app\`, `screens\`, and the mobile-consumed
parts of `lib\` — is classified `SUPERSEDED_MOBILE_SNAPSHOT`.

- It is the stale mobile state of the `refactor/joinfolk-stabilization-p0` branch.
- Divergence point: `joinfolk-v1-rc2.2-mobile` = `2b5181d6c0`, 2026-07-09.
- That working copy's fetched `origin/release/ios-v17-media-performance` sits at `2b5181d6c0`, 8 days stale.

Binding rules:

- Superseded mobile code MUST be excluded from mobile audit scope.
- Superseded mobile code MUST NOT receive mobile behavior patches.
- Superseded mobile code MUST NOT be cited as evidence of shipping mobile behavior.
- `SUPERSEDED_MOBILE_SNAPSHOT` is a **scope classification, not a deletion authorization**.
  Deletion or pruning requires separate, dedicated prune evidence with zero-active-reference proof.

### 3.4 Parent repository binding

`C:\dev\hostos` does not and will not track mobile files. Verified: `.gitignore` contains `apps/mobile/`,
and `git -C C:\dev\hostos ls-files apps/mobile` returns 0 entries with no gitlink.

**Submodule binding is explicitly rejected.** Commit `a2da590` (2026-05-10,
*"Remove broken mobile submodule pointer for web deploy"*) removed the `apps/mobile` gitlink and added the
`.gitignore` exclusion because the submodule pointer broke web deployment. Re-introducing a submodule would
reproduce that failure.

**Selected binding: a committed, metadata-only manifest** in the parent repository:

- `hostos/release/mobile-source-manifest.json`

Properties:

- contains ONLY path, remote, branch, pinned commit, and classification metadata
- contains NO secrets, tokens, credentials, or signing material
- does not place any mobile source file under parent tracking
- cannot affect web deploy, because it is inert data

### 3.5 Release identity

Every shipped mobile build MUST have a record in `hostos/release/mobile-release-identity.json` containing:
app version, iOS build number, Android version code (when applicable), exact mobile commit SHA, branch,
build profile, build date (when evidenced), release status, and an evidence reference.

Seeded, verified record:

| App version | iOS build | Commit | Branch |
|---|---|---|---|
| `1.0.0` | `24` | `4b7fb0e45bc694a5f0d109531380527db2df1a8b` | `release/ios-v17-media-performance` |

`4b7fb0e` = *"fix(build): pin Supabase JS and lock mobile dependencies"*, 2026-07-12. It resolves **only** in
the mobile repository. The corroborating auth commits cited for this build, `43d909a` and `5912d60`, also
resolve only there.

**Binding rule:** current mobile HEAD MUST NOT be represented as build 24. As of this decision, HEAD
(`aff0c2a16682b3eb3dc857e62fafa9a9ef2f94bc`, 2026-07-17) is **12 commits ahead** of the shipped build.
Those 12 commits are unshipped and include auth-affecting `9d371e3` (12-character password policy) and
publish-affecting `acab172`.

### 3.6 Audit scope requirement

Repository identity snapshots and release-surface evidence MUST, from this decision forward, record for the
nested mobile repository: repo root, remote, branch, full HEAD, git status, shipped-build commit, the
HEAD-to-shipped delta, and the active/superseded classification.

## 4. Validation

`hostos/scripts/verify-mobile-source-pin.ps1` validates the manifest against the live nested repository and
is **fail-closed**: it exits non-zero when the remote, branch, or pinned commit does not match, or when the
mobile repository is absent. It performs no network access, no writes, and reads no secrets.

Pin drift is expected during active development. The validator distinguishes:

- `PIN_MATCH` — HEAD equals pinned commit
- `PIN_DRIFT_AHEAD` — HEAD is a descendant of the pin (normal during development; warning, not failure,
  unless `-Strict` is supplied)
- `PIN_MISMATCH` — HEAD is not related to the pin, or remote/branch differ (always failure)

## 5. Open Items

- The pinned commit tracks current mobile HEAD, not the shipped build. Shipped-build traceability is carried
  separately by the release identity manifest, by design.
- No release tag exists on the shipped build commit `4b7fb0e`. Tagging requires a Git write to the mobile
  repository and is deferred to an authorized release action.
- Deletion of the superseded mobile tree in `joinfolk-web` remains unauthorized and requires dedicated
  prune evidence.
- `hostos/.gitignore` lines 1-39 contain accidentally committed prose, including earlier informal surface
  ownership notes. Those notes are **superseded by this decision**. Cleanup of that file is tracked
  separately and is not authorized by this decision.

## 6. Supersedes

- Informal mobile ownership prose in `hostos/.gitignore` lines 9-11.
- The mobile-related portion of `CloudflareProductionSurfaceRoutingDecision.md` (Draft), which correctly
  identified the mobile source of truth but was never accepted and recorded no branch or commit.
