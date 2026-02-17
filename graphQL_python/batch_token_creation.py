"""Batch token transaction script — submit multiple token transactions in bulk."""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

# Prompt for network/token BEFORE any other input or processing
config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

# --- validated runtime prompts for user-provided variables ---
def prompt_int(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")


def prompt_nonempty(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        if val:
            return val
        print("Input cannot be empty.")

first_id = prompt_int("Enter the first token ID")
last_id = prompt_int("Enter the last token ID")

# normalize range if user accidentally reversed them
if first_id > last_id:
    print("First token ID is greater than last token ID — swapping values.")
    first_id, last_id = last_id, first_id

collection_id = prompt_int("Enter the collection ID")
recipient_address = prompt_nonempty("Enter the recipient address")

print(f"\nAbout to create tokens #{first_id}..#{last_id} in collection {collection_id} to recipient {recipient_address}")
if input("Proceed? (y/N): ").strip().lower() != 'y':
    print("Aborted by user.")
    exit(0)

for i in range(first_id, last_id + 1):
    print(f"Creating Token #{i}: ")
    query = '''
        mutation MyMutation($collectionId: BigInt!, $integer: BigInt, $recipient: String!) {
          CreateToken(
            collectionId: $collectionId
            params: { tokenId: { integer: $integer } }
            recipient: $recipient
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
        'recipient': recipient_address,
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        pretty_print_response(response)
    except Exception as e:
        import traceback
        print("Error during requests.post() or response handling:")
        traceback.print_exc()
        # If a response object exists, surface HTTP status and a truncated body for debugging
        if 'response' in locals() and hasattr(response, 'status_code'):
            try:
                print(f"Response status: {response.status_code}")
                body = response.text
                if body and len(body) > 1000:
                    print(body[:1000] + "\n...[truncated]")
                else:
                    print(body)
            except Exception:
                pass
        log_error('batch_token_txn_script failed', exc=e, context={'endpoint': endpoint, 'tokenIndex': i})
        raise

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")