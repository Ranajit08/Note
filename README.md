# Note
#### Video Demo:  <https://youtu.be/y9nkdpWOSJs>
#### Description:
NOTE is a lightweight, educational note-taking web application built with Flask. It supports multiple users, persistent notes stored in a SQLite database, and basic CRUD operations (create, read, update, delete). The project is intended as a compact example of a full-stack Flask app with templates, static assets, and session-backed authentication.

This repository contains everything you need to run the app locally for development or demonstration purposes.

## Key Features
- Multi-user accounts with simple session-based authentication.
- Create, edit, view, and delete notes.
- Lightweight SQLite database with schema provided in `schema.sql`.
- Clear, minimal templates in the `templates/` folder and styling in `static/style.css`.
- Session management files in `flask_session/` (used by Flask-Session or similar configuration).

## Repository Layout
- `app.py`: The main Flask application and route definitions.
- `requirements.txt`: Python dependencies needed to run the application.
- `schema.sql`: SQL commands to create the necessary tables and indexes for the app.
- `templates/`: Jinja2 HTML templates (`index.html`, `signup.html`, `signin.html`, `account.html`, `editor.html`, `view.html`, `layout.html`).
- `static/style.css`: Simple CSS for layout and typography.
- `flask_session/`: Directory used by server-side session storage; session files may appear here when running.

## Prerequisites
- Python 3.8+ installed on your system.
- `pip` available for installing Python packages.
- Optional: a virtual environment tool (`venv`, `virtualenv`, or similar).

## Installation (local development)
1. Clone the repository and change into the project directory:

```bash
git clone <repo-url> mynote-app
cd mynote-app
```

2. Create and activate a virtual environment (recommended):

```bash
python3 -m venv venv
source venv/bin/activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Initialize the database:

```bash
sqlite3 note.db < schema.sql
```

Note: If a database file is already present (e.g., `note.db`), you can skip the SQL import step.

## Running the App
You can run the app directly with Python or via Flask's built-in server.

Direct run:

```bash
python3 app.py
```

Or with Flask environment variables (development):

```bash
export FLASK_APP=app.py
export FLASK_ENV=development
flask run
```

Open `http://127.0.0.1:5000/` in your browser.

## Configuration Notes
- Sessions: The project includes a `flask_session/` directory used to store server-side session files when configured. If you prefer client-side sessions (Flask default), adjust `app.py` accordingly.
- Secrets: For production, set a secure `SECRET_KEY` environment variable rather than hardcoding it in `app.py`.

## Database Schema
The `schema.sql` file defines the schema used by the app. Typical tables include `users` and `notes` with basic fields such as `id`, `username`, `password_hash`, `note_id`, `user_id`, `title`, `body`, and timestamps. Review `schema.sql` before creating your database to understand the structure.

## Routes Overview
- `/` — Home page (note listing or landing page).
- `/signup` — Register a new user.
- `/signin` — Sign in an existing user.
- `/signout` — Sign out and clear session.
- `/account` — User account page.
- `/editor` — Create or edit a note.
- `/view` — View a single note.

Refer to `app.py` for exact route names and behavior; this README covers typical usage but the code is the authoritative source.

## Security and Best Practices
- Passwords: Passwords should be hashed (e.g., using `werkzeug.security.generate_password_hash`) and never stored in plaintext. Verify that `app.py` uses a secure hashing function.
- Input validation: Escape or validate user input in templates and when saving to the database to avoid injection or XSS.
- Production: This project is educational. For a production deployment, use a production-ready WSGI server (e.g., Gunicorn), secure session backend, HTTPS, environment-based configuration, and proper secrets management.