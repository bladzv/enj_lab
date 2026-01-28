import time
import requests
import json

ids = []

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

    platform_token = "<PLATFORM_TOKEN>"

    # Canary
    #response = requests.post('https://platform.canary.enjin.io/graphql',

    # Production
    response = requests.post('https://platform.enjin.io/graphql/',
        json={'query': query, 'variables': variables},
        from platform_config import get_platform_config
        config = get_platform_config()
        endpoint = config['endpoint']
        platform_token = config['token']
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    #print(response.json())

    checker = response.json()

    try:
        txnID = checker['data']['Infuse']['id']
        print(f"ID: {txnID}\n")

    except:
        try:
            #(IndexError, KeyError)
            error_message = checker['errors'][0]['extensions']['validation']['tokenId'][0]
            print(f"Checking Token #{i} : {error_message}")
        
        except:
            error = checker['errors'][0]['message']
            print(f"Checking Token #{i} : {error}")


    time.sleep(6)



print("\n----- SCRIPT EXECUTED SUCCESSFULLY -----")