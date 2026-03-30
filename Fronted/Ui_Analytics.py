import requests
import streamlit as st
import altair as alt
import pandas as pd
Api_Url="http://127.0.0.1:8000"


def Analystics():
    col1,col2=st.columns(2) 
    with col1:
        start_date=st.date_input("Start Date")
    with col2:
        end_date=st.date_input("end_Date")
    data_range={
                'start_date':start_date.isoformat(),
                'end_date':end_date.isoformat()
        }        

    if st.button("Get Analytics"):
        
        response=requests.post(f"{Api_Url}/analystics",json=data_range)
        if response.status_code==200:
            data=response.json()
                      
        else:
                
            print("Data is not retrieved ")     
        if not data:
            st.write(f"No expense is there b/w thses{start_date} and {end_date}")                  
        else:
            df=pd.DataFrame(data) 
               
            chart = alt.Chart(df).mark_bar().encode(
                        x='category:N',
                        y='percentage:Q'
                        )

            st.altair_chart(chart, use_container_width=True)
              
            st.dataframe(df,hide_index=True)      

