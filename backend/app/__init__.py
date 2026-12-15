"""Application factory package for the BorrowBack backend scaffold.

Future responsibility:
    Initialize the Flask application, load configuration from Config,
    bind extensions (SQLite/SQL, sessions), and register route blueprints.

Note:
    Scaffold only — no working Flask app or endpoints are implemented yet.
"""


def create_app(config_object=None):
    """Create and configure the BorrowBack Flask application instance.

    TODO:
        - Instantiate Flask pointing templates/static to ../frontend if desired.
        - Load configuration via app.config.from_object().
        - Initialize database, session, and upload folder extensions.
        - Register auth, items, borrowing, reviews, and notifications blueprints.
    """
    raise NotImplementedError("Application factory is not implemented yet.")
