"""Authentication service placeholder for BorrowBack.

Future responsibility:
    Handle password hashing/verification (via Werkzeug), campus email
    verification checks, and user registration/login workflows.
"""


def register_user(name, email, campus, password):
    """Register a new verified student user.

    TODO:
        - Validate campus email domain via validators.py.
        - Hash password using werkzeug.security.generate_password_hash.
        - Persist new User record in SQLite.
    """
    raise NotImplementedError("User registration service is not implemented yet.")


def authenticate_user(email, password):
    """Authenticate an existing student user.

    TODO:
        - Look up User by email.
        - Verify password using werkzeug.security.check_password_hash.
    """
    raise NotImplementedError("User authentication service is not implemented yet.")
