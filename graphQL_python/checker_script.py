import time
import requests
import json

for i in range(1,201):
    query = '''
    query MyQuery($collectionId: BigInt!, $integer: BigInt) {
    GetToken(collectionId: $collectionId, tokenId: { integer: $integer }) {
        tokenId
        supply
        }
    }
    '''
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