import json

class BankAccount:
    def __init__(self, name, account_number):
        self.name = name
        self.account_number = account_number
        self.balance = 0
        self.transactions = []

    def deposit(self, amount):
        if amount > 0:
            print("Successful amount added to balance")
            self.balance += amount
            self.transactions.append({"type": "Deposit", "amount": amount})
        else:
            print("Invalid Amount")

    def withdrawal(self, amount):
        if amount <= 0:
            print("Invalid Amount")
        elif amount > self.balance:
            print("Insufficient balance")
        else:
            print("Successful withdrawal of amount")
            self.balance -= amount
            self.transactions.append({"type": "Withdrawal", "amount": amount})

    def check_balance(self):
        print(f"Current Balance :{self.balance}")

    def acc_details(self):
        print(f"Account Holder Name :{self.name}")
        print(f"Account Number :{self.account_number}")
        print(f"Current Balance :{self.balance}")

    def transaction_history(self):
        if self.transactions == []:
            print("No transactions found")
        else:
            for transaction in self.transactions:
                print(f"{transaction['type']}: {transaction['amount']}")


# account = BankAccount("Yash", 123)

# print(account.name)
# print(account.account_number)
# print(account.balance)

# account.deposit(500)
# print(account.balance)

# account.deposit(500)
# print(account.balance)

# account.withdrawal(350)
# print(account.balance)

# account.check_balance()

accounts = {}

def save_accounts(accounts):
    data = {}
    for acc_num, account in accounts.items():
        data[acc_num] = {
            "name": account.name,
            "account_number": account.account_number,
            "balance": account.balance,
            "transactions": account.transactions
        }
        
    with open("accounts.json", "w") as file:
        json.dump(data, file, indent=4)

def load_accounts(accounts):
    try:
        with open("accounts.json", 'r') as file:
            data = json.load(file)
            
        for acc_num, details in data.items():
            account = BankAccount(
                details["name"],
                details["account_number"]
            )
            
            account.balance = details["balance"]
            account.transactions = details["transactions"]
            
            accounts[int(acc_num)] = account
    except FileNotFoundError:
        print("File not found!")

    if __name__ == "__main__":
        accounts = {}
        load_accounts(accounts)

        while True:
            print(
                "1. Create Account \n2. Desposit Money \n3. Withdraw Money \n4. Check Balance \n5. Display Account Details \n6. Transactions History \n7. Exit"
            )

            try:
                choice = int(input("Enter your choice:"))

                if choice == 1:
                    print("Create new account")
                    name = input("Enter the name of the account holder:")
                    acc_num = int(input("Enter your account number:"))
                    if acc_num in accounts:
                        print("Account already exists")
                    else:
                        new_account = BankAccount(name, acc_num)
                        accounts[acc_num] = new_account
                        print("Account created successfully!!!")
                        save_accounts(accounts)
                elif choice == 2:
                    user_acc = int(input("Enter the account number:"))
                    if user_acc in accounts:
                        account = accounts[user_acc]
                        deposit_amount = int(input("Enter the amount to deposit:"))
                        account.deposit(deposit_amount)
                        save_accounts(accounts)
                    else:
                        print("Account not found")
                elif choice == 3:
                    user_acc = int(input("Enter the account number:"))
                    if user_acc in accounts:
                        account = accounts[user_acc]
                        withdrawal_amount = int(input("Enter the amount to withdraw:"))
                        account.withdrawal(withdrawal_amount)
                        save_accounts(accounts)
                    else:
                        print("Account not found")
                elif choice == 4:
                    user_acc = int(input("Enter the account number:"))
                    if user_acc in accounts:
                        account = accounts[user_acc]
                        account.check_balance()
                    else:
                        print("Account not found")
                elif choice == 5:
                    user_acc = int(input("Enter the account number:"))
                    if user_acc in accounts:
                        account = accounts[user_acc]
                        account.acc_details()
                    else:
                        print("Account not found")
                elif choice == 6:
                    user_acc = int(input("Enter the account number:"))
                    print("Transition History!")
                    if user_acc in accounts:
                        account = accounts[user_acc]
                        account.transaction_history()
                    else:
                        print("Account not found")
                elif choice == 7:
                    print("Thankyou!!!")
                    break
                else:
                    print("Invalid Choice! \nPlease choice valid input")

            except ValueError:
                print("Please enter a valid number!!!")
                    
        
