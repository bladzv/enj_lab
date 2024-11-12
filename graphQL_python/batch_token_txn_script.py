import requests

for i in range(1,201):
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

    """
    print(f"Burning Token #{i}: ")
    query = '''
    mutation MyMutation($collectionId: BigInt!, $integer: BigInt) {
    Burn(
        collectionId: $collectionId
        params: { tokenId: { integer: $integer }, amount: "1", removeTokenStorage: true }
    ) {
        id
    }
    }
    '''
    """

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

    variables = {
    'collectionId': 93095,
    'integer': i,
    }

    platform_token = "<PLATFORM_TOKEN>"

    response = requests.post('https://platform.canary.enjin.io/graphql',
        json={'query': query, 'variables': variables},
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    print(response.json())

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")