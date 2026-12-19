# proyecto-api

A small REST API to manage users and tasks. I made it with Flask and PostgreSQL to practice backend.

## What I used

- Python, Flask, Flask-SQLAlchemy and PostgreSQL.

## How to run it

You need Python 3 and PostgreSQL installed and running.

1. Clone the repo and go to the `proyecto-api` folder.
2. Create a venv and run `pip install -r requirements.txt`.
3. Create a db called `taskapi` and run `sql/01_schema.sql` in it (it is in the root of the repo). If you want test data, also run `sql/02_seed.sql`.
4. Copy `.env.example` to `.env` and write your database URL:

```
DATABASE_URL=postgresql+psycopg2://USER:PASSWORD@localhost:5432/taskapi
```

5. Run `python run.py` and open http://localhost:5000/ping. You should see `{"status": "ok"}`.

## Endpoints

| Method | Route | What it does |
|--------|-------|--------------|
| GET | /users | Get all the users |
| POST | /users | Create a user (`username`, `email`) |
| GET | /tasks | Get all the tasks |
| GET | /tasks/id | Get one task |
| POST | /tasks | Create a task (`title`, and `description` and `user_id` if you want) |
| PUT | /tasks/id | Change a task (`title`, `description`, `done`) |
| DELETE | /tasks/id | Delete a task |

## Errors

Errors come as JSON, like `{"error": "title is required"}`, with the status 400, 404 or 409.

## Folders

```
proyecto-api/
├── run.py             starts the app
├── requirements.txt   the libraries
├── .env.example       example of the .env file
└── app/
    ├── __init__.py    creates the app
    ├── database.py    the db object
    ├── models.py      User and Task
    └── routes/
        ├── users.py   the /users endpoints
        └── tasks.py   the /tasks endpoints
```
