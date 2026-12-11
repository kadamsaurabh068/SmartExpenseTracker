# SmartExpenseTracker

A Django-based personal expense management application that helps users track daily expenses, manage monthly budgets and analyze their spending habits.

## Features

- User authentication
- Add, edit and delete expenses
- Expense search and category filtering
- Dashboard with expense summaries
- Category-wise expense analytics
- Monthly spending analytics
- Monthly budget management
- Budget alerts (Green, Orange and Red)
- Dynamic budget progress bar
- Export expense records to Excel

## Technologies Used

- Python
- Django
- MySQL
- HTML
- CSS
- JavaScript
- Pandas
- Git and GitHub

## Project Structure

```text
SmartExpenseTracker/
│
├── expense_tracker/
├── expenses/
│   ├── migrations/
│   └── templates/
├── manage.py
├── .gitignore
└── README.md
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/kadamsaurabh068/SmartExpenseTracker.git
```

2. Open the project folder:

```bash
cd SmartExpenseTracker
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment (Windows):

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install the required dependencies:

```bash
pip install django mysqlclient pandas openpyxl python-dotenv
```

6. Configure your `.env` file with your database credentials and Django secret key.

7. Run migrations:

```bash
python manage.py migrate
```

8. Start the development server:

```bash
python manage.py runserver
```

Open http://127.0.0.1:8000/ in your browser.

## Security

- Keep `.env` private.
- Never upload passwords or secret keys.
- Do not upload your virtual environment.

## Developer

Saurabh Kadam

## Project Status

Developed as a personal python project.
