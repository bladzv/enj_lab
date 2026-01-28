import requests
from platform_config import get_platform_config

first_id = 1
last_id = 200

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
collection_id = "<COLLECTION_ID>"
account = "<RECIPIENT_ADDRESS>"
signing_account = "<SIGNING_ADDRESS>"

# Generate the mutation
query = generate_batch_transfer_mutation(collection_id, account, signing_account, last_id)

try:
    platform_token = "<PLATFORM_TOKEN>"
    # Production
    # response = requests.post('https://platform.enjin.io/graphql/',
    
    # Canary
    response = requests.post('https://platform.canary.enjin.io/graphql',
        json={'query': query},
        config = get_platform_config()
        endpoint = config['endpoint']
        platform_token = config['token']
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    print(response.json())

except:
    print(query)

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")