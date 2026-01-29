"""Set collection attribute — update a collection's metadata attribute via GraphQL.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

query = '''
  mutation MyMutation {
  SetCollectionAttribute(
    collectionId: "82684"
    key: "media"
    value: "[{\"url\":\"https://images.pexels.com/photos/159393/gamepad-video-game-controller-game-controller-controller-159393.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2\",\"type\":\"image/jpeg\"},{\"url\":\"https://images.pexels.com/photos/159393/gamepad-video-game-controller-game-controller-controller-159393.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2\"}]"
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
  print(response.json())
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

response = requests.post('https://blockchain-matrix-indexer.prod.enjops.com/graphql',
	json={'query': query, 'variables': variables},
	headers={'Content-Type': 'application/json'}
)

print(response.json())

"""