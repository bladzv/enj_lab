import time
"""Batch-infuse helper — perform bulk 'infuse' operations for tokens."""

import requests
import json
from platform_config import get_platform_config
from logging_helper import log_error, pretty_print_response

ids = []

config = get_platform_config()
endpoint = config['endpoint']
platform_token = config.get('token')
headers = {'Content-Type': 'application/json'}
if platform_token:
    headers['Authorization'] = platform_token

# --- validated runtime prompts for user-provided variables ---

def prompt_int(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer.")


def prompt_int_with_default(prompt_text, default):
    while True:
        val = input(f"{prompt_text} [{default}]: ").strip()
        if val == "":
            return int(default)
        try:
            return int(val)
        except ValueError:
            print("Please enter a valid integer or leave blank for default.")


def prompt_nonempty(prompt_text):
    while True:
        val = input(f"{prompt_text}: ").strip()
        if val:
            return val
        print("Input cannot be empty.")


def prompt_ids(prompt_text):
    """Accept comma-separated ids and ranges like `1,2,5-10` and return sorted list of ints."""
    while True:
        s = input(f"{prompt_text} (e.g. 1,2,5-10): ").strip()
        if not s:
            print("Input cannot be empty.")
            continue
        parts = [p.strip() for p in s.split(',') if p.strip()]
        ids_set = set()
        try:
            for part in parts:
                if '-' in part:
                    a, b = part.split('-', 1)
                    a = int(a); b = int(b)
                    if a > b:
                        a, b = b, a
                    ids_set.update(range(a, b + 1))
                else:
                    ids_set.add(int(part))
            return sorted(ids_set)
        except ValueError:
            print("Invalid format — use integers and ranges (e.g. 1,3,5-8).")


def prompt_amount(prompt_text):
    """Accept ENJ decimal (e.g. 1.5) or raw base units integer. Returns a string of base units."""
    while True:
        s = input(f"{prompt_text} (enter ENJ like 1.5 or raw base units integer): ").strip()
        if not s:
            print("Input cannot be empty.")
            continue
        try:
            if '.' in s:
                val = float(s)
                return str(int(val * (10 ** 18)))
            else:
                return str(int(s))
        except ValueError:
            print("Invalid number format.")


def prompt_yes_no(prompt_text, default='n'):
    v = input(f"{prompt_text} (y/N): ").strip().lower() or default
    return v in ('y', 'yes')

# gather interactive values
ids = prompt_ids("Enter token IDs to infuse")
collection_id = prompt_int("Enter the collection ID")
amount = prompt_amount("Enter amount to infuse")
delay = prompt_int_with_default("Delay between requests in seconds", 6)
debug_responses = prompt_yes_no("Print full responses for debugging?")

print(f"\nAbout to infuse {int(amount) / (10 ** 18)} ENJ to {len(ids)} token(s) in collection {collection_id}")
if not prompt_yes_no("Proceed?"):
    print("Aborted by user.")
    exit(0)


# Infuse ENJ to all tokenIDs in "ids".
for i in ids:
    print(f"Infusing {int(amount) / (10 ** 18)} ENJ to Token {collection_id}-{i}: ")
    query = '''
        mutation MyMutation($collectionId: BigInt!, $integer: BigInt, $amount: BigInt!) {
            Infuse(
                amount: $amount
                collectionId: $collectionId
                tokenId: { integer: $integer }
            ) {
                id
                method
                state
            }
        }
    '''

    variables = {
        'collectionId': collection_id,
        'integer': i,
        'amount': str(amount)
    }

    try:
        response = requests.post(endpoint, json={'query': query, 'variables': variables}, headers=headers)
        if debug_responses:
            pretty_print_response(response)
        checker = response.json()

        try:
            txnID = checker['data']['Infuse']['id']
            print(f"ID: {txnID}\n")
        except Exception:
            try:
                error_message = checker['errors'][0]['extensions']['validation']['tokenId'][0]
                print(f"Checking Token #{i} : {error_message}")
            except Exception:
                error = checker['errors'][0]['message']
                print(f"Checking Token #{i} : {error}")

    except Exception as e:
        import traceback
        print("Error during requests.post() or response handling:")
        traceback.print_exc()
        if 'response' in locals() and hasattr(response, 'status_code'):
            try:
                print(f"Response status: {response.status_code}")
                body = response.text
                if body and len(body) > 1000:
                    print(body[:1000] + "\n...[truncated]")
                else:
                    print(body)
            except Exception:
                pass
        log_error('batch_infuse failed', exc=e, context={'endpoint': endpoint, 'collectionId': collection_id, 'tokenIndex': i})
        raise
    time.sleep(delay)

print("\n----- SCRIPT EXECUTED SUCCESSFULLY -----")