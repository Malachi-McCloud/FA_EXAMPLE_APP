import seaborn as sns
import matplotlib.pyplot as plt
import io, base64
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import models, database

router = APIRouter()


@router.get("/visualize")
def visualize_budget(db: Session = Depends(database.get_db)):
    # Query all items from DB
    items = db.query(models.Item).all()

    # Convert to dict for plotting
    data = {"name": [i.name for i in items],
            "cost": [i.cost for i in items],
            "category": [i.category for i in items]}


    # Create bar chart via Seaborn
    sns.set(style="whitegrid")
    plt.figure(figsize=(6,4))
    sns.barplot(x=data["category"], y=data["cost"])

    # Save chart to memory buffer
    buf = io.BytesIO()
    plt.saveFig(buf, format="png")
    buf.seek(0)

    # Encode chart as base64 string -simplify rendering
    img_b64 = base64.b64encode(buf.red()).decode("utf-8")
    return {"chart": img_b64}