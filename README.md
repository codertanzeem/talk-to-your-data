# Talk to Your Data – AI Data Analysis Assistant

An AI-powered data analysis application that allows users to upload CSV datasets and interact with their data using natural language.

Instead of manually writing Pandas queries, users can ask questions about their datasets and receive analysis through an AI agent powered by Groq and LangChain.

## Project Overview

Talk to Your Data is a Streamlit-based application designed to simplify data exploration and analysis. Users can upload a CSV file, preview the dataset, and ask questions about their data through an AI-powered chat interface.

The application uses an AI agent equipped with custom Python tools to retrieve dataset information, filter records, and perform data analysis.

## Features

- **CSV File Upload:** Upload CSV datasets directly through the Streamlit interface.
- **Dataset Preview:** View the first five rows of the uploaded dataset.
- **Dataset Information:** Retrieve the number of rows, columns, and column data types.
- **Natural Language Interaction:** Ask questions about the uploaded dataset using a chat interface.
- **Data Filtering:** Filter dataset records using Pandas query operations.
- **Data Analysis:** Perform calculations and aggregations using Pandas expressions.
- **AI Agent:** Use an LLM-powered agent to select and execute the available data analysis tools.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data manipulation and analysis |
| LangChain | AI agent and tool integration |
| LangChain-Groq | Groq model integration |
| Groq | Large language model inference |
| LangGraph | Conversation memory and checkpointing |
| python-dotenv | Environment variable management |

## AI Agent Tools

The application provides the AI agent with three custom tools:

### 1. get_data_info
Retrieves dataset information, including:
- Column names and data types
- Dataset dimensions
- First five rows

### 2. query_data
Filters records from the uploaded DataFrame using Pandas query conditions.

### 3. analyze_data
Executes Pandas expressions to perform calculations and aggregations, such as:
- Calculating averages
- Grouping data
- Counting unique values
- Performing statistical analysis

## Application Workflow

1. Launch the Streamlit application.
2. Upload a CSV dataset.
3. Preview the uploaded dataset and its dimensions.
4. Ask questions through the chat interface.
5. The AI agent uses the available tools to retrieve information and perform analysis.
6. View the generated response in the chat interface.

## Project Structure

```text
Talk-to-Your-Data/
│
├── app.py
├── requirements.txt
├── sales_data.csv
├── README.md
├── .gitignore
└── .env                 # Local only - not uploaded to GitHub
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Talk-to-Your-Data
```

### 2. Create a virtual environment

```bash
python -m venv env
```

Activate it on Windows:

```powershell
.\env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Never share or commit your API key.

### 5. Run the application

```bash
streamlit run app.py
```

Open the local URL displayed in your terminal to access the application.

## Sample Dataset

The repository includes a sample retail sales dataset (`sales_data.csv`) containing 1,000 records and 9 columns, covering:

- Transaction information
- Customer information
- Gender and age
- Product categories
- Quantity purchased
- Price per unit
- Total transaction amount

## Project Objective

The objective of this project is to explore how Large Language Models and AI agents can make data analysis more accessible by allowing users to interact with structured datasets through natural language.

---

**Project Category:** Artificial Intelligence | Data Analysis | AI Agents | Natural Language Data Interaction

**Status:** Completed – Local application prototype.