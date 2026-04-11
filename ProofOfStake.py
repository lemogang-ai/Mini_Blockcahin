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
        

        