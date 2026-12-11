import os

from dotenv import load_dotenv
from sqlalchemy import URL, create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

load_dotenv()


def get_database_url() -> str | URL:
    """Use DATABASE_URL when configured, otherwise build a PostgreSQL URL."""
    configured_url = os.getenv("DATABASE_URL")
    if configured_url:
        return configured_url

    return URL.create(
        drivername="postgresql+psycopg2",
        username=os.getenv("POSTGRES_USER", "mlops_user"),
        password=os.getenv("POSTGRES_PASSWORD", ""),
        host=os.getenv("POSTGRES_HOST", "localhost"),
        port=int(os.getenv("POSTGRES_PORT", "5432")),
        database=os.getenv("POSTGRES_DB", "mlops_db"),
    )


# Base class for ORM models.
Base = declarative_base()

# Engine creation is lazy: importing the FastAPI application does not connect
# to PostgreSQL.
url = get_database_url()
engine_options: dict = {"future": True, "pool_pre_ping": True}
if str(url).startswith("sqlite"):
    engine_options["connect_args"] = {"check_same_thread": False}
engine = create_engine(url, **engine_options)

# Request-scoped sessions are created by get_db in main.py.
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)


