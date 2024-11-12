import requests
#import json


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

response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
	headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)

print(response.json())

"""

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

response = requests.post('https://platform.canary.enjin.io/graphql',
	json={'query': query},
	headers={'Content-Type': 'application/json', 'Authorization': platform_token}
)

prettify_response = json.loads(set(response.json()))

print(json.dumps(prettify_response, indent=4))

"""