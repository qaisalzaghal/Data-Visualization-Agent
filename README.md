# 📊 Data Visualization Agent

An AI-powered data visualization application that uses LangChain and OpenAI's GPT-4o to analyze CSV files and generate charts based on natural language queries.

## 🎯 Features

- **CSV Upload**: Upload your data files through a user-friendly interface
- **Natural Language Queries**: Ask questions about your data in plain English
- **Automated Visualizations**: Generate matplotlib/seaborn charts automatically
- **Chat Interface**: Interactive conversation with your data using Streamlit
- **Session Management**: Multiple users can upload and analyze different datasets simultaneously

## 📋 Prerequisites

- Python 3.11
- OpenAI API Key (GPT-4o model access)
- pip (Python package manager)

## 🚀 Installation

1. **Clone or navigate to the project directory**
   ```bash
   cd "Data Visualization Agent"
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
    pip install -r requirements.txt
   ```

4. **Create a `.env` file**
   ```bash
   echo OPENAI_API_KEY=your_api_key_here > .env
   ```

## 📁 Project Structure

```
data-visualization-agent/
│
├── main.py              # FastAPI application (Backend & Endpoints)
├── agent.py             # AI Agent logic (LangChain configuration)
├── frontend.py          # Streamlit User Interface
├── requirements.txt     # Python dependencies
├── .env                 # API Keys (Not pushed to GitHub)
└── static/              
    ├── uploads/         # Stores uploaded CSV files
    └── images/          # Stores generated charts
```

## 🔧 File Descriptions

### `agent.py`
- **DataAgent Class**: Handles CSV analysis using LangChain's pandas dataframe agent
- **Key Methods**:
  - `__init__(csv_path)`: Initializes agent with CSV file and OpenAI API key
  - `ask(query)`: Processes natural language queries and generates responses/visualizations
- **Features**: Automatic matplotlib chart generation and file saving

### `main.py`
- **FastAPI Backend**: REST API server for file uploads and chat queries
- **Endpoints**:
  - `POST /upload`: Upload CSV files and create agent sessions
  - `POST /chat`: Send queries and receive responses
  - `GET /static/*`: Serve uploaded images and assets
- **Session Management**: Maintains active agents per uploaded file

### `frontend.py`
- **Streamlit UI**: Interactive web interface for users
- **Components**:
  - Sidebar file uploader
  - Chat message interface
  - Chart display
  - Column inspector
- **Features**: Real-time chat, image visualization, session persistence

## 🎬 Getting Started

1. **Start the FastAPI backend**
   ```bash
   uvicorn main:app --reload
   ```

2. **In another terminal, start the Streamlit frontend**
   ```bash
   streamlit run frontend.py
   ```

3. **Open your browser** to the Streamlit URL (typically `http://localhost:8501`)

4. **Upload a CSV file** through the sidebar

5. **Ask questions** like:
   - "Plot sales by region"
   - "Show me a histogram of prices"
   - "Create a correlation heatmap"
   - "What's the average value per category?"

## 📊 Example Workflow

1. Upload `sales_data.csv`
2. Ask: "Create a bar chart of total sales by product"
3. Agent analyzes the data and generates a visualization
4. Chart is displayed in the chat interface
5. Continue asking follow-up questions

## ⚙️ Configuration

### Environment Variables
- `OPENAI_API_KEY`: Your OpenAI API key (required)

### API Settings
- Backend URL: `http://127.0.0.1:8000`
- Streamlit runs on: `http://localhost:8501`

## 🔒 Security Notes

- Store your `.env` file securely and never commit it to version control
- `.gitignore` is configured to exclude sensitive files
- API keys are loaded from environment variables only

## 🛠️ Troubleshooting

- **"API Key not found"**: Ensure `.env` file exists with `OPENAI_API_KEY`
- **Connection Error**: Check if FastAPI backend is running on port 8000
- **Chart not generating**: Verify CSV format is correct (columns as headers)
- **Module not found**: Run `pip install -r requirements.txt` or reinstall dependencies

## 📝 License

This project is provided as-is for educational purposes.

uvicorn main:app --reload

streamlit run frontend.py