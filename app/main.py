# main.py
# This is the entry point of your FastAPI application.
# It wires together the database, models, and routers (modular route files).

# Import FastAPI itself
from fastapi import FastAPI

# Import your SQLAlchemy models and database connection
from . import models, database

# Import your modular route files (users, items, visualize)
# These will hold the actual endpoints for login, budget items, and charts.
from .routers import users, items, visualize

# Create all tables in the database (if they don't exist yet).
# This ensures that when you run the app, SQLAlchemy will generate the tables
# defined in models.py (User, Item).
models.Base.metadata.create_all(bind=database.engine)

# Initialize the FastAPI app.
# This "app" object is what Uvicorn looks for when you run `uvicorn app.main:app`.
app = FastAPI(
    title="Budget Tracker API",       # shows up in Swagger docs
    description="A FastAPI app with login and budget visualization", 
    version="1.0.0"
)

# Include routers (these are modular files that hold your endpoints).
# Each router groups related routes together (users, items, visualization).
# The prefix adds a path segment (e.g. /users/register).
# The tags help organize endpoints in Swagger UI.
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(items.router, prefix="/items", tags=["Items"])
app.include_router(visualize.router, prefix="/visualize", tags=["Visualization"])

# Optional: a simple root endpoint to confirm the app is running.
# Visiting http://127.0.0.1:8000/ will return this message.
@app.get("/")
def read_root():
    return {"msg": "Budget Tracker API is running!"}
