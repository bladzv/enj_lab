"""Auto-range GraphQL query helper — runs paginated queries over ranges."""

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

def prompt_int(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        try:
            return int(v)
        except ValueError:
            print("Please enter a valid integer.")

first_id = prompt_int("Enter the first token ID")
last_id = prompt_int("Enter the last token ID")
if first_id > last_id:
    print("First token ID is greater than last token ID — swapping values.")
    first_id, last_id = last_id, first_id

# Function to generate a single string of recipients in JSON format
def generate_batch_transfer_mutation(collection_id, account, signing_account, token_count):
    recipients = ', '.join([
        f"{{account: \"{account}\", simpleParams: {{tokenId: {{integer: \"{i}\"}}, amount: \"1\"}}}}"
        for i in range(first_id, last_id + 1)
    ])

    # Construct the mutation string
    mutation = f'''
    mutation MyMutation {{
      BatchTransfer(
        collectionId: "{collection_id}"
        recipients: [{recipients}]
        continueOnFailure: true
        signingAccount: "{signing_account}"
      ) {{
        id
        method
        network
        state
      }}
    }}
    '''
    
    return mutation

# Parameters
def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")

collection_id = prompt_nonempty("Enter the collection ID")
account = prompt_nonempty("Enter the recipient address")
signing_account = prompt_nonempty("Enter the signing address")

# Generate the mutation
query = generate_batch_transfer_mutation(collection_id, account, signing_account, last_id)

# (network config already resolved above)

try:
    response = requests.post(endpoint, json={'query': query}, headers=headers)
    from logging_helper import pretty_print_response
    pretty_print_response(response)
except Exception as e:
    log_error('auto_range_query failed', exc=e, context={'endpoint': endpoint})
    print(query)

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")
print("----- SCRIPT EXECUTED SUCCESSFULLY -----")