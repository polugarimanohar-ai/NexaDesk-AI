
# 🛠️ NexaDesk AI – Agentic IT Helpdesk Automation Platform

<p align="center">
  <strong>Intelligent IT Support Powered by Generative AI, RAG and Agentic AI</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11+-blue?logo=python" />
  <img src="https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi" />
  <img src="https://img.shields.io/badge/LangGraph-Agentic_AI-orange" />
  <img src="https://img.shields.io/badge/Groq-LLM-red" />
  <img src="https://img.shields.io/badge/ChromaDB-Vector_Database-purple" />
  <img src="https://img.shields.io/badge/Streamlit-Frontend-FF4B4B?logo=streamlit" />
</p>

---

## 📌 Project Overview

NexaDesk AI is an Agentic AI-powered IT Helpdesk Automation Platform designed to simplify IT support operations through intelligent issue classification, knowledge retrieval, automated troubleshooting and ticket management.

Users can describe their technical problems in natural language. The AI assistant analyzes the issue, retrieves relevant information from the IT knowledge base, generates troubleshooting instructions and creates support tickets.

The platform provides an interactive dashboard to monitor and manage IT support requests.

### 🎯 Project Objective

To demonstrate how Generative AI, Retrieval-Augmented Generation (RAG), LangGraph and backend automation can improve traditional IT support workflows.

---

## ✨ Key Features

- 🤖 AI-powered IT support chatbot
- 🧠 Intelligent IT issue classification
- 📚 RAG-based knowledge retrieval
- 🔍 Context-aware troubleshooting
- 🎫 Automated support ticket creation
- 📊 Interactive ticket management dashboard
- 🔄 Ticket status updates
- 🚨 High-priority issue escalation flags
- 🔐 Environment-based API key configuration
- ⚡ FastAPI backend integration

---

## 🏗️ System Architecture

```mermaid
flowchart TD
    A[Employee / User] --> B[Streamlit Frontend]
    B --> C[FastAPI Backend]
    C --> D[LangGraph Workflow]

    D --> E[Issue Classification]
    E --> F[Knowledge Retrieval]

    F --> G[ChromaDB]
    F --> H[Groq LLM]

    H --> I[AI Troubleshooting]
    I --> J[Ticket Management]

    J --> K[PostgreSQL]
    J --> L[Human Escalation Flag]

    K --> M[Ticket Dashboard]
```

### Technology Architecture

| Component | Technology | Purpose |
|---|---|---|
| Frontend | Streamlit | Interactive user interface |
| Backend | FastAPI | REST API services |
| AI Orchestration | LangGraph | Workflow orchestration |
| LLM | Groq | AI response generation |
| RAG Framework | LangChain | Knowledge retrieval integration |
| Vector Database | ChromaDB | Document embeddings and retrieval |
| Database | PostgreSQL | Ticket storage |
| Programming | Python | Application development |
| Containerization | Docker | Database environment |

---

## 🔄 AI Agent Workflow

NexaDesk AI follows an AI-assisted IT support workflow.

### 1. User Input
An employee submits a technical issue through the chatbot.

### 2. Issue Classification
The classification component identifies the issue category and priority.

### 3. Knowledge Retrieval
The RAG component searches the IT support knowledge base using ChromaDB.

### 4. AI Troubleshooting
Groq-powered LLM generates contextual troubleshooting instructions.

### 5. Ticket Creation
The ticket management component creates a support ticket and stores it in the database.

### 6. Ticket Management
Users can view support tickets and update their status through the dashboard.

### 7. Human Escalation
High-priority and potentially security-related issues are flagged for human review.

---

## 🖥️ Application Screenshots

### 💬 AI Support Assistant

The chatbot accepts IT-related questions and generates troubleshooting guidance.

![NexaDesk AI Support Assistant]<img width="1917" height="910" alt="Screenshot 2026-12-06 165027" src="https://github.com/user-attachments/assets/c060f130-bb08-4e6b-944a-67e1a4995149" />


### 🎫 Ticket Management Dashboard

The dashboard displays support tickets, issue categories, priorities and ticket statuses.

![NexaDesk AI Ticket Dashboard]<img width="1573" height="910" alt="Screenshot 2026-12-06 165043" src="https://github.com/user-attachments/assets/fd492065-9948-4462-b491-0e80c746df67" />


> Replace the two screenshot paths above with your actual screenshot paths in the repository. For example, you can create a `screenshots` folder and upload your application screenshots there.

---

## 🧰 Technology Stack

| Technology | Description |
|---|---|
| Python 3.11+ | Core programming language |
| Groq API | Large Language Model inference |
| LangGraph | Agent workflow orchestration |
| LangChain | LLM and RAG integration |
| FastAPI | Backend API framework |
| Streamlit | Frontend framework |
| ChromaDB | Vector database |
| PostgreSQL | Relational database |
| SQLAlchemy | Database ORM |
| Docker | Containerized database environment |

---

## 📁 Project Structure

```text
NexaDesk-AI/
│
├── backend/
│   ├── app/
│   │   ├── agents/
│   │   │   ├── classifier.py
│   │   │   ├── knowledge.py
│   │   │   ├── troubleshooter.py
│   │   │   ├── ticket_agent.py
│   │   │   ├── escalation.py
│   │   │   └── supervisor.py
│   │   │
│   │   ├── api/
│   │   │   ├── chat.py
│   │   │   └── tickets.py
│   │   │
│   │   ├── rag/
│   │   │   ├── ingest.py
│   │   │   └── retriever.py
│   │   │
│   │   ├── services/
│   │   │   └── ticket_service.py
│   │   │
│   │   ├── main.py
│   │   ├── config.py
│   │   ├── database.py
│   │   ├── models.py
│   │   └── schemas.py
│   │
│   ├── knowledge_base/
│   │   └── it_support_guide.txt
│   │
│   ├── requirements.txt
│   └── Dockerfile
│
├── frontend/
│   ├── app.py
│   └── requirements.txt
│
├── data/
│
├── .env.example
├── .gitignore
├── docker-compose.yml
└── README.md
```

