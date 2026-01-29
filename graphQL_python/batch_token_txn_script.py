"""Batch token transaction script — submit multiple token transactions in bulk."""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

first_id = 1
last_id = 200

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

# Creates or burns tokens based on `first_id` and `last_id` of token IDs
for i in range(first_id, last_id + 1):
    # Create Token
    print(f"Creating Token #{i}: ")
    query = '''
        mutation MyMutation($collectionId: BigInt!, $integer: BigInt) {
        CreateToken(
            collectionId: $collectionId
            params: { tokenId: { integer: $integer } }
            recipient: "<RECIPIENT_ADDRESS>"
        ) {
            id
            method
            network
            state
        }
        }
    '''

    variables = {
        'collectionId': 1234,
        'integer': i,
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        print(response.json())
    except Exception as e:
        log_error('batch_token_txn_script failed', exc=e, context={'endpoint': endpoint, 'tokenIndex': i})
        raise

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")