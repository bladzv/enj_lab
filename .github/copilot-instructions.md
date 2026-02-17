# Copilot instructions for this repo

This repository is a small Enjin blockchain lab. The guidance below combines repo-specific operational notes with AI session and logging rules so an AI coding agent can be productive immediately.

- Big picture
  - Top-level components: `enj_personal_game/` (Node static demo + CORS proxy), `graphQL_python/` (single-purpose Python GraphQL scripts), `nftio-collection/` (static JSON + media for metadata/IPFS).
  - Data flow: browser → `enj_personal_game` frontend → CORS proxy (`/api/*`) → Enjin GraphQL (canary/mainnet). Python scripts call the same endpoints via `graphQL_python/platform_config.py`.

- Environment & secrets
  - The repo uses a `.env` pattern. Do NOT commit tokens. See `.env.example` in the repo root.
  - Env vars used across the repo:
    - `PLATFORM_NETWORK` — `canary` (default) or `mainnet`.
    - `PLATFORM_TOKEN_CANARY`, `PLATFORM_TOKEN_MAINNET` — network-specific tokens. `graphQL_python/platform_config.py` enforces a network token and will exit if missing.
  - Load/unload local env (must be sourced): `source scripts/load_env.sh` and `source scripts/unload_env.sh`.

- How to run & debug (concrete)
  - Start Node demo:
    - `cd enj_personal_game && npm install`
    - `npm start` → `server.js` listens on `$PORT` or `3000`.
    - The proxy endpoint `/api/wallets` forwards GraphQL to the endpoint chosen by `PLATFORM_NETWORK` (see `enj_personal_game/server.js`).
    - The frontend `enj_personal_game/script.js` contains a hardcoded host (`http://192.168.254.176:3000`) — change to `http://localhost:3000` or use a config when testing.
  - Run Python scripts:
    - `python3 -m pip install -r graphQL_python/requirements.txt`
    - Use `graphQL_python/platform_config.py` and call `get_platform_config()` to resolve `network`, `endpoint`, and `token` before issuing requests.

- Project-specific conventions
  - Keep changes local to the component directory; there is no unified monorepo build system.
  - Centralize token resolution: follow `graphQL_python/platform_config.py` and the Node env lookup in `enj_personal_game/server.js` when adding scripts/endpoints.
  - Keep GraphQL queries inline for one-off scripts (current pattern). For larger features, factor queries into helpers.
  - Avoid embedding secrets in code and update `README.md`, `scripts/load_env.sh`, and `platform_config.py` in lockstep when adding env vars.

- Integration & deps
  - GraphQL endpoints: canary `https://platform.canary.enjin.io/graphql`, mainnet `https://platform.enjin.io/graphql` (selected by `PLATFORM_NETWORK`).
  - Node deps: `express`, `cors`, `node-fetch` (see `enj_personal_game/package.json`).
  - Python deps: `requests` (`graphQL_python/requirements.txt`).

- Logging, errors & security (concrete rules)
  - Use existing logging helpers: `graphQL_python/logging_helper.py` and `enj_personal_game/log.js` rather than inventing a new log format.
  - Log errors to `logs.txt` when appropriate, include ISO 8601 UTC timestamps, error type/message, and non-sensitive context. Do not leak tokens.
  - Input sanitation: validate user-provided values before embedding in GraphQL queries or URL/headers to avoid injection/SSRF issues.

- Editing guidance for AI agents
  - Make minimal, focused changes per component (e.g., fix `enj_personal_game/server.js` without touching Python scripts).
  - When changing environment variable names, update `README.md`, `scripts/load_env.sh`, and `graphQL_python/platform_config.py` consistently.
  - When modifying frontend fetch URLs, search `enj_personal_game/` for hardcoded hosts and prefer `window.location` or a small config constant for portability.
  - Add tests/docs only inside the relevant component directory. There are no repo-wide test runners.

- Communication & PR style (what to include with changes)
  - For every non-trivial change include:
    - A 1–2 sentence high-level explanation: what changed and why.
    - Implementation details: the technical approach and key decisions.
    - Important considerations: edge cases, security, and follow-up items.

