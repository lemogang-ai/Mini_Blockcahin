import hashlib
import json

from time import time

class Block:
    def __init__(self , timestamp , previous_hash , index , transactions):
        self.timestamp = timestamp
        self.transactions = transactions
        self.index = index  
        self.nonce = 0
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        """we turn the block into a string to hash it """
        block_string = json.dumps(self.__dict__, sort_keys=True).encode()
        return hashlib.sha256(block_string).hexdigest()
    
    def mine_block(self, difficulty):
        target = "0" * difficulty
        while self.hash[:difficulty] != target:
            self.nonce +=1 
            self.hash = self.calculate_hash()
        print(f'Block Mined! Hash: {self.hash}')
    
class Blockchain:
    def __init__(self):
        self.chain = []
        self.create_genesis_block()

    def create_genesis_block(self):
        genesis_block = Block(0 , "Genesis Block", time(), "0")
        self.chain.append(genesis_block)

    def get_latest_block(self):
        return self.chain[-1]
    
    def add_block(self, new_block):
        
        new_block.previous_hash = self.get_latest_block().hash

        new_block.mine_block(self.difficulty)
        self.chain.append(new_block)