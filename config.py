from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# PostgreSQL database configuration
DB_HOST = "localhost"
DB_PORT = "5432"
DB_NAME = "fastapi_db"
DB_USER = "postgres"
DB_PASSWORD = "postgres"

# PostgreSQL database URL
DATABASE_URL = (
    f"postgresql://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)

# Create database engine
engine = create_engine(DATABASE_URL)

# Create SessionLocal
SessionLocal = sessionmaker(
    # Do not automatically commit transactions.
    # We will explicitly call db.commit() when we want to save changes.
    autocommit=False,

    # Do not automatically flush changes to the database.
    # SQLAlchemy will flush changes when needed or when we explicitly call db.flush().
    autoflush=False,

    # Use the database engine created above.
    bind=engine
)