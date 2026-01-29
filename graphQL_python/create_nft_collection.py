"""Create collection mutation helper — issues CreateCollection GraphQL mutation.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

query = '''
  mutation CreateCollection ($forceSingleMint: Boolean!) {
    CreateCollection(mintPolicy: {forceSingleMint: $forceSingleMint}
    ) {
      id
      method
      state
    }
  }
'''

variables = {'forceSingleMint': False}

config = get_platform_config()
platform_token = config['token']
endpoint = config['endpoint']

try:
    response = requests.post(endpoint,
      json={'query': query, 'variables': variables},
      headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    pretty_print_response(response)
except Exception as e:
    log_error('create_collection failed', exc=e, context={'endpoint': endpoint})
    raise