#question-1

from fastapi import FastAPI
from pydantic import BaseModel

app =FastAPI()
expanses= []

class Expancse(BaseModel):
    name:str
    amout: float
    category: str

#post
@app.post("/expanses")
def create_expenses(expanse:Expancse):
    expanse.append(expanse)
    return {"message","expense created"}

#get
@app.get("/expanses")
def get_expenses():
        return {"message","expenses"}

#fillter
@app.get("/expanses/category/{category}")
def get_expenses_by_category(category:str):
     filtered_expanses = [
          expense for expense in get_expenses
          if expense.category.lower()== category.lower()

     ]
     return{"catogory":category}

#total expanse
@app.get("/total")
def get_toatal()->TotalsResponses:
     tota_expanse = sum(expanse.amount for expanse in expanses)
     
@app.get("/totals/")
def get_totals():
    total_expense = sum(item["amount"] for item in expenses)
    total_salary = sum(item["amount"] for item in salaries)
    remaining_amount = total_salary - total_expense
    return {
        "total_expense": total_expense,
        "total_salary": total_salary,
        "remaining_amount": remaining_amount
    }