# BorrowBack Local Database Foundation

This folder currently provides the local relational schema only. It uses
SQLite by default and SQLAlchemy models that can also be migrated to
PostgreSQL. It does not connect to Supabase.

## Local setup (Windows PowerShell)

From the repository root:

```powershell
cd backend
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python scripts\init_db.py
python scripts\seed_db.py
python -m unittest discover -s tests
```

The `.env` file is optional for the default SQLite setup. The only supported
setting in the example is an optional database URL override:

```dotenv
DATABASE_URL=sqlite:///instance/borrowback.db
```

If `DATABASE_URL` is unset, the same SQLite URL is used. It resolves to
`backend/instance/borrowback.db`. For a future PostgreSQL database, set
`DATABASE_URL` to a PostgreSQL SQLAlchemy URL; credentials should only be
provided through an untracked local `.env` or the deployment environment.
No remote database connection is performed by these setup commands.

## Schema and tables

| Table | Purpose |
| --- | --- |
| `users` | Campus identity fields, nullable password-hash placeholder, verification status, and trust-score storage. Email and college ID are unique. |
| `items` | Item details and owner foreign key; image path is only a placeholder string. |
| `borrow_requests` | Request-related columns and item/borrower foreign keys. Status values are `pending`, `approved`, `borrowed`, `returned`, `rejected`, `cancelled`, and `overdue`. |
| `reviews` | Request, reviewer, reviewee, rating (constrained to 1–5), and comment. A reviewer can have at most one review per request. |
| `notifications` | User foreign key, type, message, read flag, and timestamp. |

Foreign keys, relationship mappings, useful indexes, timestamp columns, and
database check constraints are defined in the models. SQLite foreign-key
enforcement is enabled for every connection. `init_db.py` creates only missing
tables; it does not drop tables or erase rows. The seed records are clearly
marked `DEMO DATA`, use reserved `.invalid` email addresses, and contain no
passwords. Seeding can be repeated safely.

## Migrations

The initial Alembic migration is in `migrations/versions/`. For a future
schema change, update the models, then from `backend/` run:

```powershell
flask --app app:create_app db migrate -m "Describe schema change"
flask --app app:create_app db upgrade
```

Review generated migration files before applying them. `db upgrade` applies
schema revisions without resetting the database. The one-time migration
repository initialization command, if setting up a fresh checkout without
the tracked migration files, is:

```powershell
flask --app app:create_app db init
```

## Current scope

The local Flask application now includes authentication, route handlers, item
uploads, borrowing workflows, notifications, reviews, and frontend route
integration. Copy `.env.example` to `.env`, install the requirements, initialize
the database, and start `python run.py`. Use a strong `SECRET_KEY` and set
`SESSION_COOKIE_SECURE=1` when running behind HTTPS. Supabase/PostgreSQL
deployment is not configured yet.
