# WORK IN PROGRESS

# 1. Mint rewards for single address
# 2. Mint rewards for multiple addresses

print("What do you want to do?\n\nEnter 1 for creating a new multi-token\nEnter 2 for minting multi-token\nEnter 3 for creating a new NFT\nEnter 4 for minting NFT")
token_type = input()

#print(token_type)

recipients = []
with open("data/recipients.txt","r") as file:
    for i in file:
        recipients.append(i)

print(recipients)