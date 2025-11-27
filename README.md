📘 InfraHelp-RAG — AI-Powered SCOM/SCCM Assistant
🚀 End-to-End Retrieval-Augmented Generation System

Built with:

ChromaDB

Sentence Transformers

HuggingFace Mistral

FastAPI

Streamlit

Python

🧠 Project Overview

InfraHelp-RAG is an AI assistant designed to answer SCOM/SCCM troubleshooting questions using a Retrieval-Augmented Generation (RAG) pipeline.

This system:

Loads and chunks infra documentation

Creates embeddings with MiniLM

Stores them in Chroma vector DB

Performs semantic search

Sends context + question to a HuggingFace LLM

Generates grounded, evidence-backed answers

Provides a clean Streamlit chatbot UI

This is a production-ready RAG template for enterprise use cases.

🏗 Architecture
                  ┌─────────────────────────┐
                  │      User Query         │
                  └─────────────┬───────────┘
                                │
                                ▼
                    ┌──────────────────────┐
                    │     Retriever        │
                    │ (ChromaDB + MiniLM)  │
                    └─────────┬────────────┘
                              │ Retrieved Chunks
                              ▼
                 ┌────────────────────────────┐
                 │         LLM (Mistral)      │
                 │   Uses context + question  │
                 └─────────────┬──────────────┘
                               ▼
                ┌──────────────────────────────┐
                │  Final Answer + Citations    │
                └──────────────────────────────┘

⚙ How to Run Locally
1) Clone Repo
git clone https://github.com/<your-username>/InfraHelp-RAG.git
cd InfraHelp-RAG

2) Create Virtual Env
python -m venv venv
venv\Scripts\activate

3) Install Dependencies
pip install -r requirements.txt

4) Add HuggingFace Token

Create .env:

HF_API_KEY=your_token_here

5) Ingest Data
python src/ingest.py

6) Run API
uvicorn src.api:app --reload --port 8000

7) Run UI
streamlit run app/app.py

⭐ Features

✔ Chunk-based document ingestion

✔ Chroma vector storage

✔ Semantic search

✔ HuggingFace Mistral inference

✔ RAG prompt engineering

✔ FastAPI backend

✔ Streamlit chatbot UI

✔ Metadata-based evidence tracking

✔ Clean architecture

📌 Example Queries

“Why does SCCM show error 0x87D00324?”

“How to fix SCOM heartbeat failure?”

“Agent unreachable — what should I check?”

👨‍💻 Author

Shanmugam Ramanathan
SCOM/SCCM Engineer → transitioning into AI Engineering.
Passionate about building practical AI automation tools.