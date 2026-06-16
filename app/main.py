from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI()

# In-memory database for demonstration
db: Dict[int, Dict] = {}
next_id = 1

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.post("/items/", response_model=Item)
async def create_item(item: Item):
    global next_id
    db[next_id] = item.model_dump()
    db[next_id]["id"] = next_id
    next_id += 1
    return item

@app.get("/items/", response_model=List[Item])
async def read_items():
    return list(db.values())

@app.get("/items/{item_id}", response_model=Item)
async def read_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    return db[item_id]

@app.put("/items/{item_id}", response_model=Item)
async def update_item(item_id: int, item: Item):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    db[item_id] = item.model_dump()
    db[item_id]["id"] = item_id
    return item

@app.delete("/items/{item_id}")
async def delete_item(item_id: int):
    if item_id not in db:
        raise HTTPException(status_code=404, detail="Item not found")
    del db[item_id]
    return {"message": "Item deleted"}
