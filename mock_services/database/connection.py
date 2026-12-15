from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

DATABASE_URL =(
    "postgresql+psycopg://loan_user:loan_dev@localhost:5432/loan_workflow"
)

engine = create_engine(
    DATABASE_URL,
    echo=True,
    pool_pre_ping=True,
)

SessionLocal = sessionmaker(
    autoflush=False, 
    bind=engine)
