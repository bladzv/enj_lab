#!/usr/bin/env python3
"""
generate_enjin_address.py

Generate SS58 addresses (e.g. Enjin Matrixchain) from a list of hex-encoded public keys.
Compatible with macOS (Python ≥3.6). Looks for input files inside a `data` subdirectory.
"""

import argparse
import sys
from pathlib import Path

try:
    from scalecodec.utils.ss58 import ss58_encode
except ImportError:
    raise SystemExit(
        "Missing dependency: `scalecodec`. Install with `pip install scalecodec` "
        "or `pip install -r graphQL_python/requirements.txt`."
    )


def generate_ss58_address_from_public_key(pubkey_hex: str, ss58_prefix: int) -> str:
    """
    Given a hex-encoded public key and an SS58 prefix, return the SS58 address.

    :param pubkey_hex: Hex string of the 32-byte public key (with or without '0x' prefix).
    :param ss58_prefix: SS58 prefix for the target network.
    :return: SS58-encoded address.
    """
    hex_str = pubkey_hex.strip().lower()
    if hex_str.startswith('0x'):
        hex_str = hex_str[2:]

    try:
        pubkey_bytes = bytes.fromhex(hex_str)
    except ValueError:
        raise ValueError(f"Invalid hex public key: {pubkey_hex!r}")

    if len(pubkey_bytes) != 32:
        raise ValueError(f"Public key must be 32 bytes (got {len(pubkey_bytes)} bytes).")

    return ss58_encode(pubkey_bytes, ss58_format=ss58_prefix)


def main():
    # Ensure Python 3.6+
    if sys.version_info < (3, 6):
        print("Error: This script requires Python 3.6 or higher.", file=sys.stderr)
        sys.exit(1)

    parser = argparse.ArgumentParser(
        description="Generate SS58 addresses from a list of hex-encoded public keys."
    )
    parser.add_argument(
        "-i", "--input-file",
        help="Name of the text file listing one public key per line (located in ./data)."
    )
    parser.add_argument(
        "-s", "--ss58-prefix",
        type=int,
        default=1110,
        help="SS58 prefix (network). Default: 1110 (Enjin Matrixchain)."
    )

    args = parser.parse_args()

    # Prompt for filename if not provided
    if not args.input_file:
        try:
            args.input_file = input("Enter the filename (inside 'data') containing public keys: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nAborted.", file=sys.stderr)
            sys.exit(1)

    # Locate file: first try provided path, then data/<filename>
    input_path = Path(args.input_file)
    if not input_path.is_file():
        data_path = Path(__file__).parent / 'data' / args.input_file
        if data_path.is_file():
            input_path = data_path
        else:
            print(f"Error: File not found: {args.input_file} or ./data/{args.input_file}", file=sys.stderr)
            sys.exit(1)

    try:
        lines = input_path.read_text(encoding='utf-8').splitlines()
    except Exception as e:
        print(f"Error reading file: {e}", file=sys.stderr)
        sys.exit(1)

    print(f"\nGenerating SS58 addresses (prefix={args.ss58_prefix}) for keys in '{input_path}':\n")

    for idx, line in enumerate(lines, start=1):
        key = line.strip()
        if not key:
            continue  # skip blank lines
        try:
            address = generate_ss58_address_from_public_key(key, args.ss58_prefix)
            print(f"{idx:3d}. {key} → {address}")
        except ValueError as err:
            print(f"{idx:3d}. [Error] {err}", file=sys.stderr)


if __name__ == "__main__":
    main()
