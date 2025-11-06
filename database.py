from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os

load_dotenv()
# Provide a sensible default (local sqlite) so the project can run when DATABASE_URL
# isn't set in the environment during development.
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

# If using sqlite, pass check_same_thread flag; for other DBs connect_args should be empty.
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}
engine = create_engine(DATABASE_URL, connect_args=connect_args)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()



