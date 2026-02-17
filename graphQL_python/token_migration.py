"""Token migration helper — query claim requests or migration-related data from indexer.

This script now sources `PLATFORM_NETWORK` and network-specific tokens from
`platform_config.get_platform_config()` so it uses the `.env` values when present.
It will fall back to the previous hard-coded indexer endpoint only if no endpoint
can be determined from environment/config.
"""

import os
import requests
from platform_config import get_platform_config
from logging_helper import pretty_print_response

config = get_platform_config()

# Allow overriding the indexer endpoint via an env var; otherwise use platform endpoint
endpoint = os.environ.get(
    'INDEXER_ENDPOINT',
    config.get('endpoint')
)

def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")

account = prompt_nonempty('Enter account fragment to filter (case-insensitive)')

query = '''
    query MyQuery($account: String!) {
    claimRequests(orderBy: createdAt_DESC, limit: 100, offset: 0, where: {account_containsInsensitive: $account}) {
        amountBurned
        id
        isClaimed
        isEfiToken
        isRejected
        amountClaimable
        createdBlock
        extrinsicIndex
        hash
        createdAt
        account
    }
    }
'''

variables = {'account': account}

headers = {'Content-Type': 'application/json'}
token = config.get('token')
if token:
    headers['Authorization'] = token

try:
    response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
    try:
        pretty_print_response(response)
    except ValueError:
        print('Non-JSON response:', response.text)
except Exception as e:
    from logging_helper import log_error
    log_error('token_migration network request failed', exc=e, context={'endpoint': endpoint})
    raise