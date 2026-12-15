
import hashlib
import json
from datetime import datetime


class Block:
    def __init__(self, index, transactions, previous_hash):
        self.index = index
        self.timestamp = str(datetime.now())
        self.transactions = transactions
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        block_data = {
            "index": self.index,
            "timestamp": self.timestamp,
            "transactions": self.transactions,
            "previous_hash": self.previous_hash
        }

        encoded_data = json.dumps(
            block_data, sort_keys=True
        ).encode()

        return hashlib.sha256(encoded_data).hexdigest()


class PrivateLedger:
    def __init__(self):
        self.chain = []
        self.pending_transactions = []

        genesis = Block(0, ["Genesis Block"], "0")
        self.chain.append(genesis)

    def add_transaction(self, sender, receiver, amount):
        if amount <= 0:
            print("Amount must be positive.")
            return

        transaction = {
            "sender": sender,
            "receiver": receiver,
            "amount": amount
        }

        self.pending_transactions.append(transaction)
        print("Transaction added!")

    def create_block(self):
        if not self.pending_transactions:
            print("No transactions to add.")
            return

        previous = self.chain[-1]

        new_block = Block(
            len(self.chain),
            self.pending_transactions.copy(),
            previous.hash
        )

        self.chain.append(new_block)
        self.pending_transactions.clear()

        print("New block created!")

    def verify_chain(self):
        for i in range(1, len(self.chain)):
            current = self.chain[i]
            previous = self.chain[i - 1]

            if current.hash != current.calculate_hash():
                return False

            if current.previous_hash != previous.hash:
                return False

        return True

    def display_chain(self):
        for block in self.chain:
            print("\nBlock:", block.index)
            print("Timestamp:", block.timestamp)
            print("Transactions:", block.transactions)
            print("Previous Hash:", block.previous_hash)
            print("Hash:", block.hash)


# Main program
ledger = PrivateLedger()

ledger.add_transaction("Alice", "Bob", 100)
ledger.add_transaction("Bob", "Charlie", 50)

ledger.create_block()

ledger.add_transaction("Charlie", "David", 25)
ledger.create_block()

ledger.display_chain()

print("\nIs blockchain valid?", ledger.verify_chain())

