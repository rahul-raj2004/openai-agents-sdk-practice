 ComplAI - Automated Sales Email Generator

An AI-powered multi-agent system that generates, evaluates, and delivers 
personalized cold sales emails using the OpenAI Agents SDK.

##  Live Demo

https://openai-agents-sdk-practice-production.up.railway.app

---

## What It Does

- Enter a prospect's name, company, and job title
- Three specialized AI sales agents run **simultaneously**, each writing 
  a cold email in a different style (professional, engaging, concise)
- A fourth **Sales Picker agent** reads all three drafts and selects the best one
- The winning email and all three drafts are displayed side by side in the UI

---

## Agent Architecture
User Input (Prospect Name, Company, Role)

↓

┌─────────────────────────────────────────────┐

│         Parallel Execution                   │

│                                             │

│  ┌─────────────┐  ┌─────────────┐  ┌─────────────┐  │

│  │Professional │  │  Engaging   │  │   Concise   │  │

│  │Sales Agent  │  │ Sales Agent │  │ Sales Agent │  │

│  └─────────────┘  └─────────────┘  └─────────────┘  │

└─────────────────────────────────────────────┘

↓

Sales Picker Agent

(selects the best email)

↓

Final Output

(displayed in browser)

---

## Tech Stack

| Layer | Technology |
|---|---|
| AI Framework | OpenAI Agents SDK |
| Backend | FastAPI (Python) |
| Parallel Execution | asyncio |
| Frontend | HTML / CSS / Vanilla JS |
| Deployment | Railway |

---

## Key Concepts Demonstrated

- Multi-agent systems with specialized agents for different tasks
- Parallel agent execution using `asyncio.gather()`
- Converting agents into tools using `.as_tool()`
- Agent handoffs — passing control between agents
- Streaming responses with `Runner.run_streamed()`
- Building a REST API backend with FastAPI
- Deploying a Python web app to the cloud

---

## Project Structure
openai-agents-sdk-practice/

│

├── sales_email_app/

│   ├── main.py                  # FastAPI backend + agent pipeline

│   ├── requirements.txt         # Python dependencies

│   ├── Procfile                 # Railway deployment config

│   └── frontend/

│       └── index.html           # Frontend UI

│

├── lab1_basic_agent.py          # Lab 1: Basic agent setup

├── lab2_sales_agents.py         # Lab 2: Full multi-agent pipeline

└── README.md

---

## Run Locally

**1. Clone the repository**

```bash
git clone https://github.com/rahul-raj2004/openai-agents-sdk-practice.git
cd openai-agents-sdk-practice
```

**2. Create and activate a virtual environment**

```bash
conda create -n agents-sdk python=3.11
conda activate agents-sdk
pip install -r sales_email_app/requirements.txt
```

**3. Set up your API key**

Create a `.env` file inside `sales_email_app/`:
OPENAI_API_KEY=your_openai_api_key_here

**4. Start the server**

```bash
cd sales_email_app
uvicorn main:app --reload
```

**5. Open in your browser**
http://localhost:8000

---


## About

Built as part of learning the OpenAI Agents SDK — demonstrating 
multi-agent orchestration, parallel execution, tools, and handoffs 
through a real-world sales automation use case.

