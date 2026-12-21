# bookshelf-api

Flask API project using an application factory, environment-based configuration, and SQLite.

## Setup
1. Clone the repository:
   git clone [https://github.com/austinsampson94-sys/bookshelf-api.git](https://github.com/austinsampson94-sys/bookshelf-api.git)
   cd bookshelf-api

2. Create and activate a virtual environment (Python 3.12+):
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1

3. Install dependencies:
   pip install -r requirements.txt

4. Run the application:
   python -m flask --app bookshelf:create_app run --debug

## Environment variables
Copy `.env.example` to `.env` and fill in your local values (real secrets stay only in `.env`, which is git-ignored):
- `DATABASE_URL` - database connection URI (defaults to SQLite in `instance/` for development)
- `SECRET_KEY` - Flask session and signing secret
- `JWT_SECRET` - JWT signing secret
- `APP_MODE` - runtime mode label used during config checks

## Migrations
No models or migrations are initialized yet in Unit 1. Once models are added and wired up with Flask-Migrate, manage schema changes with `flask db init`, `flask db migrate`, and `flask db upgrade`.
