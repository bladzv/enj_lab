"""Get collection details — fetches collection metadata via GraphQL."""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

query = '''
    query MyQuery {
    GetCollection(collectionId: "1234") {
        maxTokenCount
        maxTokenSupply
        forceSingleMint
        frozen
        }
    }
'''

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

try:
    response = requests.post(endpoint, json={'query': query}, headers=headers)
    print(response.json())
except Exception as e:
    log_error('get_collection failed', exc=e, context={'endpoint': endpoint})
    raise
