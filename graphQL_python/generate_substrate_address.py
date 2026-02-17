"""Generate SS58 addresses from a mnemonic for various Substrate-based networks.

This script will attempt to obtain the mnemonic (seed phrase) from, in order:
  1. the `--mnemonic` CLI argument
  2. environment variables: `SUBSTRATE_MNEMONIC`, `MNEMONIC`, `SEED_PHRASE`
  3. a local `.env` file (checked in the repository root and the current working dir)
  4. an interactive hidden prompt (getpass)

Reading directly from `.env` is intentional so `source scripts/load_env.sh` is not required,
but environment variables are also respected when present.
"""

import os
import argparse
import getpass
from pathlib import Path
from typing import Dict, Optional, Tuple

from substrateinterface import Keypair
from scalecodec.utils.ss58 import ss58_encode


ENV_KEY_CANDIDATES = ("SUBSTRATE_MNEMONIC", "MNEMONIC", "SEED_PHRASE")


def parse_dotenv(path: Path) -> Dict[str, str]:
    """Minimal parser for simple `.env` files (KEY=VALUE)."""
    if not path.is_file():
        return {}
    out: Dict[str, str] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "=" not in line:
            continue
        k, v = line.split("=", 1)
        k = k.strip()
        v = v.strip().strip('"').strip("'")
        out[k] = v
    return out


def find_mnemonic(cli_value: Optional[str] = None) -> Tuple[str, str]:
    """Return (mnemonic, source) from CLI, environment, .env, or prompt.

    Preference order (and returned source):
      - CLI             -> 'cli'
      - env var NAME    -> 'env:NAME'
      - .env (path)     -> '.env:PATH:NAME'
      - prompt (hidden) -> 'prompt'
    The mnemonic itself is never printed by this helper.
    """
    # 1) CLI
    if cli_value:
        return cli_value, "cli"

    # 2) environment variables
    for key in ENV_KEY_CANDIDATES:
        val = os.environ.get(key)
        if val:
            return val, f"env:{key}"

    # 3) .env near the repository root (assumes this file lives in graphQL_python/)
    this_file = Path(__file__).resolve()
    repo_root = this_file.parents[1] if len(this_file.parents) >= 2 else Path.cwd()
    dotenv_paths = [repo_root / ".env", Path.cwd() / ".env"]

    for p in dotenv_paths:
        parsed = parse_dotenv(p)
        for key in ENV_KEY_CANDIDATES:
            if key in parsed and parsed[key]:
                return parsed[key], f".env:{p}:{key}"

    # 4) interactive (hidden) prompt
    return getpass.getpass("Enter mnemonic (seed phrase): "), "prompt"


def generate_ss58_address_from_mnemonic(mnemonic: str, ss58_prefix: int) -> str:
    """Given a mnemonic and SS58 prefix, return the SS58 address."""
    keypair = Keypair.create_from_mnemonic(mnemonic)
    return ss58_encode(keypair.public_key, ss58_format=ss58_prefix)


DEFAULT_NETWORKS = {
    "polkadot": 0,
    "kusama": 2,
    "enj_matrix": 1110,
    "enj_relay": 2135,
    "canary_matrix": 9030,
    "canary_relay": 69,
}

# Human-friendly display names for the Network column in the output table.
NETWORK_DISPLAY_NAMES = {
    "polkadot": "Polkadot",
    "kusama": "Kusama",
    "enj_matrix": "Enjin Matrixchain",
    "enj_relay": "Enjin Relaychain",
    "canary_matrix": "Canary Matrixchain",
    "canary_relay": "Canary Relaychain",
}


def network_display_name(key: str) -> str:
    """Return a human-readable display name for a network key.

    Falls back to replacing underscores with spaces and title-casing.
    """
    return NETWORK_DISPLAY_NAMES.get(key, key.replace("_", " ").title())


def main() -> None:
    p = argparse.ArgumentParser(description="Generate SS58 addresses from a mnemonic (from .env / env / prompt)")
    p.add_argument("--mnemonic", help="Provide mnemonic on the command line (overrides env/.env)")
    p.add_argument("--networks", nargs="*", help="One or more network keys to render (default: all)")
    args = p.parse_args()

    mnemonic, source = find_mnemonic(args.mnemonic)

    # Basic sanity check (do not print the mnemonic)
    word_count = len([w for w in mnemonic.split() if w.strip()])
    if word_count < 8:
        print("Warning: mnemonic looks short — prompting for confirmation.")
        mnemonic = getpass.getpass("Re-enter mnemonic (hidden): ")
        source = "prompt"

    chosen = DEFAULT_NETWORKS.keys() if not args.networks else args.networks

    # derive keypair once (avoid recreating per-network) and build rows
    keypair = Keypair.create_from_mnemonic(mnemonic)
    pubkey_hex = keypair.public_key.hex()
    rows = []

    for name in chosen:
        if name not in DEFAULT_NETWORKS:
            print(f"Unknown network '{name}' — skipping.")
            continue
        prefix = DEFAULT_NETWORKS[name]
        addr = ss58_encode(keypair.public_key, ss58_format=prefix)
        rows.append((network_display_name(name), prefix, addr))

    # human-readable table
    print()
    print("Substrate addresses")
    print("-" * 80)
    print(f"{'Network':<20}{'SS58':<8}{'Address'}")
    print("-" * 80)
    for name, prefix, addr in rows:
        print(f"{name:<20}{prefix:<8}{addr}")
    print("-" * 80)
    print(f"Public key (hex, truncated): {pubkey_hex[:16]}... (total {len(pubkey_hex)} hex chars)")
    print(f"Mnemonic source: {source}")


if __name__ == "__main__":
    main()
