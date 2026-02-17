"""Set collection attribute — update a collection's metadata attribute via GraphQL.
"""

import requests
import os
import json
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

query = '''
  mutation SetCollectionAttributeMutation($collectionId: BigInt!, $value: String!) {
  SetCollectionAttribute(
    collectionId: $collectionId
    key: "media"
    value: $value
  ) {
    id
    state
  }
  }
'''

# --- interactive prompts for collection ID and optional image URL ---

def prompt_int(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")


def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")

collection_id = prompt_int("Enter the collection ID")
image_url = input("Enter image URL [press Enter to use EXAMPLE_IMAGE_URL/default]: ").strip() or os.environ.get('EXAMPLE_IMAGE_URL', 'https://images.pexels.com/photos/159393/gamepad-video-game-controller-game-controller-controller-159393.jpeg?auto=compress&cs=tinysrgb&w=1260&h=750&dpr=2')
value = json.dumps([{"url": image_url, "type": "image/jpeg"}])
variables = { 'collectionId': collection_id, 'value': value }

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config['token']

try:
  response = requests.post(endpoint,
    json={'query': query, 'variables': variables},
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