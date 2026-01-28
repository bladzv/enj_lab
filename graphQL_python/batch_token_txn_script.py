import requests

first_id = 1
last_id = 200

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

    # Burn Token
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

    variables = {
    'collectionId': 1234,
    'integer': i,
    }

    platform_token = "<PLATFORM_TOKEN>"

    # Production
    #response = requests.post('https://platform.enjin.io/graphql/',

    # Canary
    response = requests.post('https://platform.canary.enjin.io/graphql',
        json={'query': query, 'variables': variables},
        from platform_config import get_platform_config
        config = get_platform_config()
        endpoint = config['endpoint']
        platform_token = config['token']
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    print(response.json())

print("----- SCRIPT EXECUTED SUCCESSFULLY -----")