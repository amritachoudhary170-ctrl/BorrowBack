# BorrowBack Backend (Scaffold Only)

> **Status:** This is a backend project scaffold only. **No backend features are functional yet.** No Flask routes, database tables, SQLite files, authentication logic, or file-upload handlers have been implemented.

## Intended Stack (Preparation Only)
- Python 3
- Flask (application factory, blueprints, sessions, file-upload handling)
- SQL / SQLite
- Werkzeug (password hashing & `secure_filename`)

## Folder Structure

```text
backend/
├── app/
│   ├── __init__.py          # Flask application factory placeholder
│   ├── config.py            # Environment & app configuration placeholder
│   ├── extensions.py        # DB, session & upload initialization placeholder
│   ├── models/              # Domain entity placeholders (no DB tables yet)
│   │   ├── user.py
│   │   ├── item.py
│   │   ├── borrow_request.py
│   │   ├── review.py
│   │   └── notification.py
│   ├── routes/              # Blueprint/route placeholders (no endpoints yet)
│   │   ├── auth.py
│   │   ├── items.py
│   │   ├── borrowing.py
│   │   ├── reviews.py
│   │   └── notifications.py
│   ├── services/            # Business logic placeholders
│   │   ├── auth_service.py
│   │   ├── item_service.py
│   │   ├── borrowing_service.py
│   │   └── notification_service.py
│   └── utils/               # Validation & permission guard placeholders
│       ├── validators.py
│       └── permissions.py
├── tests/README.md          # Placeholder for future backend tests
├── uploads/.gitkeep         # Reserved for future item image uploads
├── migrations/.gitkeep      # Reserved for future SQL/schema migrations
├── .env.example             # Sample environment variables (no real secrets)
├── requirements.txt         # Minimal dependency list (preparation only)
└── run.py                   # Entrypoint placeholder (raises NotImplementedError)
```

## Future Integration Points with `frontend/`
- **Templates (`../frontend/templates/`)**: Update `create_app()` to serve templates from `../frontend/templates` and static files from `../frontend/static`, and convert standalone templates to `{% extends "base.html" %}`.
- **Auth (`routes/auth.py`)**: Wire `login.html` (`POST /login`) and `register.html` (`POST /register`).
- **Items (`routes/items.py`)**: Wire `explore.html` (`GET /explore`), `item-details.html` (`GET /items/<id>`), `add-item.html` (`POST /items/add`), and `edit-item.html` (`POST /items/<id>/edit`).
- **Borrowing (`routes/borrowing.py`)**: Wire `requests.html` (`GET /requests`, approve/decline actions) and `borrowing-history.html` (`GET /borrowing-history`).
- **Reviews & Notifications (`routes/reviews.py`, `routes/notifications.py`)**: Wire `reviews.html` (`POST /reviews/add`) and `notifications.html` (`GET /notifications`).
