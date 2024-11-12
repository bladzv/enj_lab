import requests

query = '''
    query MyQuery {
    claimRequests(orderBy: createdAt_DESC, limit: 100, offset: 0, where: {account_containsInsensitive: "<ETHEREUM_ADDRESS>"}) {
        amountBurned
        id
        isClaimed
        isEfiToken
        isRejected
        amountClaimable
        createdBlock
        extrinsicIndex
        hash
        createdAt
        account
    }
    }
'''

#platform_token = "<PLATFORM_TOKEN>"

response = requests.post('https://blockchain-matrix-indexer.prod.enjops.com/graphql',
	json={'query': query},
	#headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    headers={'Content-Type': 'application/json'}
)

print(response.json())