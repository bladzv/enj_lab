"""Get pending events — fetch pending events from the platform GraphQL endpoint.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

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

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config['token']

try:
    response = requests.post(endpoint,
      json={'query': query},
      headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    pretty_print_response(response)
except Exception as e:
    log_error('get_pending_events failed', exc=e, context={'endpoint': endpoint})
    raise

# Still trying to prettify the output directly
# prettify_response = json.loads(set(response.json()))
# print(json.dumps(prettify_response, indent=4))