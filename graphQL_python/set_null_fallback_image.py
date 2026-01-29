import requests
"""Replace or fix null fallback images in collection metadata."""

from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

query = '''
    query MyQuery {
    tokens(where: {metadata: {fallbackImage_isNull: true}, AND: {collection: {collectionId_eq: "2207"}}, supply_not_eq: "0"}) {
        tokenId
        id
    }
    }
'''

# Prefer an indexer endpoint if provided; otherwise fall back to platform endpoint
config = get_platform_config()
import os
endpoint = os.environ.get('INDEXER_ENDPOINT', config.get('indexer_endpoint') or config.get('endpoint'))
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

try:
    response = requests.post(endpoint, json={'query': query}, headers=headers)
    pretty_print_response(response)
except Exception as e:
    log_error('null_fallbackimage failed', exc=e, context={'endpoint': endpoint})
    raise