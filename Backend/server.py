from fastapi import FastAPI
from datetime import date
import db_helper
from pydantic import BaseModel
from typing import List
class Expense(BaseModel):
    
    amount:float
    category:str
    notes:str
class AnalyticsRequest(BaseModel):
    start_date: date
    end_date: date


app=FastAPI()
@app.get("/expenses/{expense_date}",response_model=List[Expense])
def get_expenses(expense_date:date):
    expenses=db_helper.fetch_expense_for_date(expense_date)
    return expenses
@app.post("/expenses/{expense_date}")
def add_expense(expense_date:date,expenses:List[Expense]):
    db_helper.delete_expense_for_date(expense_date)
    for expense in expenses:
        db_helper.insert_expenses_for_date(expense_date,expense.amount,expense.category,expense.notes)
       

@app.post("/analystics")
def analytic_hadler(data_range:AnalyticsRequest):
    data=db_helper.fetch_expense_summary(data_range.start_date,data_range.end_date)
    
    total_sum=sum([expense ['total_amount'] for expense in data ])
    breakdown=[]
    for row in data:
        percentage=(row['total_amount']/total_sum)*100
        breakdown.append({'category':row['category'],'total':row['total_amount'],'percentage':f'{percentage:.2f}'})
    return breakdown   




