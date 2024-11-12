import requests

query = '''
    query MyQuery {
    GetCollection(collectionId: "82092") {
        maxTokenCount
        maxTokenSupply
        forceSingleMint
        frozen
        }
    }
'''


platform_token = "<PLATFORM_TOKEN>"

response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
	headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)
print(response.json())
