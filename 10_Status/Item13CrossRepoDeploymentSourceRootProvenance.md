# Item13 Cross-Repo Deployment and Source-Root Provenance

Canonical item: 13 — cross-repo deployment and source-root provenance.

Status: CLOSED.

Item13 binds source and deployment provenance only. It did not connect to production, deploy, run a migration, or write production data. Items 01–10 remain closed, Item11 remains parked at ITEM11_LEGAL_ENTITY_MATURITY_TRIGGER_WAIT, and Item12 remains closed.

## Canonical repository and root contract

| Surface | Canonical repository | Canonical source root | Production target / mechanism |
|---|---|---|---|
| Public web | MustafaYIGEN/joinfolk-platform / C:\dev\hostos | apps/web | Cloudflare Pages project joinfolk-web, join-folk.com and www.join-folk.com, production branch refactor/joinfolk-stabilization-p0; package build npm run build; static output out |
| Dashboard | MustafaYIGEN/joinfolk-web / C:\dev\joinfolk-web | dashboard | Cloudflare Pages project joinfolk-dashboard-live, app.join-folk.com, production branch refactor/joinfolk-stabilization-p0; build npm run build; output dist |
| Mobile | independent nested repository at C:\dev\hostos\apps\mobile | repository root | Expo/EAS project 7f1ada21-d23b-428b-948a-f34557415a05, owner mustafayigen, slug mobile, production channel/branch production |
| Database migrations | MustafaYIGEN/joinfolk-platform / C:\dev\hostos | supabase/migrations | Supabase project nufwrcqjiwbtydgcsukv; lexically ordered, exact hash-bound authorized payloads only |
| Edge Functions | MustafaYIGEN/joinfolk-platform / C:\dev\hostos | supabase/functions | Supabase project nufwrcqjiwbtydgcsukv; one explicitly named, hash-bound function per deploy authorization |

The mobile directory is a separate Git repository. A platform-root command must never be treated as a mobile release, and platform Git operations must not stage mobile source.

## Cloudflare source path

There is one canonical production source path per site:

- Public web: C:\dev\hostos\apps\web → joinfolk-web.
- Dashboard: C:\dev\joinfolk-web\dashboard → joinfolk-dashboard-live.

The Git-backed Cloudflare production branch is refactor/joinfolk-stabilization-p0. Deployment evidence must bind the exact source commit/tree, project, branch, root, command, output directory, and live domain. Manual CLI upload is not the canonical path.

These are not production deployment roots: C:\dev\joinfolk-web\web (historical Web Companion copy), C:\dev\hostos\apps\dashboard (verification-CI platform copy), the Expo-shaped root of C:\dev\joinfolk-web (superseded mobile copy), and Cloudflare projects joinfolk-dashboard and joinfolk-web-live. The validator rejects these alternates when selected for a canonical production surface.

## Supabase provenance

The only canonical migration root is C:\dev\hostos\supabase\migrations. Migration execution must use an exact authorized migration list or immutable combined package whose source map hashes back to files in that root. Broad consumption of pending, evidence, quarantine, scratch, or generated SQL is forbidden.

The only canonical Edge root is C:\dev\hostos\supabase\functions. account-deletion, support-export, push-dispatch, send-test-push, and transactional-email are tracked there. Deployment must name one authorized function, verify its source hash, bind project nufwrcqjiwbtydgcsukv, and record post-deploy evidence.

Item13 repaired one proven provenance regression: tracked account-deletion/index.ts had the pre-CORS bytes while production contained the accepted CORS repair. The canonical tracked file was restored to the already deployed SHA-256 8FA55AB465F6C7826B50CFFAE38360E5CCCC5CCB04A83EF93AE32E24EA14AFD5; the historical 14-test CORS suite and Deno check pass. No deployment occurred.

## Mobile/EAS provenance

Canonical EAS identity:

