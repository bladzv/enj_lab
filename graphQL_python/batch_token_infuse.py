import time
"""Batch-infuse helper — perform bulk 'infuse' operations for tokens."""

import requests
import json
from platform_config import get_platform_config
from logging_helper import log_error

ids = []

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

# Infuse ENJ to all tokenIDs in "ids".
for i in ids:
    amount = 1000000000000000000
    collectionId = 3044

    print(f"Infusing {amount / (10 ** 18)} ENJ to Token {collectionId}-{i}: ")
    query = '''
        mutation MyMutation($collectionId: BigInt!, $integer: BigInt, $amount: BigInt!) {
            Infuse(
                amount: $amount
                collectionId: $collectionId
                tokenId: { integer: $integer }
            ) {
                id
                method
                state
            }
        }
    '''

    variables = {
        'collectionId': collectionId,
        'integer': i,
        'amount': str(amount)
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        checker = response.json()
        # Optionally print full response for debugging
        # from logging_helper import pretty_print_response
        # pretty_print_response(response)

        try:
            txnID = checker['data']['Infuse']['id']
            print(f"ID: {txnID}\n")
        except Exception:
            try:
                error_message = checker['errors'][0]['extensions']['validation']['tokenId'][0]
                print(f"Checking Token #{i} : {error_message}")
            except Exception:
                error = checker['errors'][0]['message']
                print(f"Checking Token #{i} : {error}")

    except Exception as e:
        log_error('batch_infuse failed', exc=e, context={'endpoint': endpoint, 'collectionId': collectionId, 'tokenIndex': i})
        raise

    time.sleep(6)


print("\n----- SCRIPT EXECUTED SUCCESSFULLY -----")