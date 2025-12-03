# models.property
# File defines the database tables using SQLAlchemy ORM

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base

# User table stores login information
class User(Base):
    __tablename__ = "users" # table name in MySQL

    # Columns
    id = Column(Integer, primary_key=True, index=True) # UID
    username = Column(String(50), unique=True, index=True) # unique entries only
    hashed_password = Column(String(255)) # store hashed passwords only

    # Relationships
    items = relationship("Item", back_populates="owner")

# Item Table to store budget entries
class Item(Base):
    __tablename__ = "items"

    # Columns
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100)) # e.g  "The item"
    cost = Column(Float) # egg 10000
    category = Column(String(50)) # Support items

    # Foreign Key Links item to user
    owner_id = Column(Integer, ForeignKey("users.id"))
    owner = relationship("User", back_populates="items")
