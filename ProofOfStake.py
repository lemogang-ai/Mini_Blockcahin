import hashlib
import json
import random
from time import time 

class Block:
    def __init__(self, index , timestamp, previous_hash , transactions, validator):
        self.index = index 
        self.timestamp = timestamp
        self.previous_hash = previous_hash
        self.transactions = transactions
        self.validator = validator
        self.hash = self.calculate_hash()
    
    def calculate_hash(self):
        """we turn the block into a string to hash it """
        block_string = json.dumps(self.__dict__, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()
        
class PoS_Blockchain:
    def __init__(self):
        self.chain = []
        self.stakers = {}
        self.create_genesis_block()

    def create_genesis_block(self):

        genesis = Block(0 , time(),"0" ,"Genesis" , "Network")
        self.chain.append(genesis)        

    def add_staker(self , address , amount):
        self.stakers[address] = amount     

    def pick_validator(self):
        addresses = list(self.stakers.keys())    
        stakes = list(self.stakers.values())

        winner = random.choices(addresses , weights=stakes, k=1)
        return winner[0]

    def create_new_block(self , transactions):
        latest_block = self.get_latest_block()

        validator = self.pick_validator()

        new_block = Block(
            index =len(self.chain),
            transactions=transactions,
            timestamp=time(),
            previous_hash=latest_block.hash,
            validator=validator 
        )

        self.chain.append(new_block)
        print(f'Block {new_block.index} minted by validator: {validator}')

    def get_latest_block(self):
        return self.chain[-1]

if __name__ == "__main__":
    pos_coin = PoS_Blockchain()

    # Step 1: Add Stakers (The more you stake, the higher your chance)
    pos_coin.add_staker("Lemo_PC", 100)
    pos_coin.add_staker("Thabo_Laptop", 50)
    pos_coin.add_staker("School_PC", 10)

    print(f"Current Stakers: {pos_coin.stakers}\n")

    # Step 2: Create some blocks
    for i in range(1, 6):
        pos_coin.create_new_block(f"Transaction #{i}")

    # Step 3: See the Ledger
    print("\n" + "="*50)
    print("         POS STOKVEL LEDGER")
    print("="*50)
    for block in pos_coin.chain:
        print(f"Block {block.index} | Validator: {block.validator:<12} | Hash: {block.hash[:10]}...")