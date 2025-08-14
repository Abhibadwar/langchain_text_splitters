from langchain.text_splitter import RecursiveCharacterTextSplitter,Language

text = """"class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited ₹{amount}. New balance is ₹{self.balance}.")
        else:
            print("Deposit amount must be positive.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew ₹{amount}. New balance is ₹{self.balance}.")

    def display_balance(self):
        print(f"{self.owner}'s account balance: ₹{self.balance}")


# Example usage
account1 = BankAccount("Kartik", 1000)

account1.display_balance()
account1.deposit(500)
account1.withdraw(300)
account1.withdraw(1500)  # Should show insufficient funds

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=300,
    chunk_overlap=0,
    
)

result = text_splitter.split_text(text)

print(len(result))
print(result)"""

text_splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=0,
)

result = text_splitter.split_text(text)
print(len(result))
print(result[1])