from collections.abc import Generator
from sqlalchemy.orm import Session

from mock_services.database.connection import SessionLocal

def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()

    try:
        yield db
    finally:
        db.close()

