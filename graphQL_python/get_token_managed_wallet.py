import requests

# Querying the complete token info
"""
query = '''
    query GetToken {
    GetToken(
        collectionId: 82092
        tokenId: {integer:3}
    ) {
        tokenId
        supply
        cap
        capSupply
        isFrozen
        minimumBalance
        unitPrice
        mintDeposit
        attributeCount
        nonFungible
        metadata
        collection {
        collectionId
        }
        attributes {
        key
        value
        }
        accounts {
        totalCount
        pageInfo {
            hasNextPage
            hasPreviousPage
            startCursor
            endCursor
        }
        edges {
            cursor
            node {
            balance
            reservedBalance
            isFrozen
            wallet {
                account {
                publicKey
                address
                }
            }
            approvals {
                amount
                expiration
                wallet {
                account {
                    publicKey
                    address
                }
                }
            }
            namedReserves {
                pallet
                amount
            }
            }
        }
        }
    }
    }
'''
"""

# Querying the managed wallets
query = '''
query MyQuery {
  GetWallets(externalIds: ["player1", "player2"]) {
    edges {
      node {
        account {
          address
        }
      }
    }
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