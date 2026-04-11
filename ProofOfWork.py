import hashlib
import json

class block:
    def __init__(self , timestamp , previous_hash , index , transactions):
        self.timestamp = timestamp
        self.transactions = transactions
        self.index = index  
        self.nonce = 0
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    