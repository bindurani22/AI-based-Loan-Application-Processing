from sqlalchemy import create_engine
from sqlalchemy import text


from mock_services.database.connection import engine

try:
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 1"))
        print("Database connection successful:",result.scalar())
except Exception as e:
    print("Database connection failed:",e)

finally:
    engine.dispose()