- Repository: C:\dev\hostos\apps\mobile.
- EAS project: 7f1ada21-d23b-428b-948a-f34557415a05.
- Owner: mustafayigen.
- Slug: mobile.
- iOS bundle and Android package: com.joinfolk.app.
- Update URL: https://u.expo.dev/7f1ada21-d23b-428b-948a-f34557415a05.
- Production channel/profile: production.

Production update and build commands may run only from the nested mobile repository after exact HEAD/tree capture. The platform root and C:\dev\joinfolk-web mobile-shaped copy are rejected as EAS sources.

## Exclusion and shadow policy

| Path | Purpose | Runtime source | Deployable |
|---|---|---:|---:|
| C:\Users\yigen\item10-staging | historical scratch/package provenance | no | no |
| C:\dev\joinfolk-evidence | immutable governance/evidence | no | no |
| any quarantine root including supabase\_quarantine_wave10gb | historical quarantine | no | no |
| tool runs, journals, manifests, generated apply evidence | historical attempt evidence | no | no |
| C:\dev\joinfolk-web\web | historical Web Companion copy | no | no |
| C:\dev\hostos\apps\dashboard | verified platform copy, not production dashboard root | no | no |
| C:\dev\joinfolk-web Expo-shaped root | superseded mobile-shaped source copy | no | no |

No file is deleted. The validator makes these copies non-deployable by failing closed when selected.

## Production-capable command classes

Six production-capable command classes are governed: Git-backed Cloudflare public web, Git-backed Cloudflare dashboard, hash-bound Supabase database apply, hash-bound explicitly named Supabase Edge deploy, EAS production update, and EAS production build.

Each has an explicit repository/root and target. Authorization must bind exact HEAD/tree and payload/function hashes before execution. A consumed single-attempt mutation gate is never retried automatically.

Item12 workflows are verification-only. Static inspection found no Supabase deploy, Cloudflare deploy, EAS update/build, publish, Git push, production secret, or hidden delivery step.

## Current/deployed alignment

- Platform overall: CURRENT_SOURCE_AHEAD_OF_PRODUCTION because Item11 local acceptance and Item12/Item13 tooling are not deployed.
- Public web: ALIGNED at apps/web against immutable Item10 production commit e65bbdd726766c5267106dc50d4fcf306e2b33af.
- Dashboard: CURRENT_SOURCE_AHEAD_OF_PRODUCTION relative to deployed commit 239cad8979bcd14438ba4b2b476eafd00965e6ea.
- Mobile: CURRENT_SOURCE_AHEAD_OF_PRODUCTION relative to EAS update source 040fcb68db2f4170cce55ce4608777148841287a.
- Edge: ALIGNED; account-deletion matches deployed CORS bytes and support-export has no later source delta.
- Database: CURRENT_SOURCE_AHEAD_OF_PRODUCTION solely because Item11 migration 20260813150000 is local-only and unapplied.

Source ahead of production is not deployment drift when explicitly bound. It does not claim later source is live.

## Mandatory future deployment preconditions

1. Verify canonical repository and source root.
2. Require expected tracked state and record exact HEAD/tree.
3. Hash exact deploy input where applicable.
4. Record production project/site/channel.
5. Keep source root explicit in authorization and execution evidence.
6. Reject scratch, evidence, quarantine, tool-run, and shadow roots.
7. Bind authorization to source identity and target.
8. Record post-deploy artifact/deployment identity.
9. Compare deployed/current identity without fabricating alignment.
10. Never automatically rerun a consumed single-attempt production gate.

Validator: C:\dev\hostos\tools\item13-source-root-provenance\Invoke-Item13SourceRootValidator.ps1.

The offline regression suite passes 20/20, including wrong-root, nested-repo, target, excluded-source, deterministic-manifest, dirty-input, CI-separation, source-ahead, and secret-leakage cases.

## Launch governance

Item13 is closed. The controlling ledger is 12/13 closed with one remaining item. Item11 is the only remaining launch item and stays parked pending actual legal-entity formation and external legal review. Item12 remains closed.