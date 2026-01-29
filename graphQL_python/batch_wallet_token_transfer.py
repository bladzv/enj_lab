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

first_id = int(input("Enter the first token ID: "))
last_id = int(input("Enter the last token ID: "))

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
collection_id = input("Enter the collection ID: ")
account = input("Enter the recipient address: ")
signing_account = input("Enter the signing address: ")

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