
# AI Customer Support Agent with RAG and Tool Calling

This project is a production-style prototype of an autonomous AI customer support agent.

The agent can:

* Mask sensitive customer data before processing
* Retrieve company policy information using RAG
* Search policy documents stored in a vector database
* Create support tickets using a tool call
* Expose the agent through a FastAPI `/chat` endpoint

## Architecture

User Request
→ PII Masking
→ Agent Decision
→ RAG Search or Ticket Tool
→ Response

## Tech Stack

* Python
* FastAPI
* ChromaDB
* SQLite
* Pydantic
* Uvicorn

## Main Features

### RAG Pipeline

Company policy documents are chunked and stored in ChromaDB for semantic search.

### Tool Calling

The agent can create support tickets and store them in SQLite.

### Security

Emails, phone numbers, and account-like numbers are masked before processing.

### API Layer

The project exposes a `/chat` endpoint using FastAPI.

## Example Requests

Refund question:

```json
{
  "message": "Can I get a refund?"
}
```

Complaint:

```json
{
  "message": "I have a complaint about delivery"
}
```

## How to Run

Install dependencies:

```bash
pip3 install -r requirements.txt
```

Ingest documents:

```bash
python3 -c "from app.rag import ingest_documents; ingest_documents()"
```

Run API:

```bash
python3 -m uvicorn app.main:app --reload
```

Open Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Interview Summary

This project demonstrates a basic autonomous agentic workflow using RAG, vector search, PII masking, tool calling, database persistence, and API deployment structure.
