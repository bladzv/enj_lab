"""Get token-managed wallet — retrieves managed wallet info by external IDs.

Typical use: provide external wallet IDs to retrieve associated account addresses.
"""


import requests
from platform_config import get_platform_config
from logging_helper import log_error
from logging_helper import pretty_print_response

# Prompt for network/token BEFORE other input
config = get_platform_config()
endpoint = config['endpoint']
platform_token = config['token']

def prompt_csv(prompt_text):
    while True:
        s = input(f"{prompt_text}: ").strip()
        if s:
            return [p.strip() for p in s.split(',') if p.strip()]
        print("Input cannot be empty.")

external_ids = prompt_csv("Enter external IDs (comma-separated)")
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

try:
    response = requests.post(
      endpoint,
      json={'query': query},
      headers={'Content-Type': 'application/json', 'Authorization': platform_token}
    )
    pretty_print_response(response)
except Exception as e:
    log_error('get_token_managed_wallet failed', exc=e, context={'endpoint': endpoint})
    raise