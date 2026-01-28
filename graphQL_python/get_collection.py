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
    from platform_config import get_platform_config
    config = get_platform_config()
    endpoint = config['endpoint']
    platform_token = config['token']
    headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)
print(response.json())
