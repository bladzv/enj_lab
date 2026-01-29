#!/usr/bin/env bash
# Unset variables that are defined in .env. Usage: source scripts/unload_env.sh

ENV_FILE=".env"

if [ ! -f "$ENV_FILE" ]; then
  echo "No $ENV_FILE found in $(pwd)." >&2
  return 1
fi


# Read .env line-by-line and unset variable names (handles bash and zsh safely)
while IFS= read -r line || [ -n "$line" ]; do
  # remove inline comments
  line="${line%%#*}"
  # trim whitespace
  line="$(echo "$line" | sed -E 's/^\s+|\s+$//g')"
  [ -z "$line" ] && continue
  # support lines like 'export VAR=val' or 'VAR=val'
  if printf '%s' "$line" | grep -q '^export[[:space:]]\+'; then
    line="$(printf '%s' "$line" | sed -E 's/^export[[:space:]]+//')"
  fi
  # extract var name before first '='
  name="${line%%=*}"
  # trim again
  name="$(echo "$name" | sed -E 's/^\s+|\s+$//g')"
  if [ -n "$name" ]; then
    unset "$name" 2>/dev/null || true
  fi
done < "$ENV_FILE"

echo "Environment variables from $ENV_FILE have been unset in the current shell." 
