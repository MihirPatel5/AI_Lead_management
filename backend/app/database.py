from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import time

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/ai_calling_mvp")

# Retry logic for Docker startup
engine = None
MAX_RETRIES = 5
RETRY_DELAY = 2

for i in range(MAX_RETRIES):
    try:
        engine = create_engine(DATABASE_URL)
        # Test connection
        with engine.connect() as connection:
            pass
        print("Database connected successfully.")
        break
    except Exception as e:
        print(f"Database connection failed (attempt {i+1}/{MAX_RETRIES}): {e}")
        if i < MAX_RETRIES - 1:
            time.sleep(RETRY_DELAY)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
