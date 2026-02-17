<h1 align="center">Personal Enjin Blockchain Lab</h1>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="License"></a>
  <a href="https://www.python.org/" style="margin-left:8px"><img src="https://img.shields.io/badge/python-3.9%2B-brightgreen.svg" alt="Python"></a>
</p>

<p align="center">A curated collection of utilities and example metadata for working with the Enjin Platform GraphQL APIs.</p>

---

## Table of contents

- [Features](#features)
- [Quick start](#quick-start)
- [Common commands](#common-commands)
- [Environment & security](#environment--security)
- [Project layout](#project-layout)
- [Development & tests](#development--tests)
- [Contributing](#contributing)
- [License](#license)

---

## Features

- Reusable, single-purpose Python scripts for interacting with the Enjin Platform GraphQL API (create tokens, fetch metadata, mint, migrate, etc.).
- Safe local credential handling via `.env` and `scripts/load_env.sh` (scripts will not echo secrets).
- Example metadata and media for IPFS/static hosting in `nftio-collection/`.
- Utilities for Substrate SS58 address generation and public-key → SS58 conversion.

---

## Quick start

Prerequisites

- Python 3.9+ (recommended)
- Git

Setup

```bash
git clone <repo-url>
cd <repo-dir>
python3 -m venv .venv
source .venv/bin/activate
pip install -r graphQL_python/requirements.txt
```

Configure local environment (do NOT commit secrets)

```bash
cp .env.example .env
# Edit .env and set PLATFORM_TOKEN_CANARY / PLATFORM_TOKEN_MAINNET and optionally SUBSTRATE_MNEMONIC
source scripts/load_env.sh   # must be sourced
```

Run an example script

```bash
python3 graphQL_python/fetch_collection_metadata.py
```

---

### Virtualenv & sourcing notes

- Create the virtual environment first (only once):

```bash
python3 -m venv .venv
```

- Activate the virtualenv for an interactive session (convenient):

```bash
source .venv/bin/activate
pip install -r graphQL_python/requirements.txt
```

- Run without activating (useful for automation or one-off runs):

```bash
.venv/bin/python graphQL_python/fetch_collection_metadata.py
```

- Windows (PowerShell) activation:

```powershell
.venv\Scripts\Activate.ps1
```

- `source scripts/load_env.sh` loads `.env` into your current shell. Run it from the repository root where `.env` is located, or call it with an absolute path so it reads the intended file. Do NOT run the loader as an executable (e.g., `./scripts/load_env.sh`) if you expect exported variables to persist in your session.


## Common commands

- Generate SS58 addresses (from `SUBSTRATE_MNEMONIC`):

```bash
python3 graphQL_python/generate_substrate_address.py
```

- Convert a list of hex public keys to SS58 addresses:

```bash
python3 graphQL_python/pubkey_to_enjin_address.py -i graphQL_python/data/pubkeys.txt
```

- Create a single token (interactive):

```bash
python3 graphQL_python/create_single_token.py
```

Refer to `graphQL_python/` for other utilities such as batch creation, token infusion, transfers, and migration helpers.

---

## Environment & security

Files that read secrets: `graphQL_python/*` and `scripts/load_env.sh`.

Important variables (see `.env.example`):

- `PLATFORM_TOKEN_CANARY` — Canary/test network API token
- `PLATFORM_TOKEN_MAINNET` — Mainnet API token
- `SUBSTRATE_MNEMONIC` — optional mnemonic for Substrate address tooling (DO NOT COMMIT)
- `EXAMPLE_IMAGE_URL` — sample image URL used by some scripts

Security recommendations

- Never commit `.env`. Restrict permissions locally with `chmod 600 .env`.
- Use a secrets manager for CI/production rather than storing tokens in plain text.
- Scripts will report the *source* of credentials (env/.env/cli/prompt) but will not print the secret values.

---

## Project layout

- `graphQL_python/` — main collection of Python scripts and helpers (`platform_config.py` centralizes token/endpoint selection)
- `nftio-collection/` — static JSON metadata and media for hosting/packaging examples
- `scripts/` — small helpers to load/unload `.env`
- `.env.example` — example env file (copy to `.env` to run locally)
- `LICENSE`, `README.md` — repo metadata

---

## Development & tests

- Use the provided virtualenv instructions above and install `graphQL_python/requirements.txt`.
- Add unit tests when modifying parsing or key-handling logic (e.g., `parse_dotenv`, public-key parsing).

---

## Contributing

- Use descriptive branch names (`feature/<name>`, `fix/<name>`).
- Keep changes small and localized to the relevant component.
- Update `.env.example` when adding new environment variables used by scripts.

---

## License

MIT — see the `LICENSE` file for details.
