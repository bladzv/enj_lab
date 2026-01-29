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

# Print present working directory
def main():
    print(f"Your present working directory: {os.getcwd()}")

    # Objectives:
    # 1. Create batch rewards (multiple NFT) to a single address
    # 2. Mint rewards (NFT) to multiple addresses
    # 3. Mint rewards (MultiToken) to multiple addresses
    # 4. Batch infusion

    print("Enter \"1\" for creating multiple NFTs to a single address.\nEnter \"2\" for minting NFTs to multiple addresses.\nEnter \"3\" for minting MultiToken to multiple addresses.\nEnter \"4\" for batch infusion.\n\nWhat do you want to do?  ", end="")
    token_type = input()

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
        print("\nEnter the following details.\n\nCollection ID: ", end="")
        collection_ID = input()
        print("Recipient: ", end="")
        destination = input()
        print("Token ID: ", end="")
        token_ID = input()
        print("Starting Token Index: ", end="")
        token_index = int(input())
        print("Number of tokens to create: ", end="")
        token_amount = int(input())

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
        print("\nEnter the following details.\n\nCollection ID: ", end="")
        collection_ID = input()
        print("Name of the file that contains the list of recipients: ", end="")
        destination = input()

        with open(f"data/{destination}","r") as file:
            recipients = file.read()
            recipients = recipients.split("\n")

        print("Token ID: ", end="")
        token_ID = input()
        print("Starting Token Index: ", end="")
        token_index = int(input())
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


    print("\n\nDo you want to do it again?\n\nPress \"Y\" or \"y\" to continue.\nOtherwise, press any key to exit.  ", end="")
    reload = input()
    if reload == "Y" or reload == "y":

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