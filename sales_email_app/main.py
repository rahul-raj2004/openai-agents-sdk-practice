from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from dotenv import load_dotenv
from agents import Agent, Runner, trace
import asyncio
import os

load_dotenv(override=True)

# ── FastAPI app ────────────────────────────────────────────────────────────────

app = FastAPI(title="ComplAI Sales Email Generator")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Agent definitions ──────────────────────────────────────────────────────────

instructions1 = "You are a sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance \
and preparing for audits, powered by AI. \
You write professional, serious cold emails."

instructions2 = "You are a humorous, engaging sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance \
and preparing for audits, powered by AI. \
You write witty, engaging cold emails that are likely to get a response."

instructions3 = "You are a busy sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance \
and preparing for audits, powered by AI. \
You write concise, to the point cold emails."

sales_agent1 = Agent(
    name="Professional Sales Agent",
    instructions=instructions1,
    model="gpt-4o-mini"
)

sales_agent2 = Agent(
    name="Engaging Sales Agent",
    instructions=instructions2,
    model="gpt-4o-mini"
)

sales_agent3 = Agent(
    name="Busy Sales Agent",
    instructions=instructions3,
    model="gpt-4o-mini"
)

sales_picker = Agent(
    name="Sales Picker",
    instructions="You pick the best cold sales email from the given options. \
Imagine you are a customer and pick the one you are most likely to respond to. \
Do not give an explanation; reply with the selected email only.",
    model="gpt-4o-mini"
)

# ── Request and Response models ────────────────────────────────────────────────

class EmailRequest(BaseModel):
    prospect_name: str
    company: str
    role: str

class EmailResponse(BaseModel):
    draft1: str
    draft2: str
    draft3: str
    best_email: str

# ── Routes ─────────────────────────────────────────────────────────────────────

@app.get("/")
async def root():
    return FileResponse("frontend/index.html")

@app.post("/generate", response_model=EmailResponse)
async def generate_email(request: EmailRequest):
    message = f"Write a cold sales email addressed to {request.prospect_name}, \
who is the {request.role} at {request.company}."

    with trace("Generate sales emails"):
        results = await asyncio.gather(
            Runner.run(sales_agent1, message),
            Runner.run(sales_agent2, message),
            Runner.run(sales_agent3, message),
        )

    draft1 = results[0].final_output
    draft2 = results[1].final_output
    draft3 = results[2].final_output

    emails = f"Cold sales emails:\n\nEmail 1:\n{draft1}\
\n\nEmail 2:\n{draft2}\n\nEmail 3:\n{draft3}"

    best_result = await Runner.run(sales_picker, emails)

    return EmailResponse(
        draft1=draft1,
        draft2=draft2,
        draft3=draft3,
        best_email=best_result.final_output
    )

# ── Serve frontend ─────────────────────────────────────────────────────────────

app.mount("/static", StaticFiles(directory="frontend"), name="static")

# ── Run ────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run("main:app", host="0.0.0.0", port=port)