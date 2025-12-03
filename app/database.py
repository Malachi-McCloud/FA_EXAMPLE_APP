# database.property
# File sets up the connecton with FASTAPI and the MySQL datbase

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base


# Database URL = connection string
DATABASE_URL = "mysql+pymysql://budget_user:StrongPass123!@localhost:3306/budget_app"

# Create engine
engine = create_engine(DATABASE_URL)

# Create Session Local to create database sessions
SessionLocal = sessionmaker(autocommit=False, autoFlush=False, bind=engine)

# Base is the parent class for all the models
Base = declarative_base()

# Dependency function for FASTAPI routes
def get_db():
    try:
        yield db # yield = give the session to the route
    finally:
        db.close()