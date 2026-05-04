# LangChain Structured Data Extraction API

A production-style structured data extraction API built with LangChain, OpenAI, Pydantic schemas, FastAPI, pytest, Docker, and secure environment handling.

This project demonstrates how to convert messy unstructured business text into validated structured JSON records that can be used by CRMs, ticketing systems, dashboards, compliance pipelines, and automation workflows.

## Author

Built by Jason Alan James  
GitHub: https://github.com/JasonAlanJames  
Portfolio: https://jasonajames.com  
LinkedIn: https://linkedin.com/in/jasonalanjames

## Portfolio Skill Demonstrated

Structured data extraction with LangChain.

This project shows how to use LangChain structured outputs with Pydantic schemas to transform unstructured business messages into reliable, typed, machine-usable data.

This skill is valuable because real enterprise AI systems often need to extract structured records from messy inputs such as:

- support tickets
- customer messages
- sales notes
- incident reports
- intake forms
- compliance notes
- operational updates

## Features

- LangChain structured output architecture
- OpenAI chat model integration
- Pydantic schema validation
- Business source classification
- Priority classification
- Sentiment classification
- Risk-level classification
- Sensitive-data detection helper
- Action-item extraction
- Deterministic fallback mode when no API key is configured
- FastAPI backend
- CLI interface
- pytest coverage
- Dockerized deployment
- LangSmith-ready configuration
- Secure `.env` handling

## Architecture

```text
Unstructured Business Text
   ↓
LangChain Chat Model
   ↓
Structured Output Schema
   ↓
Pydantic Validation
   ↓
Extracted Business Record
   ↓
API / CLI / Downstream Systems
```

## Tech Stack

- Python
- LangChain
- LangChain OpenAI
- OpenAI
- Pydantic
- Pydantic Settings
- FastAPI
- Uvicorn
- pytest
- Docker
- LangSmith-ready tracing

## Project Structure

```text
langchain-structured-data-extraction-api/
├── app/
│   ├── __init__.py
│   ├── cli.py
│   ├── config.py
│   ├── extractor.py
│   ├── main.py
│   └── schemas.py
├── data/
│   └── sample_inputs.json
├── evals/
│   └── extraction_eval_dataset.json
├── tests/
│   ├── test_config.py
│   ├── test_extractor_rules.py
│   ├── test_schemas.py
│   └── test_security.py
├── .env.example
├── .gitignore
├── Dockerfile
├── docker-compose.yml
├── LICENSE
├── pytest.ini
├── README.md
└── requirements.txt
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/JasonAlanJames/langchain-structured-data-extraction-api.git
cd langchain-structured-data-extraction-api
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Create a local environment file

Windows PowerShell:

```powershell
Copy-Item .env.example .env
```

macOS/Linux:

```bash
cp .env.example .env
```

Add your real API key to `.env`:

```env
OPENAI_API_KEY=your_real_key_here
```

Do not commit `.env`.

## Run Tests

```bash
pytest
```

Expected result:

```text
12 passed
```

## Run the CLI

```bash
python -m app.cli
```

Example input:

```text
Customer Acme Corp reported that their production login system is failing for all users. Sarah from support needs to escalate this to engineering today. The customer is frustrated and says this is blocking their launch.
```

Example output:

```json
{
  "source_type": "incident_report",
  "summary": "Customer Acme Corp reported that their production login system is failing for all users...",
  "customer_name": "Acme Corp",
  "category": "business_intake",
  "priority": "critical",
  "sentiment": "negative",
  "risk_level": "high",
  "contains_sensitive_data": false,
  "action_items": [
    {
      "owner": "engineering team",
      "task": "Review the request and complete the next appropriate follow-up action.",
      "due_date": "today"
    }
  ],
  "recommended_next_step": "Route the structured record to the appropriate business workflow for review."
}
```

## Run the API

```bash
uvicorn app.main:app --reload
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Extract Structured Data Through the API

POST to:

```text
/extract
```

Example request:

```json
{
  "text": "Customer Acme Corp reported that their production login system is failing for all users. Sarah from support needs to escalate this to engineering today. The customer is frustrated and says this is blocking their launch."
}
```

Expected response:

```json
{
  "extracted_record": {
    "source_type": "incident_report",
    "summary": "Customer Acme Corp reported that their production login system is failing for all users...",
    "customer_name": "Acme Corp",
    "category": "business_intake",
    "priority": "critical",
    "sentiment": "negative",
    "risk_level": "high",
    "contains_sensitive_data": false,
    "action_items": [
      {
        "owner": "engineering team",
        "task": "Review the request and complete the next appropriate follow-up action.",
        "due_date": "today"
      }
    ],
    "recommended_next_step": "Route the structured record to the appropriate business workflow for review."
  }
}
```

## Docker Usage

```bash
docker compose up --build
```

Then open:

```text
http://127.0.0.1:8000/docs
```

## Security Notes

This repository intentionally excludes:

- API keys
- `.env`
- virtual environments
- logs
- credentials
- private customer data
- production secrets

Use `.env.example` to show required variables without exposing secrets.

## Files That Should Never Be Committed

```text
.env
.venv/
logs/
.pytest_cache/
__pycache__/
secrets/
*.pem
*.key
credentials.json
token.json
```

## LangSmith Tracing

To enable LangSmith tracing, set:

```env
LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_key_here
LANGSMITH_PROJECT=langchain-structured-data-extraction-api
```

## Evaluation Dataset

A starter evaluation dataset is included in:

```text
evals/extraction_eval_dataset.json
```

It defines example inputs, expected extracted customer names, expected priorities, expected risk levels, sentiment expectations, and sensitive-data expectations.

## Resume Bullet

Structured Data Extraction API | LangChain, OpenAI, Pydantic, FastAPI, Docker

Built a production-style LangChain structured extraction API that transforms unstructured business text into validated Pydantic records with source classification, priority detection, risk scoring, sentiment classification, sensitive-data detection, CLI support, FastAPI endpoints, pytest coverage, Docker deployment, and secure environment handling.

## License

Copyright (c) 2026 Jason Alan James. All rights reserved.

This repository is provided for portfolio and demonstration purposes only. No permission is granted to copy, modify, distribute, sublicense, sell, deploy, or use this code in commercial or production systems without prior written permission from the author.