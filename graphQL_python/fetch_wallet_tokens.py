"""Fetch wallet tokens — query tokens held by a specified wallet address.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

# Enjin Platform Cloud
query = '''
  query FetchingWalletTokens{
  GetWallet(account: "<TARGET_ADDRESS>"){
    tokenAccounts{
    pageInfo{
      hasNextPage #Returns whether there's a next page or not
    }
    edges{
      node{
      token{
        tokenId
      }
      balance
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
  log_error('fetch_wallet_tokens failed', exc=e, context={'endpoint': endpoint})
  raise


#--------- Matrixchain Indexer ----------
"""
query = '''
query MyQuery
(
    $account: String!
){
  accounts(where: {address_eq: $account}) {
    tokenAccounts {
      balance
      token {
        tokenId
        metadata {
          name
        }
      }
    }
  }
}
'''

variables = {
    'account': '<TARGET_ADDRESS>'
}

response = requests.post('https://blockchain-matrix-indexer.prod.enjops.com/graphql',
	json={'query': query, 'variables': variables},
	headers={'Content-Type': 'application/json'}
)

print(response.json())

"""