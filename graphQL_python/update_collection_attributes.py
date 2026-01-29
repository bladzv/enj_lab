"""Set collection attribute — update a collection's metadata attribute via GraphQL.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

query = '''
  mutation MyMutation {
  SetCollectionAttribute(
    collectionId: "82684"
    key: "media"
    value: "[{\"url\":\"" + os.environ.get('EXAMPLE_IMAGE_URL', 'https://images.pexels.com/photos/159393/gamepad-video-game-controller-game-controller-controller-159393.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2') + "\",\"type\":\"image/jpeg\"}]"
  ) {
    id
    state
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
  pretty_print_response(response)
except Exception as e:
  log_error('set_collection_attribute failed', exc=e, context={'endpoint': endpoint})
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
    'account': '<PLATFORM_TOKEN>'
}


import os
indexer_endpoint = os.environ.get('INDEXER_ENDPOINT', 'https://blockchain-matrix-indexer.prod.enjops.com/graphql')
response = requests.post(indexer_endpoint,
  json={'query': query, 'variables': variables},
  headers={'Content-Type': 'application/json'}
)

print(response.json())

"""