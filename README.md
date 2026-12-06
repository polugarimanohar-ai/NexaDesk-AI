# NexaDesk AI

Agentic IT Helpdesk Automation Platform using FastAPI, LangGraph, Groq, ChromaDB, PostgreSQL and Streamlit.

## Features
- Issue classification with an LLM
- RAG retrieval from internal IT support documents
- Guided troubleshooting
- Support ticket creation and status updates
- Human escalation flags for high-risk/high-priority cases
- Streamlit interface and FastAPI Swagger docs

## Requirements
- Python 3.11+
- Docker Desktop (for PostgreSQL)
- Groq API key

## Windows setup

1. Copy `.env.example` to `.env` and add your Groq API key.
2. Start PostgreSQL:

   ```powershell
   docker compose up -d db
   ```

3. Create and activate an environment from the project root:

   ```powershell
   py -3.11 -m venv .venv
   .venv\Scripts\Activate.ps1
   pip install -r backend\requirements.txt
   pip install -r frontend\requirements.txt
   ```

4. Index the sample IT knowledge-base documents:

   ```powershell
   $env:GROQ_API_KEY="your_key"
   python -m backend.app.rag.ingest
   ```

   If running from the project root, Python package imports for the backend are expected to work. If needed, run with `cd backend` then `python -m app.rag.ingest`.

5. Run the API in terminal 1:

   ```powershell
   uvicorn backend.app.main:app --reload
   ```

6. Run the Streamlit frontend in terminal 2, from the project root:

   ```powershell
   .venv\Scripts\Activate.ps1
   streamlit run frontend\app.py
   ```

7. Open:
   - Frontend: http://localhost:8501
   - API docs: http://localhost:8000/docs
   - Health: http://localhost:8000/health

## Local SQLite fallback
If you do not want Docker/PostgreSQL initially, change `DATABASE_URL` in `.env` to:

`sqlite:///./nexadesk.db`

## Notes
- First ChromaDB ingestion downloads the embedding model and may take a few minutes.
- The sample knowledge base is for demonstration. Add approved, organization-specific runbooks before real use.
- The escalation feature flags tickets; it does not send notifications or perform real incident response yet.
- Never put secrets in chat messages or commit `.env`.
- Before production, add authentication, authorization, rate limiting, audit logging, migrations, monitoring, secure secrets management, and human-reviewed incident workflows.
