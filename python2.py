#question-2

from datetime import data
import os 
from typing import Annotated
from fastapi import FastAPI, status
from pydantic import BaseModel

app = FastAPI()
class ItemIn(BaseModel):
    name: str
    price: float

class Itemout(ItemIn):
    id: int

db: list[Itemout]= []

@app.post("/item/", response_model=ItemOut,status_code =status.HTTP_201_CREATED)
def created_Item(Item:ItemInt) -> Itemout:
   obj =Item(id=len(db) +1, **item.model_dump())
   db.append(obj)
   return obj





