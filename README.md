# 📄 Intelligent Document QA System

An intelligent document question-answering system built with Streamlit and LangChain that allows users to upload PDF documents and ask questions about their content using natural language processing.

## 🚀 Features

- **PDF Document Upload**: Support for multiple PDF file uploads
- **Document Processing**: Automatic text extraction and chunking from PDF documents
- **Intelligent QA**: Ask natural language questions about your documents
- **Interactive UI**: Clean and intuitive Streamlit web interface
- **Modern Architecture**: Built with LangChain for robust document processing

## 📋 Prerequisites

- Python 3.9 or higher
- `uv` package manager (recommended) or `pip`

## 🛠️ Installation

### Using UV (Recommended)

0. **Install `uv` if not installed**:
   ```bash
   # On macOS
   curl -LsSf https://astral.sh/uv/install.sh | sh
   
   # Or using Homebrew
   brew install uv
   
   # On Windows (PowerShell)
   powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
   
   # Or using pip
   pip install uv
   ```

1. **Clone the repository**:
   ```bash
   git clone "https://github.com/KyryloYefremov/Intelligent-Docs-QA-System"
   cd Intelligent-Docs-QA-System
   ```

2. **Create and activate a virtual environment**:
   ```bash
   uv venv
   source .venv/bin/activate  # On macOS/Linux
   # or .venv\Scripts\activate on Windows
   ```

3. **Install dependencies**:
   ```bash
   uv sync
   ```

## 🏃‍♂️ Running the Application

1. **Make sure your virtual environment is activated**:
   ```bash
   source .venv/bin/activate  # On macOS/Linux
   # or .venv\Scripts\activate on Windows
   ```

2. **Run the Streamlit application**:
   ```bash
   streamlit run app/main.py
   ```

3. **Open your browser** and navigate to the URL shown in the terminal (typically `http://localhost:8501`)

## 📝 Usage

1. **Upload Documents**: Use the file uploader to select one or more PDF files
2. **Ask Questions**: Type your question in the text input field
3. **Get Answers**: The system will process your documents and provide intelligent answers based on the content

## 🏗️ Project Structure

```
Intelligent-Docs-QA-System/
├── app/
│   ├── __init__.py
│   └── main.py              # Main Streamlit application
├── api/
│   ├── __init__.py
│   ├── document_loader.py   # PDF loading and text splitting
│   ├── vector_store.py      # Vector store management (future)
│   └── qa_engine.py         # Question-answering engine (future)
├── pyproject.toml           # Project configuration and dependencies
├── README.md
└── .venv/                   # Virtual environment (created after installation)
```