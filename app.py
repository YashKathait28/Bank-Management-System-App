import streamlit as st
from main import BankAccount, save_accounts, load_accounts

st.set_page_config(
    page_title = "Bank Management System",
    page_icon = "🏦",
    layout = "wide"
)

st.title("Bank Management System")
st.write("Welcome to the Bank Management System")

st.sidebar.title("Banking Menu")

options = [
    "Create Account",
    "Deposit Money",
    "Withdraw Money",
    "Check Balance",
    "Account Details",
    "Transaction History"
]

choice = st.sidebar.selectbox("Select an option", options)

accounts = {}

load_accounts(accounts)

if choice == "Create Account":
    st.header("Create Account")
    account_name = st.text_input("Enter your account name:")
    account_number = st.number_input("Enter your account number:", min_value = 10000, max_value = 99999, step=None)
    if st.button("Create Account", type="primary"):
        if not account_name.strip():
            st.error("Please enter your name first")
        elif account_number in accounts:
            st.error("Account already exists")
        else:
            new_account = BankAccount(account_name, account_number)
            accounts[account_number] = new_account
            st.success("Account created successfully!")
            save_accounts(accounts)
elif choice == "Deposit Money":
    st.header("Deposit Money", type="primary")
    account_number = st.number_input("Enter your account number:", min_value = 1)
    deposit_amount = st.number_input("Enter your deposit amount:", min_value = 100)
    if st.button("Deposit Money"):
        if not account_number in accounts:
            st.error("Account not found")
        else:
            account = accounts[account_number]
            account.deposit(deposit_amount)
            st.success("Money deposit successfully!")
            save_accounts(accounts)
elif choice == "Withdraw Money":
    st.header("Withdraw Money", type="primary")
    account_number = st.number_input("Enter your account number:", min_value = 1)
    withdrawal_amount = st.number_input("Enter your withdrawal amount:", min_value = 100)
    if st.button("Withdraw Money"):
        if not account_number in accounts:
            st.error("Account not found")
        else:
            account = accounts[account_number]
            if withdrawal_amount > account.balance:
                st.error("Insufficient balance")
            else:
                account.withdrawal(withdrawal_amount)
                st.success("Money withdrawal successfully!")
                save_accounts(accounts)   
elif choice == "Check Balance":
    st.header("Check Balance", type="primary")
    account_number = st.number_input("Enter your account number:", min_value = 1)
    if st.button("Check Balance"):
        if not account_number in accounts:
            st.error("Account not found")
        else:
            account = accounts[account_number]
            st.write("Balance Available:", account.balance)
elif choice == "Account Details":
    st.header("Account Details", type="primary")
    account_number = st.number_input("Enter your account number:", min_value = 1)
    if st.button("Account Details"):
        if not account_number in accounts:
            st.error("Account not found")
        else:
            account = accounts[account_number]
            st.write("Account Name:", account.name)
            st.write("Account Number:", account.account_number)
            st.write("Balance Available:", account.balance)
elif choice == "Transaction History":
    st.header("Transaction History", type="primary")
    account_number = st.number_input("Enter your account number:", min_value = 1)
    if st.button("Transaction History"):
        if not account_number in accounts:
            st.error("Account not found")
        else:
            account = accounts[account_number]
            if account.transactions == []:
                st.info("No transactions found")
            else:
                for transaction in account.transactions:
                    st.write(transaction["type"], transaction["amount"])