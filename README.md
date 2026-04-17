# 📊 Dynamic Text-to-SQL Agent: Instant CSV-to-SQL Analysis

[![Python](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Ollama](https://img.shields.io/badge/Ollama-Llama3-orange?logo=ollama&logoColor=white)](https://ollama.com/)
[![Streamlit](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Framework-121212?logo=chainlink&logoColor=white)](https://langchain.com/)

This version of the project transforms the application into a **Dynamic Data Analysis tool**. Instead of querying a pre-set database, you can now **simply drop any CSV file** and start asking questions in plain English immediately. The app dynamically builds a relational database from your file, generates optimized SQL, and returns the insights in real-time.

---

## 🚀 Key Features

- **📥 Drag-and-Drop Analysis**: Upload any CSV file via the sidebar to start your analysis.
- **🔄 On-the-Fly DB Creation**: Automatically converts your flat CSV into a queryable SQL database.
- **🗣️ Natural Language Interface**: Use plain English to perform complex data operations like averages, filtering, and grouping.
- **🧠 Zero-Shot SQL Generation**: Powered by **Llama 3**, it handles custom headers and data types without any manual configuration.
- **📈 Data Preview**: Expander widget to view the top 5 rows of your data for quick reference.
- **🔒 Local & Secure**: No data is uploaded to external clouds. Your files are processed locally via Ollama.

---

## ⚙️ How it Works

1. **Upload**: You provide a CSV file through the UI.
2. **Transform**: The app uses `Pandas` to parse the file and `sqlite3` to create a temporary table named `data`.
3. **Connect**: LangChain's `SQLDatabase` utility bridges the AI to this temporary storage.
4. **Query**: When you ask a question, the Llama 3 model uses the schema to write a SQLite-compatible query.
5. **Display**: The result is fetched and displayed instantly on the dashboard.

---

## 🏗️ Getting Started

### 1. Prerequisites

- [Ollama](https://ollama.com/) installed and running.
- Pull the Llama 3 model:
  ```bash
  ollama pull llama3
  ```

### 2. Run the App

Install dependencies and start the dynamic agent:

```bash
# Using UV (Recommended)
uv sync
uv run streamlit run app.py

# Using Pip
pip install -r requirements.txt # Make sure pandas is included
streamlit run app.py
```

---

## 📝 Example Usage

1. **Upload `sales_data.csv`**
2. **Ask**: *"Total revenue per region"*
3. **Generated SQL**: `SELECT region, SUM(revenue) FROM data GROUP BY region;`
4. **Result**: A clean table showing the summary.

---

## 📁 Project Structure

- `app.py`: The dynamic Streamlit app featuring file upload and text-to-SQL logic.
- `pyproject.toml`: Modern dependency management (includes `pandas`, `streamlit`, `langchain`).
- `README.md`: Updated documentation for the dynamic version.
- `temp_data.db`: Created automatically upon file upload.

---

Built with ❤️ for flexible data exploration.
