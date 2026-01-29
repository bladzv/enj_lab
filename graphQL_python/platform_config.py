"""Platform config helper — resolve network, endpoint, and required token.

This module enforces using network-specific tokens: `PLATFORM_TOKEN_CANARY` or
`PLATFORM_TOKEN_MAINNET` depending on `PLATFORM_NETWORK`.
"""

import os
import sys

def get_platform_config(interactive=True):
    """Return a dict with keys: network, endpoint, token.

    If interactive and PLATFORM_NETWORK is not set, prompt the user.
    Exits with error if no token is found.
    """
    # Backwards-compatible: if env var exists, use it; otherwise ask the user.
    network = os.environ.get('PLATFORM_NETWORK')
    if not network and interactive:
        try:
            prompt = (
                "Select network:\n"
                "  1) Mainnet\n"
                "  2) Canary (default)\n"
                "Enter 1 or 2 [2]: "
            )
            choice = input(prompt).strip() or '2'
        except EOFError:
            choice = '2'

        if choice == '1':
            network = 'mainnet'
        else:
            network = 'canary'

    network = (network or 'canary').lower()

    if network in ('canary', 'test', 'dev'):
        endpoint = 'https://platform.canary.enjin.io/graphql'
        token = os.environ.get('PLATFORM_TOKEN_CANARY')
    elif network in ('mainnet', 'prod', 'production'):
        endpoint = 'https://platform.enjin.io/graphql'
        token = os.environ.get('PLATFORM_TOKEN_MAINNET')
    else:
        print(f'Unknown network: {network}')
        sys.exit(1)

    if not token:
        print(f'Missing platform token for {network}. Set env var PLATFORM_TOKEN_{network.upper()}')
        sys.exit(1)

    return {'network': network, 'endpoint': endpoint, 'token': token}
