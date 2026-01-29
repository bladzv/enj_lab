#!/usr/bin/env bash
# Safely load environment variables from a local .env file into the current shell.
# Usage: source scripts/load_env.sh
# Notes:
# - Do NOT run this script directly; it must be sourced so variables are set in your shell.
# - Ensure your .env is readable only by you: `chmod 600 .env`.

ENV_FILE=".env"

if [ ! -f "$ENV_FILE" ]; then
  echo "No $ENV_FILE found in $(pwd). Create one from .env.example and fill tokens." >&2
  return 1
fi

echo "Loading environment from $ENV_FILE (exporting all variables)..."
set -o allexport
# shellcheck disable=SC1090
source "$ENV_FILE"
set +o allexport

echo "Environment loaded. To remove these variables later, run: source scripts/unload_env.sh"
