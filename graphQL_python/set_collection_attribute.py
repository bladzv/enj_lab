import requests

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

platform_token = "<PLATFORM_TOKEN>"

# Production
# response = requests.post('https://platform.enjin.io/graphql/',

# Canary
response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
  from platform_config import get_platform_config
  config = get_platform_config()
  endpoint = config['endpoint']
  platform_token = config['token']
  headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)

print(response.json())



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