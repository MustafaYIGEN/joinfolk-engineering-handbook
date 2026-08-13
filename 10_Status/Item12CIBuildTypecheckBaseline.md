# Item12 CI Build and Typecheck Baseline

Canonical item: `12 — CI build and typecheck baseline`.

Status: `CLOSED`.

Item12 establishes verification CI only. It does not authorize or perform a production deployment, release, database connection, or migration apply. Items 01–10 remain closed. Item11 remains `BLOCKED_EXTERNAL_DEPENDENCY_LEGAL_ENTITY_FORMATION_AND_LEGAL_REVIEW` and its maturity contract is unchanged.

## Repository identities

| Surface | Repository | Before HEAD / tree | Closed HEAD / tree |
|---|---|---|---|
| Platform | `C:\dev\hostos` | `34ec48faa2a0f778d9e545fab7ce429ddce504f2` / `80ae6e4342be304f55725e3da4e3553155fc42f5` | `52d85460a1c8b3c426fae1d77b6e1e4c8971a7ad` / `8c962ac95dd1c6a3574c72367189a76cf4a8387d` |
| Mobile (nested independent repository) | `C:\dev\hostos\apps\mobile` | `30762a0d81e59c29fb5760d15bcfd93712cb2cc0` / `3c1de32148575271225ffd3f48b5c6330a5aa8a1` | `113159d693efb914dbbd86740234528c7d487a47` / `534e7e4a280732edb9bd8cd8dffbbfc3bf356d24` |
| Web/dashboard | `C:\dev\joinfolk-web` | `9bd964c79bed8c8a12dccac0fc6b6dc1d29a710e` / `24a12a25052a2c8e33954b6456b351c90192f310` | `7246e21bef1f27befd251f7d2c9b7ab2e93bc50b` / `11df9dbfc3958e5e8d5911dff2d213b4981bc540` |

The nested mobile repository is explicitly excluded from the platform pnpm workspace. Platform operations must not install, prune, stage, or commit mobile dependencies or source.

## Closed baseline

| Repository | Deterministic install | Typecheck | Build | Result |
|---|---|---|---|---|
| Platform | `pnpm install --frozen-lockfile` | `pnpm typecheck` | `pnpm build` | PASS |
| Mobile | `corepack yarn install --frozen-lockfile --non-interactive` | `yarn typecheck` | `yarn build:ci` | PASS |
| Web/public | `npm ci --no-audit --no-fund` in `web` | `npm run typecheck` | `npm run build` | PASS |
| Organizer dashboard | `npm ci --no-audit --no-fund` in `dashboard` | `npm run typecheck` | `npm run build` | PASS |

Platform typecheck covers both Next TypeScript configurations and all five current Supabase Edge Function entrypoints. Platform build covers both Next applications. Web/dashboard validation covers both canonical Vite package roots. Mobile build is an unsigned, non-release Android Expo export; it does not invoke EAS or any app-store workflow.

Final local evidence executed 12 commands: 12 exited zero. TypeScript errors after validation: 0. Build errors after validation: 0.

## Package-manager and runtime contract

- Platform: pnpm `10.28.0`, `pnpm-lock.yaml`, Node `>=20.19.0 <25`, Deno `2.9.2` in CI.
- Mobile: Yarn classic `1.22.22` via Corepack, `yarn.lock`, Node `>=20.19.0 <25`.
- Web/dashboard: npm with each package's `package-lock.json`, Node `20.19.5` in CI.

The GitHub workflows use Node `20.19.5`. Installs enforce their lockfiles. No job uses `continue-on-error`, no deployment job exists, and verification failures propagate.

## Non-secret build configuration

Compilation uses only explicitly fake public CI placeholders where a client configuration value is required:

- `NEXT_PUBLIC_SUPABASE_URL=https://item12-ci.invalid`
- `NEXT_PUBLIC_SUPABASE_ANON_KEY=item12-ci-public-anon-placeholder`
- `EXPO_PUBLIC_SUPABASE_URL=https://item12-ci.invalid`
- `EXPO_PUBLIC_SUPABASE_ANON_KEY=item12-ci-public-anon-placeholder`
- `EXPO_PUBLIC_WEB_ORIGIN=https://item12-ci.invalid`
- `VITE_SUPABASE_URL=https://item12-ci.invalid`
- `VITE_SUPABASE_ANON_KEY=item12-ci-public-anon-placeholder`
- `VITE_DASHBOARD_URL=https://dashboard.item12-ci.invalid`

No service-role key, database password, payment secret, Apple secret, signing credential, or production credential is required or recorded. Item11 final Terms/Privacy versions remain optional and unbound until legal approval; CI does not fabricate them.

## CI workflow state

- Platform: `.github/workflows/item12-ci.yml`
- Mobile: `.github/workflows/item12-ci.yml` in the nested mobile repository
- Web/dashboard: `.github/workflows/item12-ci.yml`

All workflow YAML parses locally, binds the commands above, uses read-only repository permissions, and contains no secrets reference or deployment step. The exact commands pass locally. No remote GitHub Actions run was performed, and remote execution is not an Item12 closure requirement.

## Repairs made

1. Corrected the platform pnpm workspace boundary so the independent nested mobile repository is excluded; regenerated only the platform lockfile from that corrected workspace graph.
2. Added deterministic platform typecheck/build command bindings.
3. Added deterministic mobile typecheck and unsigned Android export bindings.
4. Added deterministic Vite web/dashboard typecheck bindings and verification-only workflows for all three repository identities.

No application behavior or product UX was changed.

## Launch governance

Item12 is closed. The controlling ledger is 11/13 closed and 2 remain. Item11 stays parked at its legal-entity maturity trigger. Item13 is ready for a separate gate; Item13 work was not started here.