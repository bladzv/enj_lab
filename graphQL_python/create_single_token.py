"""Create token helper — sends GraphQL mutation to create tokens on the platform.

Example usage: run directly after exporting required env vars for network and token.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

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

def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")


def prompt_int(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        try:
            return int(v)
        except ValueError:
            print("Please enter a valid integer.")

recipient = prompt_nonempty('Recipient address')
collection_id = prompt_int('Collection ID')
token_id1 = prompt_int('Token ID 1')
token_id2 = prompt_int('Token ID 2')
initial_supply = prompt_int('Initial supply')
cap = input('Cap (default INFINITE): ').strip() or 'INFINITE'

variables = {
  'recipient': recipient,
  'collection_id': collection_id,
  'token_id1': token_id1,
  'token_id2': token_id2,
  'initial_supply': initial_supply,
  'cap': cap
}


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
    log_error('create_token failed', exc=e, context={'endpoint': endpoint})
    raise