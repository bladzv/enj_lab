"""Get token-managed wallet — retrieves managed wallet info by external IDs.

Typical use: provide external wallet IDs to retrieve associated account addresses.
"""

import requests
from platform_config import get_platform_config
from logging_helper import log_error

external_ids = input("Enter external IDs (comma-separated): ").split(",")
external_ids = [eid.strip() for eid in external_ids if eid.strip()]
external_ids_str = ', '.join(f'\"{eid}\"' for eid in external_ids)

query = f'''
query MyQuery {{
  GetWallets(externalIds: [{external_ids_str}]) {{
    edges {{
      node {{
        account {{
          address
        }}
      }}
    }}
  }}
}}
'''

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config['token']

try:
    response = requests.post(
        endpoint,
        json={'query': query},
        headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    print(response.json())
except Exception as e:
    log_error('get_token_managed_wallet failed', exc=e, context={'endpoint': endpoint})
    raise