# Personal Enjin Blockchain Lab

This repository serves as my laboratory to test the API and create sample projects in Enjin Blockchain. It contains the following:

1. enj_personal_game - simple browser game integrated to Enjin Blockchain [work in progress]
2. graphQL_python - scripts written in Python programming language for sending GraphQL queries to Enjin Platform Cloud APIs.
3. nftio-collection - directory containing media and JSON files for hosting metadata dynamically. In this case, hosted via IPFS node.

## Environment variables

This project reads platform tokens from environment variables. For local development, copy `.env.example` to `.env` and fill in the appropriate values. Do NOT commit `.env` to source control.

Scripts will prompt you at runtime to choose which network to use (Mainnet or Canary). Provide the corresponding token in your environment before running a script.

Important env vars:
- `PLATFORM_TOKEN_CANARY` - token for Canary/Test GraphQL endpoint (required when you select Canary).
- `PLATFORM_TOKEN_MAINNET` - token for Mainnet GraphQL endpoint (required when you select Mainnet).

Priority: export the network-specific token for the network you will choose when prompted.

## Quick start

This repo contains several independent components; each directory is separate and may require different steps.

- enj_personal_game (demo CORS proxy + browser assets):

	```bash
	cd enj_personal_game
	npm install
	# Provide tokens via environment variables (see below)
	npm start
	# Server listens on http://localhost:3000 (or $PORT)
	```


- graphQL_python (standalone Python scripts):

	```bash
	# Install Python deps
	python3 -m pip install -r graphQL_python/requirements.txt

	# Provide the token for the network you'll choose when prompted by the script.
	export PLATFORM_TOKEN_CANARY="your_canary_token"

	# Run a script (the script will ask which network to use)
	python3 graphQL_python/create_collection.py
	```

- nftio-collection (static metadata & media):

	This directory contains on-disk JSON metadata and media for examples or static hosting (e.g., IPFS or any static file server). There is no single run step for this folder.

Environment variable note:

 - A committed `.env.example` is included in this repository as a reference; copy it to `.env` and fill in the appropriate token values. Scripts will prompt for Mainnet/Canary at runtime. Do NOT commit real tokens.

Helper scripts:

 - `scripts/load_env.sh` — safely load `.env` into your current shell (must be sourced):

```bash
# From repo root
source scripts/load_env.sh
```

 - `scripts/unload_env.sh` — unset variables previously loaded from `.env` (must be sourced):

```bash
source scripts/unload_env.sh
```

Security notes:

 - Restrict `.env` permissions: `chmod 600 .env`.
 - Do NOT put tokens into shell startup files (`~/.bashrc`, `~/.zshrc`) or commit them.
 - Prefer secret managers for shared/production environments.

The repository includes `graphQL_python/platform_config.py` which centralizes endpoint and token resolution (canary vs mainnet).