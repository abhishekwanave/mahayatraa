"""CLI script to initialize and seed the MahaYatra SQLite database."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database import SessionLocal
from app.services.seed_service import seed_reference_data


def main() -> None:
    db = SessionLocal()
    try:
        counts = seed_reference_data(db)
        print(f"Database seeded successfully: {counts}")
    finally:
        db.close()


if __name__ == "__main__":
    main()
