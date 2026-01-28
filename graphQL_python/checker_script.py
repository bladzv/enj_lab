import time
import requests
import json

first_id = 1
last_id = 200

for i in range(first_id, last_id + 1):
    query = '''
    query MyQuery($collectionId: BigInt!, $integer: BigInt) {
    GetToken(collectionId: $collectionId, tokenId: { integer: $integer }) {
        tokenId
        supply
        }
    }
    '''
    
    variables = {
    'collectionId': 1234,
    'integer': i,
    }

    platform_token = "<PLATFORM_TOKEN>"

    # Production
    # response = requests.post('https://platform.enjin.io/graphql/',

    # Canary
    response = requests.post('https://platform.canary.enjin.io/graphql',
        json={'query': query, 'variables': variables},
        from platform_config import get_platform_config
        config = get_platform_config()
        endpoint = config['endpoint']
        platform_token = config['token']
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    
    checker = response.json()

    try:
        token_supply = checker['data']['GetToken']['supply']
        print(f"Checking Token #{i} : Exists with {token_supply} supply")

    except:
        try:
            #(IndexError, KeyError)
            error_message = checker['errors'][0]['extensions']['validation']['tokenId'][0]
            print(f"Checking Token #{i} : {error_message}")
        
        except:
            error = checker['errors'][0]['message']
            print(f"Checking Token #{i} : {error}")


    time.sleep(3)


print("----- SCRIPT EXECUTED SUCCESSFULLY -----")