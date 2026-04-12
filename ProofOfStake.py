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

    def create_genesis_block():
        return Block(0 , "Genesis", time(), "0", "Network")        

    def add_staker(self , address , amount):
        self.stakers[address] = amount     

    def pick_validator(self):
        addresses = list(self.stakers.keys())    
        stakes = list(self.stakers.values())

        winner = random.choices(addresses , weight=stakes, k=1)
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