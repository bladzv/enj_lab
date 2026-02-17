"""Fetch wallet tokens — query tokens held by a specified wallet address.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

# Prompt for network/token BEFORE other input
config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')

# Enjin Platform Cloud

def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")

target_address = prompt_nonempty("Enter the target wallet address")
query = f'''
  query FetchingWalletTokens{{
  GetWallet(account: "{target_address}"){{
    tokenAccounts{{
    pageInfo{{
      hasNextPage #Returns whether there's a next page or not
    }}
    edges{{
      node{{
      token{{
        tokenId
      }}
      balance
      }}
    }}
    }}
  }}
  }}
'''

try:
  response = requests.post(endpoint,
    json={'query': query},
    headers={'Content-Type': 'application/json', 'Authorization': platform_token}
  )
  pretty_print_response(response)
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
  'account': input("Enter the target wallet address for Matrixchain Indexer: ")
}


import os
indexer_endpoint = os.environ.get('INDEXER_ENDPOINT', 'https://blockchain-matrix-indexer.prod.enjops.com/graphql')
response = requests.post(indexer_endpoint,
  json={'query': query, 'variables': variables},
  headers={'Content-Type': 'application/json'}
)

print(response.json())

"""