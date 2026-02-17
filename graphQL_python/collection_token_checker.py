import time
"""Checker script — run validation or status checks against Enjin GraphQL APIs."""

import requests
import json
from platform_config import get_platform_config
from logging_helper import log_error

def prompt_int(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")


first_id = prompt_int("Enter the first token ID")
last_id = prompt_int("Enter the last token ID")
if first_id > last_id:
    print("First token ID is greater than last token ID — swapping values.")
    first_id, last_id = last_id, first_id

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

for i in range(first_id, last_id + 1):
    query = '''
    query MyQuery($collectionId: BigInt!, $integer: BigInt) {
    GetToken(collectionId: $collectionId, tokenId: { integer: $integer }) {
        tokenId
        supply
        }
    }
    '''
    
    collection_id = int(input("Enter the collection ID: "))
    variables = {
        'collectionId': collection_id,
        'integer': i,
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        checker = response.json()

        try:
            token_supply = checker['data']['GetToken']['supply']
            print(f"Checking Token #{i} : Exists with {token_supply} supply")
        except Exception:
            try:
                error_message = checker['errors'][0]['extensions']['validation']['tokenId'][0]
                print(f"Checking Token #{i} : {error_message}")
            except Exception:
                error = checker['errors'][0]['message']
                print(f"Checking Token #{i} : {error}")

    except Exception as e:
        log_error('checker_script failed', exc=e, context={'endpoint': endpoint, 'tokenIndex': i})
        raise

    time.sleep(3)


print("----- SCRIPT EXECUTED SUCCESSFULLY -----")