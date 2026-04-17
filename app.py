import streamlit as st
import pandas as pd
import sqlite3
import os
from langchain_community.utilities import SQLDatabase
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Page Setup
st.set_page_config(page_title="Dynamic Text-to-SQL", layout="wide")
st.title("📊 Dynamic SQL Agent")
st.write("Upload a CSV file and ask questions in plain English.")

# Sidebar - File Upload
st.sidebar.header("📁 Data Source")
uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file:
    try:
        # Load data into pandas
        df = pd.read_csv(uploaded_file)
        st.sidebar.success(f"Loaded: {uploaded_file.name}")
        st.sidebar.write(f"Shape: {df.shape}")

        # Display data preview
        with st.expander("👀 Preview Data"):
            st.dataframe(df.head())

        # Create/Update SQLite Database
        db_path = "temp_data.db"
        # Table name will be 'data'
        table_name = "data"
        
        conn = sqlite3.connect(db_path)
        df.to_sql(table_name, conn, if_exists="replace", index=False)
        conn.close()

        # Database Connection (LangChain)
        db = SQLDatabase.from_uri(f"sqlite:///{db_path}")

        # Local LLM (Ollama)
        llm = ChatOllama(
            model="mistral",
            temperature=0
        )

        # Prompt (LCEL Style)
        prompt = ChatPromptTemplate.from_template("""
        You are a senior data analyst and SQL expert.
        
        Given the database schema below, write a correct SQLite query
        that answers the user's question.
        
        Rules:
        - Use ONLY the table 'data'
        - Use only the columns present in the schema
        - Do NOT explain anything
        - Return ONLY the SQL query
        
        Schema:
        {schema}
        
        Question:
        {question}
        """)

        # LCEL Runnable Pipeline
        sql_chain = (
            prompt
            | llm
            | StrOutputParser()
        )

        schema = db.get_table_info()

        # Main UI
        question = st.text_input(
            "Ask something about your data:",
            placeholder="e.g., What is the average of column X?"
        )

        if question:
            with st.spinner("🧠 Generating SQL..."):
                sql_query = sql_chain.invoke(
                    {"schema": schema, "question": question}
                ).strip()

                st.subheader("🛠️ Generated SQL")
                st.code(sql_query, language="sql")

                st.subheader("📈 Results")
                try:
                    query_result = db.run(sql_query)
                    # Convert string result back to a list/dict if possible for better display
                    st.write(query_result)
                except Exception as sql_err:
                    st.error(f"SQL execution error: {sql_err}")

    except Exception as e:
        st.error(f"❌ Error loading file: {e}")
else:
    st.info("💡 Please upload a CSV file in the sidebar to get started.")

# Footer
st.markdown("---")
st.caption("Powered by LangChain 1.2 • Ollama • Llama 3 • Streamlit")