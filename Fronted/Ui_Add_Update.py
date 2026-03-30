import requests
import streamlit as st

Api_Url="http://127.0.0.1:8000"  
expenses=[]
categories=['Rent','Food','Shopping','Entertainment','Notes','Other']
def update():
        
    date=st.date_input("Enter the date")
    response=requests.get(f"{Api_Url}/expenses/{date}")
    if response.status_code==200:
        data= response.json()
                
                
                
    else :    
        st.write(f"{response.status_code}")
        st.write("failed to retrieve the data")
                        
            
    with st.form("my_form"):

                    

        col1,col2,col3=st.columns(3) 
        with col1:
            st.subheader("Amount")  
        with col2:
            st.subheader("Category")     
        with col3:
            st.subheader("Notes")                   
                                            
            
                            
        for i in range(6):
            data_length=len(data)


            if i<data_length:
                amount=data[i]["amount"]
                category=data[i]['category']
                notes=data[i]['notes']
            else:
                amount=0.0
                category="Food"
                notes=" "





                            
            with col1:
                                            
                amount_input= st.number_input(label='Amount_Input',value= amount,key=f"{date}_amount_{i}",min_value=0.0,step=1.0,label_visibility='collapsed')
                                    

            with col2:
                                            
                select_box_input= st.selectbox(label='Select_Box',index=categories.index(category),key=f"{date}_category_{i}",options=categories,label_visibility='collapsed')
                                    
            with col3:
                                    
                notes_input = st.text_input(label="Notes",key=f"{date}_notes_{i}",value=notes,label_visibility='collapsed')  


            expenses.append({
                            'amount':amount_input,
                            'category':select_box_input,
                            'notes':notes_input

                    })         
                            # Every form must have a submit button.
        submitted = st.form_submit_button("Submit")
            
        if submitted:
                    st.write(expenses)
                            
                    updated_expense=[expense for expense in expenses if expense['amount']>0]



                    response=requests.post(f"{Api_Url}/expenses/{date}", json=updated_expense)
                    if response.status_code==200:
                        st.write(updated_expense)
                        st.success("The data is updated succesfully")
                    else:
                        st.write(updated_expense)
                        st. write(response.status_code)
                        st.write("Data is not updated succesfully")



                            