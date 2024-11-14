import requests
# import json

query = '''
  query GetPendingEvents{
    GetPendingEvents{
      edges{
        node{
          name
          data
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

# Still trying to prettify the output directly
# prettify_response = json.loads(set(response.json()))
# print(json.dumps(prettify_response, indent=4))