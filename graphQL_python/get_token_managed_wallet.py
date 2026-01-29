"""Get token-managed wallet — retrieves managed wallet info by external IDs.

Typical use: provide external wallet IDs to retrieve associated account addresses.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

query = '''
query MyQuery {
  GetWallets(externalIds: ["player1", "player2"]) {
    edges {
      node {
        account {
          address
        }
      }
    }
  }
}
'''

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config['token']

try:
    response = requests.post(endpoint,
        json={'query': query},
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    print(response.json())
except Exception as e:
    log_error('get_token_managed_wallet failed', exc=e, context={'endpoint': endpoint})
    raise
import requests

# Querying the complete token info
"""
query = '''
    query GetToken {
    GetToken(
        collectionId: 82092
        tokenId: {integer:3}
    ) {
        tokenId
        supply
        cap
        capSupply
        isFrozen
        minimumBalance
        unitPrice
        mintDeposit
        attributeCount
        nonFungible
        metadata
        collection {
        collectionId
        }
        attributes {
        key
        value
        }
        accounts {
        totalCount
        pageInfo {
            hasNextPage
            hasPreviousPage
            startCursor
            endCursor
        }
        edges {
            cursor
            node {
            balance
            reservedBalance
            isFrozen
            wallet {
                account {
                publicKey
                address
                }
            }
            approvals {
                amount
                expiration
                wallet {
                account {
                    publicKey
                    address
                }
                }
            }
            namedReserves {
                pallet
                amount
            }
            }
        }
        }
    }
    }
'''
"""

# Querying the managed wallets
query = '''
query MyQuery {
  GetWallets(externalIds: ["player1", "player2"]) {
    edges {
      node {
        account {
          address
        }
      }
    }
  }
}
'''

platform_token = "<PLATFORM_TOKEN>"

# Production
# response = requests.post('https://platform.enjin.io/graphql/',

# Canary
  from platform_config import get_platform_config
  config = get_platform_config()
  endpoint = config['endpoint']
  platform_token = config['token']

  response = requests.post(endpoint,
  json={'query': query},
  """Get token-managed wallet — retrieves managed wallet info for a token.
  """

  headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)

print(response.json())