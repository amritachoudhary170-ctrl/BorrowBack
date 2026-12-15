"""Extension placeholders for the BorrowBack backend scaffold.

Future responsibility:
    Provide shared helper handles for SQLite database connections,
    Flask session management, Werkzeug password hashing helpers, and upload utilities.
"""


def init_extensions(app):
    """Bind backend extensions to the Flask application.

    TODO:
        - Initialize SQLite connection / teardown hooks.
        - Configure server-side or signed Flask session handling.
        - Ensure the upload directory exists on startup.
    """
    raise NotImplementedError("Extensions initialization is not implemented yet.")