---

## ⚙️ Installation and Setup

### Prerequisites

Install the following software:

- Python 3.11 or newer
- Visual Studio Code
- Git
- Docker Desktop
- Groq API Key

### Step 1: Clone the Repository

```bash
git clone https://github.com/polugarimanohar-ai/NexaDesk-AI.git

cd NexaDesk-AI
```

### Step 2: Create Virtual Environment

```powershell
py -3.11 -m venv .venv

.venv\Scripts\Activate.ps1
```

### Step 3: Install Dependencies

```powershell
python -m pip install --upgrade pip

pip install -r backend\requirements.txt

pip install -r frontend\requirements.txt
```

### Step 4: Configure Environment Variables

Create your environment file:

```powershell
Copy-Item .env.example .env
```

Add your Groq API key and database configuration to `.env`.

Example:

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=llama-3.3-70b-versatile

DATABASE_URL=postgresql+psycopg://nexadesk:nexadesk_dev_password@localhost:5432/nexadesk

CHROMA_DIR=./data/chroma
COLLECTION_NAME=it_support
```

Get your Groq API key:

https://console.groq.com/keys

**Security:** Never upload your actual `.env` file or API credentials to GitHub.

### Step 5: Start PostgreSQL

```powershell
docker compose up -d db
```

### Step 6: Index the Knowledge Base

```powershell
python -m backend.app.rag.ingest
```

The first execution may download the embedding model.

### Step 7: Start FastAPI Backend

Open Terminal 1:

```powershell
uvicorn backend.app.main:app --reload
```

### Step 8: Start Streamlit Frontend

Open Terminal 2:

```powershell
streamlit run frontend\app.py
```

---

## 🌐 Application URLs

| Service | URL |
|---|---|
| Streamlit Frontend | http://localhost:8501 |
| FastAPI Backend | http://localhost:8000 |
| Swagger API Documentation | http://localhost:8000/docs |
| API Health Check | http://localhost:8000/health |

---

## 🔌 API Endpoints

The application currently exposes the following main endpoints.

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Backend information |
| GET | `/health` | Health check |
| POST | `/api/chat` | Submit an IT support request |
| GET | `/api/tickets/` | Retrieve support tickets |
| PATCH | `/api/tickets/{ticket_id}` | Update ticket status and resolution |

### Example: Submit an IT Support Request

**POST**

```text
/api/chat
```

Request:

```json
{
  "message": "My laptop is connected to Wi-Fi but cannot access the internet.",
  "create_ticket": true
}
```

The response includes the AI-generated troubleshooting guidance, issue category, priority, ticket ID and escalation flag.

---

## 🧪 Testing Scenarios

The following IT support scenarios have been tested manually.

| IT Issue | Expected Category | Expected Priority |
|---|---|---|
| Wi-Fi connected but no internet | Network | Medium |
| Laptop overheating | Hardware | Medium |
| Company email not opening | Email | High |
| Server not responding | Server | Critical |
| Suspected ransomware infection | Security | Critical |
| Python installation error | Software | Medium |
| VPN disconnecting frequently | Network | High |

*Expected categories and priorities may depend on the classifier configuration and test input.*

---

## 🔐 Security Considerations

- Keep API keys and credentials in environment variables.
- Exclude `.env` from Git commits.
- Do not expose sensitive employee information.
- Use approved IT support documentation.
- Escalate suspected malware and ransomware incidents to qualified human responders.
- Do not request passwords, OTPs or API keys from employees.
- Add authentication and authorization before production deployment.

---

## 🚀 Future Enhancements

The following features are planned for future versions.

- [ ] Employee authentication
- [ ] Administrator dashboard
- [ ] Role-based access control
- [ ] IT engineer ticket assignment
- [ ] Advanced ticket tracking
- [ ] Ticket history and audit logs
- [ ] AI response source citations
- [ ] Email notifications
- [ ] Analytics and reporting
- [ ] Advanced multi-agent orchestration
- [ ] Production deployment
- [ ] Dockerized full application

---

## 🎥 Project Demonstration

A complete application walkthrough will be added here.

**Demo Video:** Coming Soon.

The demonstration will cover:

1. Submitting an IT issue.
2. AI issue classification.
3. RAG knowledge retrieval.
4. AI-generated troubleshooting.
5. Automated ticket creation.
6. Ticket status management.

---

## 👨‍💻 Developer

**Polugari Manohar**

AI/ML Engineer | Generative AI | Agentic AI | Python

**GitHub:**  
https://github.com/polugarimanohar-ai

**LinkedIn:**  
https://www.linkedin.com/in/polugari-manohar-2995a328b

**Portfolio:**  
Add your portfolio website URL here.

---

## ⭐ Acknowledgements

NexaDesk AI was developed as a hands-on AI engineering project to explore Generative AI, Agentic AI, Retrieval-Augmented Generation, LLM integration, backend development and IT support automation.

If you find this project useful, please consider giving this repository a ⭐ star.

---

<p align="center">
  <strong>🛠️ NexaDesk AI</strong>
  <br>
  Smarter IT Support Through Agentic AI.
</p>
