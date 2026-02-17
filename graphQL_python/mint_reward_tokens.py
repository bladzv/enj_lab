# WORK IN PROGRESS
"""Mint rewards helper — script to mint reward tokens via GraphQL mutations.
"""

import requests
import os
import platform
import time
from platform_config import get_platform_config
from logging_helper import log_error

# Load network/token config from environment (.env) via platform_config
config = get_platform_config()

print("\n---------- START OF THE SCRIPT ---------\n")

# --- input helpers ---
def prompt_nonempty(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        if v:
            return v
        print("Input cannot be empty.")


def prompt_int(prompt_text):
    while True:
        v = input(f"{prompt_text}: ").strip()
        try:
            return int(v)
        except ValueError:
            print("Please enter a valid integer.")


def prompt_choice(prompt_text, choices):
    while True:
        v = input(f"{prompt_text} ({'/'.join(choices)}): ").strip()
        if v in choices:
            return v
        print(f"Please choose one of: {', '.join(choices)}")


def prompt_yes_no(prompt_text, default='n'):
    v = input(f"{prompt_text} (y/N): ").strip().lower() or default
    return v in ('y', 'yes')


# Print present working directory
def main():
    print(f"Your present working directory: {os.getcwd()}")

    # Objectives:
    # 1. Create batch rewards (multiple NFT) to a single address
    # 2. Mint rewards (NFT) to multiple addresses
    # 3. Mint rewards (MultiToken) to multiple addresses
    # 4. Batch infusion

    print("Enter \"1\" for creating multiple NFTs to a single address.\nEnter \"2\" for minting NFTs to multiple addresses.\nEnter \"3\" for minting MultiToken to multiple addresses.\nEnter \"4\" for batch infusion.\n")
    token_type = prompt_choice("What do you want to do?", ['1','2','3','4'])

    with open("data/recipients.txt","r") as file:
        recipients = file.read()
        recipients = recipients.split("\n")

    #print(recipients)

    # Sample Python match (switch-case). Requires Python 3.10.
    '''
    match token_type:
        case 1:
            print(0)
        case 2:
            print(0)
    '''

    # 1. Create batch rewards (multiple NFT) to a single address
    def create_NFT_singleadd():
        print("\nEnter the following details.\n\n")
        collection_ID = prompt_int("Collection ID")
        destination = prompt_nonempty("Recipient")
        token_ID = prompt_nonempty("Token ID")
        token_index = prompt_int("Starting Token Index")
        token_amount = prompt_int("Number of tokens to create")

        print(f"\nCreating the tokens from Collection {collection_ID} with the following token information for the wallet address {destination}:\n")
        
        for i in range(token_index, token_index + token_amount + 1):
            print(f"Token ID: {token_ID} | Index: {i}")

        '''
        print("\n\nQUERY:")

        recipients = ', '.join([
            f"{{account: \"{destination}\", createParams: {{tokenId: {{integer: \"{i}\"}}, amount: \"1\"}}}}"
            for i in range(token_index, token_amount + 1)
        ])
        print(recipients)
        '''

    # 2. Mint rewards (NFT) to multiple addresses
    def mint_NFT_manyadd():
        print("\nEnter the following details.\n\n")
        collection_ID = prompt_int("Collection ID")
        destination = prompt_nonempty("Name of the file that contains the list of recipients")

        with open(f"data/{destination}","r") as file:
            recipients = file.read()
            recipients = recipients.split("\n")

        token_ID = prompt_nonempty("Token ID")
        token_index = prompt_int("Starting Token Index")
        starting_token_index = token_index

        print(f"\nCreating the tokens from Collection {collection_ID} with the following information:\n")
        
        for i in recipients:
            print(f"Token ID: {token_ID} | Index: {token_index} | Recipient Wallet Address: {i}")
            token_index += 1

        print(f"\nStarting token index: {starting_token_index}")
        print(f"Last token index: {token_index - 1}")

        '''    
        print("\n\nQUERY:")

        recipients = ', '.join([
            f"{{account: \"{destination}\", createParams: {{tokenId: {{integer: \"{i}\"}}, amount: \"1\"}}}}"
            for i in range(token_index, token_amount + 1)
        ])
        print(recipients)
        '''

    # 3. Mint rewards (MultiToken) to multiple addresses
    def mint_multitoken_manyadd():
        return 0
    
    # 4. Batch infusion
    def batch_infusion():
        return 0


    if token_type == "1":
        create_NFT_singleadd()
    elif token_type == "2":
        mint_NFT_manyadd()
    elif token_type == "3":
        mint_multitoken_manyadd()
    elif token_type == "4":
        batch_infusion()
    else: 
        print(f"You entered \"{token_type}\" but the program only accepts one of the following as input: 1, 2, 3, 4")


    if prompt_yes_no("Do you want to do it again?"):

        # Get the name of the OS
        current_os = platform.system()
        if current_os == "Windows":
            os.system('cls')
        else:
            os.system('clear')

        main()
    else:
        print("\n\nExiting . . .\n")
        time.sleep(3)
        print("\n---------- SCRIPT EXECUTED SUCCESSFULLY ----------\n\n")

main()