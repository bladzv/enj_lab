import requests

query = '''
  mutation CreateToken
  (
    $recipient: String!
    $collection_id: BigInt!
    $token_id1: BigInt
    $token_id2: BigInt
    $initial_supply: BigInt
    $cap: TokenMintCapType!
  ) {
    Create1: CreateToken(
      recipient: $recipient #The recipient of the initial supply
      collectionId: $collection_id #Set the collection ID
      params:{
        tokenId: {integer: $token_id1} #Set the token ID
        initialSupply: $initial_supply #Mint initial supply
        cap: {type: $cap}
        attributes: { key: "name", value: "TestToken#5" }} #Define supply type
    ) {
      id
      method
      state
    }
    Create2: CreateToken(
      recipient: $recipient #The recipient of the initial supply
      collectionId: $collection_id #Set the collection ID
      params:{
        tokenId: {integer: $token_id2} #Set the token ID
        initialSupply: $initial_supply #Mint initial supply
        cap: {type: $cap}
        attributes: { key: "name", value: "TestToken#6" }} #Define supply type
    ) {
      id
      method
      state
    }
  }
'''

variables = {
  'recipient': '<RECIPIENT_ADDRESS>',
  'collection_id': 1234,
  'token_id1': 5,
  'token_id2': 6,
  'initial_supply': 44,
  'cap': 'INFINITE'
}

platform_token = "<PLATFORM_TOKEN>"

# Production
# response = requests.post('https://platform.enjin.io/graphql/',

# Canary
response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query, 'variables': variables},
  from platform_config import get_platform_config
  config = get_platform_config()
  endpoint = config['endpoint']
  platform_token = config['token']
  headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)
print(response.json())