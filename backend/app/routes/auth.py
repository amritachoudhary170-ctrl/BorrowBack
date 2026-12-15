"""Authentication routes placeholder for BorrowBack.

Future responsibility:
    Handle login, registration, logout, and campus verification routes
    corresponding to frontend templates login.html and register.html.
"""


def login_route():
    """Handle GET/POST /login.

    TODO:
        - Render login.html on GET.
        - Validate credentials via auth_service and set Flask session on POST.
    """
    raise NotImplementedError("Login route is not implemented yet.")


def register_route():
    """Handle GET/POST /register.

    TODO:
        - Render register.html on GET.
        - Validate campus email and create user via auth_service on POST.
    """
    raise NotImplementedError("Register route is not implemented yet.")


def logout_route():
    """Handle POST /logout.

    TODO: Clear Flask session and redirect to landing/login page.
    """
    raise NotImplementedError("Logout route is not implemented yet.")
