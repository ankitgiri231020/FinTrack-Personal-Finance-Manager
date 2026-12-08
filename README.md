# FinTrack – Personal Finance Management System

FinTrack is a desktop-based Personal Finance Management System developed using Python, CustomTkinter, and MySQL. It helps users manage their income and expenses, monitor their financial activities, and generate financial reports.

The application follows a **Layered Architecture** to maintain clean code organization and separation of responsibilities.

## Features

- **User Authentication:** User registration and login.
- **Dashboard:** Displays total balance, income, expenses, and savings.
- **Transaction Management:** Add, view, edit, and delete financial transactions.
- **Transaction History:** View recent and all transactions.
- **Data Visualization:** Income vs. Expenses chart using Matplotlib.
- **PDF Reports:** Generate financial reports for selected date ranges.
- **Email Reports:** Send PDF financial reports through Gmail API.
- **Database Integration:** Store user and transaction data using MySQL.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core Programming Language |
| CustomTkinter | Desktop GUI |
| MySQL | Database Management |
| MySQL Connector | Python-MySQL Connectivity |
| Matplotlib | Data Visualization |
| ReportLab | PDF Report Generation |
| Gmail API | Sending Email Reports |
| Google OAuth 2.0 | Gmail Authentication |
| bcrypt | Password Hashing |

## Project Architecture

FinTrack follows a layered architecture:

- **Views:** Handles the graphical user interface.
- **Controllers:** Manages user interactions and application flow.
- **Services:** Contains application business logic.
- **Repositories:** Handles database operations.
- **Models:** Represents application data.
- **Reports:** Handles PDF report generation.
- **Config:** Contains database configuration.

## Project Structure

```text
FinTrack/
│
├── config/
│   └── database.py
│
├── controllers/
│   ├── auth_controller.py
│   ├── report_controller.py
│   └── transaction_controller.py
│
├── models/
│   └── user.py
│
├── reports/
│   └── pdf_report.py
│
├── repositories/
│   ├── transaction_repository.py
│   └── user_repository.py
│
├── services/
│   ├── auth_service.py
│   ├── gmail_service.py
│   └── transaction_service.py
│
├── views/
│   ├── add_transaction_view.py
│   ├── all_transactions_view.py
│   ├── dashboard_view.py
│   ├── login_view.py
│   ├── register_view.py
│   └── reports_view.py
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ankitgiri231020/FinTrack-Personal-Finance-Manager.git
```

### 2. Navigate to the Project Folder

```bash
cd FinTrack-Personal-Finance-Manager
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

## Database Configuration

1. Install and start MySQL Server.
2. Create a database named `fintrack_db`.
3. Configure the required database tables according to the application.
4. Create a `.env` file in the project root directory.

Add your database configuration:

```env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=fintrack_db
```

Replace the values with your own MySQL configuration.

## Gmail API Configuration

To use the email report functionality:

1. Create a Google Cloud project.
2. Enable the Gmail API.
3. Configure the OAuth consent screen.
4. Create OAuth 2.0 Desktop Application credentials.
5. Download the credentials file and place it in the project root directory as `credentials.json`.
6. Add your Gmail account as a test user if the OAuth application is in testing mode.
7. Authorize the application when prompted.

The application uses OAuth 2.0 authentication to send PDF reports through Gmail.

## Run the Application

After completing the configuration, execute:

```bash
python main.py
```

## Future Enhancements

- Advanced financial analytics.
- Monthly and yearly expense reports.
- Improved dashboard visualizations.
- Windows executable packaging.

## Author

**Ankit Giri Goswami**

B.Tech – Computer Science and Engineering

GitHub: [Ankitgiri231020](https://github.com/ankitgiri231020)

---

*FinTrack – Track Your Money, Manage Your Future.*