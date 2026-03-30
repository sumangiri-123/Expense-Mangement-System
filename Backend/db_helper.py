import mysql.connector
from contextlib import contextmanager
from logging_setup import setup_logger
import logging
logger=setup_logger(logging)

@contextmanager
def get_db_coonection(commit=False):
  from contextlib import contextmanager


@contextmanager
def get_db_coonection(commit=False):
    connection = None
    cursor = None

    try:
        connection = mysql.connector.connect(
            host="localhost",
            user="root",
            password="suman123",
            database="expense_manager"
        )

        cursor = connection.cursor(dictionary=True)

        yield cursor   # ✅ MUST run

        if commit:
            connection.commit()

    except Exception as e:
        print("Database connection failed:", e)
        raise   # 🔥 VERY IMPORTANT

    finally:
        if cursor:
            cursor.close()
        if connection:
            connection.close()
    

def fetch_all_records():
    logger.info("fetch_all_records ar called")
    with get_db_coonection() as cursor:

        cursor.execute("SELECT * FROM expenses")
        expenses=cursor.fetchall()
        for expense in expenses:
            print(expense)
        

def fetch_expense_for_date(expense_date):
    logger.info(f"fetch_expenses_for_date called with {expense_date}")
    with get_db_coonection() as cursor:
        cursor.execute("SELECT * FROM expenses WHERE expense_date=%s",(expense_date,))
        expenses=cursor.fetchall()
        return expenses
    
def insert_expenses_for_date(expense_date,amount,category,notes):
   logger.info(f"insert_expenses_for_date called with {expense_date}")
   with get_db_coonection(commit=True) as cursor:
        cursor.execute("INSERT INTO expenses(expense_date,amount,category,notes) VALUES (%s ,%s,%s,%s)",
                       (expense_date,amount,category,notes)
                       )
  
def delete_expense_for_date(expense_date):
    logger.info(f"insert_expenses_for_date called with {expense_date}")
    with get_db_coonection(commit=True) as cursor:
        cursor.execute("DELETE FROM expenses WHERE expense_date=%s",(expense_date,)
               )
def fetch_expense_summary(start_date,end_date):
    logger.info(f"fetch_expense_summary called with {start_date} and {end_date}")

    with get_db_coonection() as cursor:
        cursor.execute("""
                    SELECT category, SUM(amount) AS total_amount
                    FROM expenses
                    WHERE expense_date BETWEEN %s AND %s
                    GROUP BY category;
                    """,
                    (start_date, end_date)
)
        summary=cursor.fetchall()
        return summary

if __name__=="__main__":

#    print('next')
    # fetch_expense_for_date("2024-08-02")
   #fetch_expense_for_date("2024-08-20")  
#    fetch_expense_for_date("2024-08-20")
    #insert_expenses_for_date("2024-08-07",200,'Food','chapati')
  #  delete_expense_for_date("2024,08,24")
#   delete_expense_for_date("2024-08-20")
    print(fetch_expense_summary("2024-08-2","2024,8,4"))

   
    
