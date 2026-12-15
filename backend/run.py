"""Entrypoint for the local BorrowBack Flask development server."""

import os

from app import create_app


def main():
    app = create_app()
    app.run(
        host="127.0.0.1",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )


if __name__ == "__main__":
    main()
