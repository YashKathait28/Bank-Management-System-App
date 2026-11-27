# Bank Management System

A simple Bank Management System built using Python, Streamlit and SQLite. The application allows users to create bank accounts, deposit and withdraw money, check their balance, view account details, track transaction history and delete accounts.

The project uses SQLite to manage and store account details and transactions locally, with a web-based interface built using Streamlit.

## Features

- Create a new bank account
- Deposit and withdraw money
- Check available balance
- View account details
- View transaction history
- Delete accounts with confirmation
- Duplicate account validation
- Insufficient balance validation
- Store and retrieve account data using SQLite
- Delete associated transactions when an account is deleted
- Custom Streamlit UI theme

## Technologies Used

- Python
- Streamlit
- SQLite
- SQL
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
├── database.py
├── bank.db
├── requirements.txt
├── .gitignore
└── README.md
```

- `main.py` — Contains the original command-line banking implementation.
- `app.py` — Contains the Streamlit web interface.
- `database.py` — Contains database creation, SQL queries and banking operations.
- `bank.db` — Stores account details and transaction history locally.
- `config.toml` — Contains the UI theme configuration.
- `requirements.txt` — Contains the required Python dependencies.
- `.gitignore` — Excludes unnecessary and local files from Git.

## Installation and Setup

**1. Clone the repository**

```bash
git clone https://github.com/YashKathait28/BMS-Python.git
```

**2. Navigate to the project directory**

```bash
cd BMS-Python
```

**3. Create a virtual environment**

```bash
python -m venv .venv
```

**4. Activate the virtual environment (Windows PowerShell)**

```powershell
.\.venv\Scripts\Activate.ps1
```

**5. Install the required dependencies**

```bash
python -m pip install -r requirements.txt
```

**6. Run the application**

```bash
python -m streamlit run app.py
```

The application will open in your browser at:

```text
http://localhost:8501
```

The SQLite database and required tables are created automatically. SQLite is included with Python, so no separate database installation is required.

## Concepts Implemented

- Object-Oriented Programming (Original CLI Implementation)
- Classes and Objects
- Constructors, Attributes and Methods
- Conditional Statements and Loops
- Lists and Tuples
- Functions, Modules and Imports
- Exception Handling
- SQLite Database Integration
- CRUD Operations
- Primary Keys and Foreign Keys
- Parameterized SQL Queries
- Database Transactions
- Commit and Rollback
- Cascade Deletion
- Streamlit UI Development

## Future Improvements

- User authentication and authorization
- Automatic account number generation
- Money transfer between accounts
- Transaction date and time
- Improved dashboard and transaction reports
- Improved database connection handling for multiple users
- Cloud database integration for permanent online storage

## Live Demo

Live deployment link - https://bank-management-system-app-drylp7sg5ruk4ehayscqgc.streamlit.app/

## Note

This project was developed for learning and demonstration purposes. It is not intended for real banking operations.

The application currently does not include user authentication.
SQLite data is stored locally and may not persist after cloud restarts or redeployments.

## Author

**Yash Kathait**