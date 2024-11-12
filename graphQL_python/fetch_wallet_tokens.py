import requests


#Platform Canary

query = '''
    query FetchingWalletTokens{
    GetWallet(account: "<TARGET_ADDRESS>"){
        tokenAccounts{
        pageInfo{
            hasNextPage #Returns whether there's a next page or not
        }
        edges{
            node{
            token{
                tokenId
            }
            balance
            }
        }
        }
    }
    }
'''

platform_token = "<PLATFORM_TOKEN>"

response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
	headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)

print(response.json())


#Matrix Indexer
"""
query = '''
query MyQuery
(
    $account: String!
){
  accounts(where: {address_eq: $account}) {
    tokenAccounts {
      balance
      token {
        tokenId
        metadata {
          name
        }
      }
    }
  }
}
'''

variables = {
    'account': '<TARGET_ADDRESS>'
}

response = requests.post('https://blockchain-matrix-indexer.prod.enjops.com/graphql',
	json={'query': query, 'variables': variables},
	headers={'Content-Type': 'application/json'}
)

print(response.json())

"""