"""Generate SS58 addresses from a mnemonic for various Substrate-based networks.
"""

from substrateinterface import Keypair
from scalecodec.utils.ss58 import ss58_encode

def generate_ss58_address_from_mnemonic(mnemonic: str, ss58_prefix: int):
    """
    Given a mnemonic (seed phrase) and an SS58 prefix, this function returns
    the corresponding SS58 address.
    
    :param mnemonic: Mnemonic string (seed phrase)
    :param ss58_prefix: The SS58 prefix (int) for the network (e.g., 42 for Westend)
    :return: SS58 address (string)
    """
    # Create Keypair from the mnemonic
    keypair = Keypair.create_from_mnemonic(mnemonic)
    
    # Generate SS58 address using the specified prefix
    address = ss58_encode(keypair.public_key, ss58_format=ss58_prefix)
    
    return address

# Example Usage:
mnemonic = "<12-WORD SEED PHRASE>"

polkadot = 0
kusama = 2
enj_matrix = 1110
enj_relay = 2135
canary_matrix = 9030
canary_relay = 69


# Generate the SS58 address
#ss58_address = generate_ss58_address_from_mnemonic(mnemonic, ss58_prefix)

print(f"SS58 Address for Polkadot: {generate_ss58_address_from_mnemonic(mnemonic, polkadot)}")
print(f"SS58 Address for Kusama: {generate_ss58_address_from_mnemonic(mnemonic, kusama)}")
print(f"SS58 Address for Enjin Matrixchain: {generate_ss58_address_from_mnemonic(mnemonic, enj_matrix)}")
print(f"SS58 Address for Enjin Relaychain: {generate_ss58_address_from_mnemonic(mnemonic, enj_relay)}")
print(f"SS58 Address for Canary Matrixchain: {generate_ss58_address_from_mnemonic(mnemonic, canary_matrix)}")
print(f"SS58 Address for Canary Relaychain: {generate_ss58_address_from_mnemonic(mnemonic, canary_relay)}")
