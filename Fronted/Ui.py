import streamlit as st
from Ui_Add_Update import update
from Ui_Analytics import Analystics
st.title("Expense Tracking System")
tab1,tab2=st.tabs(["Add/Update","Analytics"])

with tab1:
        update()
       

with tab2:
        Analystics()
        