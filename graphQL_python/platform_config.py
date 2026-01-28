import os
import sys

def get_platform_config(interactive=True):
    """Return a dict with keys: network, endpoint, token.

    Priority for token resolution:
      1. PLATFORM_TOKEN_CANARY or PLATFORM_TOKEN_MAINNET
      2. PLATFORM_TOKEN
    If interactive and PLATFORM_NETWORK is not set, prompt the user.
    Exits with error if no token is found.
    """
    network = os.environ.get('PLATFORM_NETWORK')
    if not network and interactive:
        try:
            network = input('Select network (canary/mainnet) [canary]: ').strip() or 'canary'
        except EOFError:
            network = 'canary'

    network = (network or 'canary').lower()

    if network in ('canary', 'test', 'dev'):
        endpoint = 'https://platform.canary.enjin.io/graphql'
        token = os.environ.get('PLATFORM_TOKEN_CANARY') or os.environ.get('PLATFORM_TOKEN')
    elif network in ('mainnet', 'prod', 'production'):
        endpoint = 'https://platform.enjin.io/graphql'
        token = os.environ.get('PLATFORM_TOKEN_MAINNET') or os.environ.get('PLATFORM_TOKEN')
    else:
        print(f'Unknown network: {network}')
        sys.exit(1)

    if not token:
        print(f'Missing platform token for {network}. Set env var PLATFORM_TOKEN_{network.upper()} or PLATFORM_TOKEN')
        sys.exit(1)

    return {'network': network, 'endpoint': endpoint, 'token': token}