- AI Session management & action logging (required rules)
  - `START` — initialize a session: ensure `.github/actions.md` exists (create if missing) and ensure `pr_description.md` exists (create if missing). Do not delete `pr_description.md` contents.
  - `LOG` — begin tracking actions/changes. Record actions until a `SUCCESS` marker.
  - `SUCCESS` — summarize actions since last `LOG` and append an entry to `.github/actions.md` with:
    - Title, UTC timestamp (programmatically fetched), detailed change list, files modified, rationale, technical notes.
    - Append only at the BOTTOM; never edit existing entries.
  - `END` — finalize session: read `.github/actions.md`, synthesize a semantic branch name (prefix `feature/`, `fix/`, `refactor/`, or `chore/`), and append a PR description to `pr_description.md` using the agreed HTML template and UTC timestamps.
  - Timestamp rules: always programmatically fetch the current time in UTC and format as `YYYY-MM-DD HH:MM:SS UTC` (no placeholders).
  - Ordering rules: both `.github/actions.md` and `pr_description.md` must be chronological ascending (oldest at top, newest appended at bottom). Never modify older entries.

- Examples (patterns to follow)
  - New Python script: import and call `get_platform_config()` from `graphQL_python/platform_config.py`; call the endpoint with `requests.post(..., headers={'Authorization': token})`.
  - New Node endpoint: follow `try/catch -> logError(...) -> return safe response` pattern in `enj_personal_game/server.js`.

- What not to change
  - Never commit real tokens or `.env` files. Use `chmod 600 .env` locally.
  - Do not change logging formats used by `logs.txt` processors.

If you want me to expand any section (for example: add programmatic snippet templates for `LOG`→`SUCCESS` entries, or standardize frontend host config in `enj_personal_game/script.js`), tell me which section to expand and I will update this file.
This repository contains several small, independent tools and example projects focused on the Enjin Platform GraphQL APIs. The guidance below is focused on the concrete, discoverable patterns in this codebase so an AI coding agent can be immediately productive.

- Big picture:
  - Top-level components: `enj_personal_game/` (Node + static browser app and a small CORS proxy), `graphQL_python/` (collection of single-purpose Python scripts that call the Enjin GraphQL API), and `nftio-collection/` (static JSON + media used as sample metadata). The folders are intentionally independent: change should be localized to the folder you are working on.
  - Data flow: local browser → `enj_personal_game` front-end → local CORS proxy (`/api/*`) → Enjin GraphQL endpoint (canary/mainnet). Python scripts call those same GraphQL endpoints via `graphQL_python/platform_config.py`.

- Environment and secrets:
  - The repo uses a `.env` pattern. Do not commit tokens. See `.env.example` in the repo root.
  - Required env vars by convention:
    - `PLATFORM_NETWORK` — `canary` (default) or `mainnet`.
    - `PLATFORM_TOKEN_CANARY` and `PLATFORM_TOKEN_MAINNET` — preferred, network-specific tokens. `platform_config.py` will enforce a network-specific token and exit if missing.
  - To load environment variables during local work, source the helper: `source scripts/load_env.sh` (must be sourced, not executed). Unset with `source scripts/unload_env.sh`.

- How to run and debug (developer workflows):
  - Node demo server (CORS proxy + static):
    - `cd enj_personal_game && npm install` then `npm start` runs `server.js` on `$PORT` or `3000`.
    - The proxy exposes `/api/wallets` (see `enj_personal_game/server.js`) which forwards GraphQL queries to the endpoint selected by `PLATFORM_NETWORK` and the appropriate token.
    - Frontend calls in `enj_personal_game/script.js` sometimes use a hardcoded host (`http://192.168.254.176:3000`) — update these to `http://localhost:3000` or use the environment/DEV host when testing.
  - Python scripts:
    - `python3 -m pip install -r graphQL_python/requirements.txt` installs minimal deps (currently `requests`).
    - Use `graphQL_python/platform_config.py` to resolve `network`, `endpoint`, and token before calling APIs — prefer importing that helper rather than re-implementing token logic.

- Project-specific conventions and patterns:
  - Keep changes local to the component directory. There is no single monorepo build; each folder has its own runtime steps.
  - Token resolution is centralized in `graphQL_python/platform_config.py` and mirrored by the Node server environment lookup in `enj_personal_game/server.js`. When adding new scripts or endpoints, follow the same env var names and resolution logic.
  - Avoid embedding tokens in code; prefer the env helper and document new env vars in the root `README.md`.

- Integration points and external dependencies:
  - GraphQL endpoints: canary `https://platform.canary.enjin.io/graphql` and mainnet `https://platform.enjin.io/graphql` (selected via `PLATFORM_NETWORK`).
  - Node dependencies are `express`, `cors`, and `node-fetch` as declared in `enj_personal_game/package.json`.
  - Python scripts rely on `requests` per `graphQL_python/requirements.txt`.

