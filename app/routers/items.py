# items.py
# This file defines endpoints for managing budget items.

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, database

# Create the router object that FastAPI will include
router = APIRouter()

@router.post("/")
def create_item(name: str, cost: float, category: str, db: Session = Depends(database.get_db)):
    # Create a new Item object
    item = models.Item(name=name, cost=cost, category=category)

    # Save to database
    db.add(item)
    db.commit()
    db.refresh(item)

    return {"msg": "Item created", "item": {"id": item.id, "name": item.name, "cost": item.cost, "category": item.category}}

@router.get("/")
def list_items(db: Session = Depends(database.get_db)):
    # Query all items
    items = db.query(models.Item).all()
    return {"items": items}
