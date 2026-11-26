# Bank Management System

A simple Bank Management System built using Python and Streamlit. The application allows users to create bank accounts, deposit and withdraw money, check their balance, view account details and track transaction history.

The project uses object-oriented programming and JSON file handling to manage and store account data. It supports both a command-line interface and a web-based interface.

## Features

- Create a new bank account
- Deposit and withdraw money
- Check available balance
- View account details
- View transaction history
- Duplicate account validation
- Insufficient balance validation
- Store and retrieve account data using JSON
- Custom Streamlit UI theme

## Technologies Used

- Python
- Streamlit
- JSON
- TOML
- Git and GitHub

## Project Structure

```text
BMS-Python/
│
├── .streamlit/
│   └── config.toml
├── main.py
├── app.py
├── accounts.json
├── requirements.txt
├── .gitignore
└── README.md
```

- `main.py` — Contains the banking logic, classes and file handling functions.
- `app.py` — Contains the Streamlit web interface.
- `accounts.json` — Stores account details and transaction history locally.
- `config.toml` — Contains the UI theme configuration.
- `requirements.txt` — Contains the required Python dependencies.

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YashKathait28/BMS-Python.git
```

**2. Navigate to the project directory**

```bash
cd BMS-Python
```

**3. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**4. Run the application**

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

## Concepts Implemented

- Object-Oriented Programming (OOP)
- Classes and Objects
- Constructors, Attributes and Methods
- Conditional Statements and Loops
- Lists and Dictionaries
- Exception Handling
- JSON File Handling
- Modules and Imports
- Streamlit UI Development

## Future Improvements

- User authentication
- Database integration
- Automatic account number generation
- Money transfer between accounts
- Transaction date and time
- Improved dashboard and transaction reports

## Live Demo

Live deployment link - https://bank-management-system-app-drylp7sg5ruk4ehayscqgc.streamlit.app/

## Note

This project was developed for learning and demonstration purposes. It is not intended for real banking operations. Data stored in JSON may not persist after cloud restarts.

## Author

**Yash Kathait**
