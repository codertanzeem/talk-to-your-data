import os
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

import groq
import pandas as pd
from langchain_groq import ChatGroq
from langchain.agents import create_agent
from langchain.tools import tool
from langgraph.checkpoint.memory import InMemorySaver
import streamlit as st


df: pd.DataFrame = None  # Initialize the DataFrame to None

def set_df(_df: pd.DataFrame):  
    """Set the global DataFrame variable to the provided DataFrame."""
    global df
    df = _df


if "messages" not in st.session_state:
    st.session_state.messages = []  # Initialize the messages list in session state


@tool
def get_data_info():
    """get colums, data types, shape and first five rows of the uploaded csv file"""
    if df is None:
        return "No data available. Please upload a CSV file."

    return f"""
    Columns and data types: {df.dtypes.to_string()}
    Shape: {df.shape}
    First Five Rows:{df.head().to_string()} 
    """
    
     
@tool
def query_data(query: str):
    """filter rows using a pandas query condition
    example: 'Age>30 and department =='Engineering"""
    if df is None:
        return "No data available. Please upload a CSV file."

    try:
        filtered_df = df.query(query)
        return f"Found {len(filtered_df)} rows:\n{filtered_df.to_string()}"
    except Exception as e:
        return f"Error in query: {e}" 


@tool
def analyze_data(expression : str):
    """Run a pandas expression on the dataframe (referred to as df)
    Examples:
    df['Salary'].mean() - Calculate the mean of the Salary column
    df.groupby('Department')['Salary'].mean() - Calculate the mean Salary for each Department
    df['City'].value_counts() - Count the occurrences of each unique value in the City column"""
    if df is None:
        return "No data available. Please upload a CSV file."

    try:
        _df = df
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"Error in analysis: {e}"


# Fetch API key from Streamlit Cloud Secrets first, then fall back to local .env
try:
    groq_api_key = st.secrets["GROQ_API_KEY"]
except Exception:
    groq_api_key = os.getenv("GROQ_API_KEY")

all_tools = [get_data_info, query_data, analyze_data]
llm = ChatGroq(model="openai/gpt-oss-20b", api_key=groq_api_key)  # Initialize the Groq LLM


system_prompt = """ You are a data analysis assistant.You help users analyze their data. 
You have access to the following tools, use them to answer user questions about the data.
1. get_data_info: Get information about the uploaded CSV file, including columns, data types, shape, and the first five rows.
2. query_data: Filter rows in the DataFrame using a pandas query condition.
3. analyze_data: Run a pandas expression on the dataframe (referred to as df).

Always use get_data_info first to understand the structure of the data before performing any queries or analysis."""


MemorySaver = InMemorySaver()  # Initialize the in-memory saver for conversation history


agent = create_agent(
    model=llm,
    tools=all_tools,
    system_prompt=system_prompt,
    checkpointer=MemorySaver,
)


def run_agent(user_input: str):
    """Run the agent with the provided user input and return the response."""

    response = agent.invoke(
        {"messages": [{"role": "user", "content": user_input}]},
        {"configurable": {"thread_id": "1"}},
    )

    answer = response["messages"][-1].content
    return answer


# Let's build our UI using Streamlit
st.title("Data Analysis Assistant")
st.write("Upload your CSV file to start analysing your data.")

file = st.file_uploader("Upload a CSV file", type=["csv"])

if file is not None:
    df = pd.read_csv(file)
    set_df(df)

    st.success(
        f"Successfully uploaded {file.name} "
        f"with {df.shape[0]} rows and {df.shape[1]} columns."
    )

    st.subheader("Dataset Preview")
    st.dataframe(df.head())

    st.subheader("Dataset Information")
    st.write(f"Rows: {df.shape[0]}")
    st.write(f"Columns: {df.shape[1]}")

else:
    st.info("Please upload a CSV file to begin.")

query = st.chat_input("Ask a question about your data or request an analysis:")

for mgs in st.session_state.messages:
    role = mgs["role"]
    content = mgs["content"]
    st.chat_message(role).markdown(content)


if query:
    st.chat_message("user").markdown(query)

    st.session_state.messages.append({"role": "user", "content": query})
    response = run_agent(query)
    st.chat_message("assistant").markdown(response)

    st.session_state.messages.append({"role": "assistant", "content": response})
