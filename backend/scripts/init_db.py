"""Create missing local database tables without dropping existing data."""

import sys
from pathlib import Path

BACKEND_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND_ROOT))

from app import create_app
from app.extensions import db
from app import models  # noqa: F401


def main():
    app = create_app()
    with app.app_context():
        db.create_all()
        table_names = ", ".join(sorted(db.metadata.tables))
    print(f"Database initialized; existing data preserved. Tables: {table_names}")


if __name__ == "__main__":
    main()
