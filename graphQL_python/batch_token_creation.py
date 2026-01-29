"""Batch token transaction script — submit multiple token transactions in bulk."""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

# Prompt for network/token BEFORE any other input or processing
config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

first_id = int(input("Enter the first token ID: "))
last_id = int(input("Enter the last token ID: "))

# Creates or burns tokens based on `first_id` and `last_id` of token IDs

collection_id = int(input("Enter the collection ID: "))
recipient_address = input("Enter the recipient address: ")

for i in range(first_id, last_id + 1):
    print(f"Creating Token #{i}: ")
    query = '''
        mutation MyMutation($collectionId: BigInt!, $integer: BigInt) {
        CreateToken(
            collectionId: $collectionId
            params: { tokenId: { integer: $integer } }
            recipient: """ + recipient_address + """
        ) {
            id
            method
            network
            state
        }
        }
    '''

    variables = {
        'collectionId': collection_id,
        'integer': i,
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        from logging_helper import pretty_print_response
        pretty_print_response(response)
    except Exception as e:
        log_error('batch_token_txn_script failed', exc=e, context={'endpoint': endpoint, 'tokenIndex': i})
        raise

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")