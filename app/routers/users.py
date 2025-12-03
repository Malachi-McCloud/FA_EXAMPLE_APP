from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, database, auth 

router = APIRouter()

#router.post("/register")
def register(username: str, password: str, db: Session = Depends(database.get_db)):
    # Check if UserName already exists
    if db.query(model.User).filter(models.User.username == username).first():
        raise HTTPException(status_code=400, detail="UserName Already Exists")
    
    # Hash password before saving
    hashed_pw = auth.hash_password(password)
    user = models.User(username=username, hashed_password=hashed_pw)

    # Save user to DB
    db.add(user)
    db.commit()
    return {"msg": "Registered"}

@router.post("/login")
def login(username: str, password: str, db: Session = Depends(database.get_db)):
    # Find user by username
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user or not auto.verify_password(password, user.hash_password):
        raise HTTPException(status_code=401, detail="Invalid Credentials")

    
    # Create JWT token
    token = auth.create_access_token({"sub": user.username})
    return {"access_token": token, "token_type": "bearer"}