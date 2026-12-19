
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL

# Locate .env in the project root
PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH, override=True)

password = os.getenv("DB_PASSWORD")

if not password:
    raise ValueError(
        f"DB_PASSWORD is missing. Check your .env file: {ENV_PATH}"
    )

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USER"),
    password=password,
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(database_url)

def test_connection():
    try:
        with engine.connect() as connection:
            result = connection.execute(
                text("SELECT current_database();")
            )
            print("Connected successfully!")
            print("Database:", result.scalar())

    except Exception as error:
        print("Database connection failed:", error)

if __name__ == "__main__":
    test_connection()
