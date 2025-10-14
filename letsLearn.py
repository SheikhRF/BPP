import json
from cryptography.fernet import Fernet

class bank_account:
    def __init__(self, bank_data):
        self.__balance = bank_data["balance"]
        self.__pin = bank_data["pin"]
    
    def withdraw(self, amount):
        self.__balance -= amount
        self.update_data()
        
    def deposit(self, amount):
        self.__balance += amount
        self.update_data()
        
    def check_balance(self):
        return self.__balance
    
    def change_pin(self, new_pin):
        self.__pin = new_pin
        self.update_data()
        
    def check_pin(self):
        return self.__pin
    
    def update_data(self):
        with open("bank_data.enc", "wb") as file:
            encrypted = fernet.encrypt(json.dumps({"balance": self.__balance, "pin": self.__pin}).encode())
            file.write(encrypted)
        
def main():
    go = True
    print("Welcome to the Bank")
    print("1. Withdraw")
    print("2. Deposit")
    print("3. Check Balance")
    print("4. Change Pin")
    print("5. Exit")
    
    choice = input("Choose an option: ")
    
    if choice == '1':
        while go:
            try: 
                amount = float(input("Enter amount to withdraw: "))
                if amount < 0:
                    print("Amount must be positive.")
                elif amount > user.check_balance():
                    print("Insufficient funds.")
                else:
                    user.withdraw(amount)
                    print(f"Withdrew {amount}. New balance is {user.check_balance()}")
                go = False
            except ValueError:
                print("Invalid amount. Please enter a number.")    
        
    
    elif choice == '2':
        while go:
            try: 
                amount = float(input("Enter amount to deposit: "))
                if amount < 0:
                    print("Amount must be positive.")
                else:
                    user.deposit(amount)
                    print(f"Deposited {amount} New balance is {user.check_balance()}")
                    go = False
            except ValueError:
                print("Invalid amount. Please enter a number.")
    
    elif choice == '3':
        print(f"Current balance is {user.check_balance()}")
    
    elif choice == '4':
        new_pin = input("Enter new pin: ")
        user.change_pin(new_pin)
        print("Pin changed successfully.")   
        
    elif choice == '5':
        print("Thank you for using the bank. Goodbye!")
        exit()
    else:
        print("Invalid choice. Please try again.")
    main()

with open('filekey.key', 'rb') as f:
    key = f.read()

# Create a Fernet object using the key
fernet = Fernet(key)

with open("bank_data.enc", "rb") as file:
    bank_data = file.read()

decrypted = fernet.decrypt(bank_data)
user = bank_account(json.loads(decrypted.decode()))

while True:
    print("To check and change account please enter pin:")
    user_pin = input("")
    if user_pin == user.check_pin():
        main()
        break
    else:
        print("Incorrect pin. Please try again.")