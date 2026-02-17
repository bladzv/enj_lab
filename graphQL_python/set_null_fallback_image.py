import requests
"""Replace or fix null fallback images in collection metadata."""

from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

def prompt_int(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        try:
            return int(v)
        except ValueError:
            print("Please enter a valid integer.")

collection_id = prompt_int('Enter collection ID to scan for null fallback images')

query = '''
    query MyQuery($collectionId: BigInt!) {
    tokens(where: {metadata: {fallbackImage_isNull: true}, AND: {collection: {collectionId_eq: $collectionId}}, supply_not_eq: "0"}) {
        tokenId
        id
    }
    }
'''

variables = {'collectionId': collection_id}

# Prefer an indexer endpoint if provided; otherwise fall back to platform endpoint
config = get_platform_config()
import os
endpoint = os.environ.get('INDEXER_ENDPOINT', config.get('indexer_endpoint') or config.get('endpoint'))
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

try:
    response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
    pretty_print_response(response)
except Exception as e:
    log_error('null_fallbackimage failed', exc=e, context={'endpoint': endpoint})
    raise