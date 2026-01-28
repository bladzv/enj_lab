# enj_lab

This repository serves as my laboratory to test the API and create sample projects in Enjin Blockchain. It contains the following:

1. enj_personal_game - simple browser game integrated to Enjin Blockchain [work in progress]
2. graphQL_python - scripts written in Python programming language for sending GraphQL queries to Enjin Platform Cloud APIs.
3. nftio-collection - directory containing media and JSON files for hosting metadata dynamically. In this case, hosted via IPFS node.

## Environment variables

This project reads platform tokens and network selection from environment variables. For local development, copy `.env.example` to `.env` and fill in the appropriate values. Do NOT commit `.env` to source control.

Important env vars:
- `PLATFORM_NETWORK` - `canary` (default) or `mainnet`.
- `PLATFORM_TOKEN_CANARY` - token for Canary/Test GraphQL endpoint.
- `PLATFORM_TOKEN_MAINNET` - token for Mainnet GraphQL endpoint.
- `PLATFORM_TOKEN` - fallback token if you only use one token for both.

Priority: `PLATFORM_TOKEN_CANARY` / `PLATFORM_TOKEN_MAINNET` take precedence over `PLATFORM_TOKEN`.

## Quick start

1. Copy example env and fill tokens:

```bash
cp .env.example .env
# Edit .env and replace placeholders with your actual tokens (do not commit .env)
```

2. Start the demo Node server (CORS proxy):

```bash
cd enj_personal_game
npm install
npm start
# Server listens on http://localhost:3000 (or $PORT)
```

3. Run a Python GraphQL script (choose network when prompted, or set PLATFORM_NETWORK):

```bash
export $(grep -v '^#' .env | xargs)
python3 graphQL_python/create_collection.py
```

Notes:
- The repository includes `graphQL_python/platform_config.py` which centralizes endpoint and token resolution.
- Follow security guidance in `ai-instructions.md`: never commit real tokens, and log errors to `logs.txt` with ISO 8601 timestamps.