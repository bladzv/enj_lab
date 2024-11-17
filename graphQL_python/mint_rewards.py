# WORK IN PROGRESS
import os

# Print present working directory
print(f"Your present working directory: {os.getcwd()}")

# Objective:
# 1. Mint rewards for single address
# 2. Mint rewards for multiple addresses

print("What do you want to do?\n\nEnter 1 for creating a new multi-token\nEnter 2 for minting multi-token\nEnter 3 for creating a new NFT\nEnter 4 for minting NFT")
token_type = input()

with open("data/recipients.txt","r") as file:
    recipients = file.read()
    recipients = recipients.split("\n")

print(recipients)

# Sample Python match (switch-case). Requires Python 3.10.
'''
match token_type:
    case 1:
        print(0)
    case 2:
        print(0)
    case 3:
        print(0)
    case 4:
        print(0)
'''

def create_multi_single():
    return 0

def mint_multi_single():
    return 0

def create_NFT_single():
    return 0

def mint_NFT_single():
    return 0




if token_type == "1":
    create_multi_single()
elif token_type == "2":
    mint_multi_single()
elif token_type == "3":
    create_NFT_single()
elif token_type == "4":
    mint_NFT_single()
else: 
    print(f"You entered \"{token_type}\" but the program only accepts one of the following as input: 1, 2, 3, 4")
