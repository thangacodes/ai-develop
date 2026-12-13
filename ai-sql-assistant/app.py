import streamlit as st
import sqlite3
from dotenv import load_dotenv
import os
from openai import OpenAI

# Load environment variables and setup OpenAI client
load_dotenv()
openai_key = os.getenv("OPENAI_API_KEY")
client     = OpenAI(api_key=openai_key)

def generate_sql_from_question(question):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an assistant that converts natural language questions into SQL queries."},
            {"role": "user", "content": question}
        ]
    )
    sql_query = response.choices[0].message.content
    return sql_query


st.set_page_config(page_title="AI SQL Assistant")
st.title("AI SQL Assistant")
st.write("Ask a question in plain English, and I'll help you turn it into SQL.")

with st.form("user_question_form"):
  user_question = st.text_input("What would you like to know about your data?")
  submitted = st.form_submit_button("Generate SQL")

if submitted:
  sql = generate_sql_from_question(user_question)
  st.subheader("Generated SQL")
  st.code(sql, language="sql")

st.subheader("Results")
st.write("Your query results will appear here.")
