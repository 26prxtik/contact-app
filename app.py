import streamlit as st
import pandas as pd
import requests 

st.set_page_config(page_title="contact App",page_icon="🍒")
st.title("Contact app using api")
st.write("Cick the button to fetch the user data from the api")
if st.button("fetch user data"):
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    st.success("user data fetched successfully")
    st.write("this is warnig data is not real")
    st.error("this is error data is not real")
    
    user_list = []
    for user in users:
        user_data = {
            "id": user["id"],
            "name": user["name"],
            "username": user["username"],
            "email": user["email"],
            "phone": user["phone"],
            "City": user["address"]["city"],
            "Company": user["company"]["name"]
        }
        user_list.append(user_data)
    df = pd.DataFrame(user_list)
    st.subheader("user information")
    st.dataframe(df, use_container_width=True)

    

