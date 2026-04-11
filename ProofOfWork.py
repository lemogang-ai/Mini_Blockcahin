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
        self.difficulty = 4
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

if __name__ == "__main__":
    my_stokvel_coin = Blockchain()

    # Add blocks silently
    my_stokvel_coin.add_block(Block(1, {"amount": 500}, time(), ""))
    my_stokvel_coin.add_block(Block(2, {"amount": 200}, time(), ""))

    print("\n BLOCKCHAIN VIEW \n")

    for block in my_stokvel_coin.chain:
        # Create a "Short Hash" (First 6 ... Last 6)
        short_hash = f"{block.hash[:6]}...{block.hash[-6:]}"
        short_prev = f"{block.previous_hash[:6]}...{block.previous_hash[-6:]}"

        print(f"  [ Block #{block.index} ]")
        print(f"  🔗 Hash: {short_hash}")
        
        if block.index > 0:
            print(f"  ⬆️ Points to: {short_prev}")
        
        print(f"  📦 Data: {block.transactions}")
        print("          ↓") # The visual link to the next block
    
    print("  [ END OF CHAIN ]")