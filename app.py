import os
import sqlite3
import streamlit as st
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Import the modern Google GenAI SDK
from google import genai

# Initialize the client. It will automatically look for the "GEMINI_API_KEY" variable.
api_key = os.getenv("GEMINI_API_KEY") or os.getenv("Gemini API Key")
client = genai.Client(api_key=api_key)

## Function to load Google gemini model and provide sql query as response
def get_gemini_response(question, prompt_list):
    # Using 'gemini-3.5-flash' to avoid the 404 retired model error
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=[prompt_list[0], question]
    )
    return response.text

## Function to retrieve query from the sql database
def read_sql_query(sql, db): 
    conn = sqlite3.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    rows = cur.fetchall()
    conn.commit()
    conn.close()
    
    for row in rows:
        print(row)
    return rows

## Define Your Prompt 
prompt = [
    """
You are an expert in converting English questions to SQL query!
The SQL database has the name STUDENT and has the following columns 
- NAME, CLASS, SECTION and MARKS 

For example, 
Example 1 - How many entries of records are present the SQL command will be something like this: SELECT COUNT(*) FROM STUDENT; 
Example 2 - Tell me all the students studying in Data Science class?, the SQL command will be something like this: SELECT * FROM STUDENT where CLASS="Data Science";

Provide only the raw SQL query. Do not include markdown formatting like ```sql or ``` blocks. Do not include the word 'sql' in the response.
"""
]

## Streamlit App UI
st.set_page_config(page_title="I can Retrieve Any SQL query")
st.header("Gemini App To Retrieve SQL Data")

question = st.text_input("Input: ", key="input")
submit = st.button("Ask the question")

# If submit is clicked
if submit:
    response = get_gemini_response(question, prompt)
    
    # Strip away any accidental whitespace or trailing characters from the LLM
    clean_query = response.strip()
    print(f"Generated SQL Query: {clean_query}")
    
    try:
        data = read_sql_query(clean_query, "student.db")
        st.subheader("The Response is") 
        for row in data:
            print(row)
            st.write(row) 
    except Exception as e:
        st.error(f"An error occurred while executing the SQL query: {e}")
