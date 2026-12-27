# college-event-management-system
A web-based system to manage college events, tasks and budgets.

# College Event Management System

A beginner-friendly web application developed using Python Flask
to manage college events, tasks and budgets.

## Project Overview

The College Event Management System helps students organize
and manage college events in one place.

Users can add college events and maintain important event
information such as event name, date, venue and budget.

## Technologies Used

- Python
- Flask
- HTML
- CSS
- SQLite
- Git and GitHub
- Visual Studio Code

## Features

- Add new college events
- Store event details
- View all registered events
- Display total number of events
- Calculate total event budget
- Simple and user-friendly dashboard

## Project Structure

```text
college-event-management/
│
├── app.py
├── events.db
├── templates/
│   ├── index.html
│   └── add_event.html
│
├── static/
│   └── style.css
│
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project folder

```bash
cd college-event-management-system
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate virtual environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Flask

```bash
python -m pip install flask
```

### 6. Run the application

```bash
python app.py
```

### 7. Open in browser

```text
http://127.0.0.1:5000
```

## Database

This project uses SQLite to store college event information.

The database table stores:

- Event ID
- Event Name
- Event Date
- Venue
- Budget

The database is automatically created when the application starts.

## Future Improvements

- Edit and delete events
- Task assignment
- Deadline management
- Budget tracking
- User authentication
- Event progress tracking

## Author

Sopan Kendre

## License

For educational and learning purposes.


Deployment automation: GitHub Actions with AWS EC2 self-hosted runner.