"""Get collection details — fetches collection metadata via GraphQL."""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

# Prompt for network/token BEFORE other input
config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
  headers['Authorization'] = platform_token

def prompt_int(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        try:
            return int(v)
        except ValueError:
            print("Please enter a valid integer.")

collection_id = prompt_int("Enter the collection ID")
query = f'''
  query MyQuery {{
    GetCollection(collectionId: "{collection_id}") {{
      maxTokenCount
      maxTokenSupply
      forceSingleMint
      frozen
    }}
  }}
''' 

# (network config already resolved above)

try:
    response = requests.post(endpoint, json={'query': query}, headers=headers)
    pretty_print_response(response)
except Exception as e:
    log_error('get_collection failed', exc=e, context={'endpoint': endpoint})
    raise
