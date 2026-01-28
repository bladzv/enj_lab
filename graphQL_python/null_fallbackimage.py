import requests

query = '''
    query MyQuery {
    tokens(where: {metadata: {fallbackImage_isNull: true}, AND: {collection: {collectionId_eq: "2207"}}, supply_not_eq: "0"}) {
        tokenId
        id
    }
    }
'''

#platform_token = "<PLATFORM_TOKEN>"

response = requests.post('https://blockchain-matrix-indexer.prod.enjops.com/graphql',
	json={'query': query},
    from platform_config import get_platform_config
    config = get_platform_config()
    endpoint = config['endpoint']
    platform_token = config['token']
    #headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    headers={'Content-Type': 'application/json'}
)

print(response.json())