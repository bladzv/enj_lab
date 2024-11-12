import requests

#List of dictionaries (not ready for GraphQL mutation)
"""
def generate_batch_transfer_mutation(collection_id, account, signing_account, token_count):
    # Create the recipients list
    recipients = [
        {
            "account": account,
            "simpleParams": {
                "tokenId": {"integer": str(i)},
                "amount": "1"
            }
        }
        for i in range(1, token_count + 1)
    ]
"""

#Single string of recipients (ready for GraphQL mutation)
def generate_batch_transfer_mutation(collection_id, account, signing_account, token_count):
    # Create the recipients list as a string with unquoted keys
    recipients = ', '.join([
        f"{{account: \"{account}\", simpleParams: {{tokenId: {{integer: \"{i}\"}}, amount: \"1\"}}}}"
        for i in range(31, token_count + 1)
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
collection_id = "93095"
account = "<RECIPIENT_ADDRESS>"
signing_account = "<SIGNING_ADDRESS>"
token_count = 200

# Generate the mutation
query = generate_batch_transfer_mutation(collection_id, account, signing_account, token_count)

#Production
"""
variables = {
'recipient': '<RECIPIENT_ADDRESS>',
'collectionId': 4127,
'integer': i,
}

platform_token = "<PLATFORM_TOKEN>"

response = requests.post('https://platform.enjin.io/graphql/',
    json={'query': query, 'variables': variables},
    headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)
print(response.json())
"""

#-----------------------------------------------------------------------------------
# Canary 

try:
    platform_token = "<PLATFORM_TOKEN>"

    response = requests.post('https://platform.canary.enjin.io/graphql',
        json={'query': query},
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )

    print(response.json())
except:
    print(query)

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")