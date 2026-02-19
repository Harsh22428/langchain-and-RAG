from langchain_google_genai import GoogleGenerativeAI

from dotenv import load_dotenv
load_dotenv()
import streamlit as st
model=GoogleGenerativeAI(model='gemini-2.5-flash')

st.header("Chat Model UI")

user_query=st.text_input("Enter Your Query")
if st.button("Submit"):
    result=model.invoke(user_query)
    st.write(result)