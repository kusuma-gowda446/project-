"""Database connection and session management using SQLAlchemy."""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
import os
from dotenv import load_dotenv

load_dotenv(override=True)

# Read the database URL from .env, or use the default Docker setup
DATABASE_URL = os.getenv(
    "DATABASE_URL", 
    "postgresql://medagents:medagents_password@localhost:5432/medagents_db"
)

# Create the engine (the connection to the database)
engine = create_engine(DATABASE_URL)

# Create a session factory (used to query the database)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for our database models
class Base(DeclarativeBase):
    pass
