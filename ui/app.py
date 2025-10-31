import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import asyncio
import pandas as pd
import json
from mcp_client.client import run_agent

st.set_page_config(page_title="Natural Language → SQL Chatbot", layout="wide")
st.title("Natural Language → SQL")

query = st.text_input("Enter your query:")

def render_table(data):
    """Render a structured table in Streamlit."""
    if data and "headers" in data and "rows" in data:
        df = pd.DataFrame(data["rows"], columns=data["headers"])
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("No table data found.")

async def get_agent_response(user_query):
    return await run_agent(user_query)

if st.button("Submit") and query.strip():
    with st.spinner("Processing..."):
        result = asyncio.run(get_agent_response(query))

    try:
        # Initialize containers
        messages = result.get("messages", []) if isinstance(result, dict) else getattr(result, "messages", [])
        agent_response = ""
        table_data = None
        sql_query = None

        # Parse messages
        for msg in messages:
            content = getattr(msg, "content", "")
            if getattr(msg, "__class__", None).__name__ == "AIMessage" and content:
                agent_response = content  # Save explanation or combined output

            try:
                data = json.loads(content)
                if isinstance(data, dict):
                    if "headers" in data and "rows" in data:
                        table_data = data
                    if "query" in data:
                        sql_query = data["query"]
            except Exception:
                continue

        # Show Agent Explanation
        if agent_response:
            st.markdown("### 🤖 Agent Explanation")
            st.info(agent_response)

        # Show SQL Query
        if sql_query:
            st.markdown("### 🧠 Generated SQL Query")
            st.code(sql_query, language="sql")

    except Exception as e:
        st.error(f"Error processing result: {e}")