- Editing guidance for AI agents (how to propose changes):
  - Make minimal, focused changes per component (e.g., a fix to `server.js` should not alter Python scripts).
  - If changing env var names, update `README.md`, `scripts/load_env.sh`, and `graphQL_python/platform_config.py` consistently.
  - When modifying frontend fetch URLs, search `enj_personal_game/` for hardcoded hosts (e.g., `192.168.254.176`) and prefer `window.location` or config override for portability.
  - Add tests or docs only inside the relevant component directory. There are no global test runners.

- Examples (use these as patterns to follow):
  - To add a new GraphQL script, copy the token resolution pattern in `graphQL_python/platform_config.py` and call `get_platform_config()` at script start.
  - To change the proxy behavior, update `enj_personal_game/server.js` — it expects `PLATFORM_TOKEN_CANARY` or `PLATFORM_TOKEN_MAINNET` to be present and uses them as the `Authorization` header.

If any area above is unclear or you want me to expand a section (for example: add concrete code snippets for token handling or standardize host configuration in `script.js`), tell me which part to iterate on and I will update this file.
# Copilot instructions for this repo

This repository is a personal Enjin blockchain lab. Keep guidance terse and code-focused — the goal is to help contributors navigate the three major components and common workflows.

- **Big picture:** The repo contains three largely independent areas:
  - `enj_personal_game` — a small Node.js CORS proxy and static browser demo. See [enj_personal_game/server.js](enj_personal_game/server.js).
  - `graphQL_python` — standalone Python scripts that call Enjin GraphQL endpoints. See [graphQL_python/platform_config.py](graphQL_python/platform_config.py) and [graphQL_python/create_single_token.py](graphQL_python/create_single_token.py).
  - `nftio-collection` — static JSON metadata + media intended for static hosting/IPFS.

- **Auth & environment convention:**
  - The code reads `PLATFORM_NETWORK` and network-specific tokens: `PLATFORM_TOKEN_CANARY` and `PLATFORM_TOKEN_MAINNET`.
  - Use `scripts/load_env.sh` to source `.env` locally; do NOT commit real tokens. See [scripts/load_env.sh](scripts/load_env.sh).

- **Key patterns and project-specific rules:**
  - Centralized token/endpoint resolution: Python scripts use `get_platform_config()` in [graphQL_python/platform_config.py](graphQL_python/platform_config.py). Mirror that pattern for any new scripts.
  - Logging: both Python and Node append structured entries to `logs.txt` via `graphQL_python/logging_helper.py` and `enj_personal_game/log.js`. Prefer non-throwing, best-effort logging.
  - Network default: when unspecified, code assumes `canary` (test) network.
  - Keep GraphQL queries inline in scripts for simple one-off tasks (current convention).

- **Developer workflows (concrete commands):**
  - Start the demo server:

    cd enj_personal_game
    npm install
    npm start

  - Run Python scripts:

    python3 -m pip install -r graphQL_python/requirements.txt
    source scripts/load_env.sh   # or export env vars manually
    python3 graphQL_python/create_single_token.py

  - Environment management: `source scripts/load_env.sh` to load `.env`, then `source scripts/unload_env.sh` to clear it.

- **Integration & external dependencies:**
  - GraphQL endpoints: canary `https://platform.canary.enjin.io/graphql` and mainnet `https://platform.enjin.io/graphql` (resolved in code).
  - The `enj_personal_game` server depends on `express`, `cors`, and `node-fetch` — see [enj_personal_game/package.json](enj_personal_game/package.json).
  - `nftio-collection` is static; treats metadata as authoritative for offline or IPFS hosting.

- **Examples to follow when adding code:**
  - New Python scripts should import and use `get_platform_config()` and call the endpoint with `requests.post(..., headers={'Authorization': token})` as shown in [graphQL_python/create_single_token.py](graphQL_python/create_single_token.py).
  - New Node endpoints that call the platform should follow the `try/catch -> logError(...) -> return safe response` pattern in [enj_personal_game/server.js](enj_personal_game/server.js).

- **What not to change:**
  - Do not commit secrets or `.env` files. Keep the permissions guidance from README (use `chmod 600 .env`).
  - Avoid changing logging formats — other utilities parse `logs.txt` by simple ISO timestamp + message.

If anything here is unclear or you want the instructions expanded (e.g., adding run/debugging steps for VS Code, or CI/test guidance), tell me which area to expand and I will iterate.
