

#__file__ is a special built-in variable in Python that stores the path of the current script file.
import os
import sys
current = os.path.dirname(__file__)
parent =  os.path.abspath(os.path.join(current, '..'))
#—now Python will search from the root folder. Let me make it crystal clear.
#os.path.abspath() resolves symbols like .. by canceling the previous directory and returning the normalized absolute path.
sys.path.append(parent)
from Backend .db_helper import fetch_expense_for_date



def test_fetch_expense_for_date_valid_date():
     expense_data=fetch_expense_for_date("2024-08-07")
     assert len(expense_data)==1
     assert expense_data[0]['amount']==200
     assert expense_data[0]['category']=='Food'
     assert expense_data[0]['notes']=='chapati'

def test_fetch_expense_for_date_valid_invaliddate():
     expense_data=fetch_expense_for_date("2024-08-08")
     assert len(expense_data)==0
     
     







