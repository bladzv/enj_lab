import requests

query = '''
    query MyQuery {
    GetCollection(collectionId: "1234") {
        maxTokenCount
        maxTokenSupply
        forceSingleMint
        frozen
        }
    }
'''


platform_token = "<PLATFORM_TOKEN>"

# Production
# response = requests.post('https://platform.enjin.io/graphql/',

# Canary
response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
	headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)
print(response.json())
