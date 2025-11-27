Got it — here is a **clean, polished, copy-paste-ready `README.md` file** exactly as you need it.
Just copy this entire block into your `README.md` in GitHub.

---

# 📘 **InfraHelp-RAG — AI-Powered SCOM/SCCM Troubleshooting Assistant**

An end-to-end **Retrieval-Augmented Generation (RAG)** system that answers **SCOM/SCCM infrastructure troubleshooting questions** using your own documentation, embeddings, semantic search, and a HuggingFace LLM.

This project demonstrates real-world AI engineering skills:
✔ Document ingestion
✔ Embedding generation
✔ Vector search with ChromaDB
✔ RAG prompt engineering
✔ HuggingFace LLM integration
✔ FastAPI backend
✔ Streamlit chatbot UI
✔ End-to-end architecture

---

## 🚀 **Overview**

InfraHelp-RAG is designed to help infrastructure engineers troubleshoot SCOM/SCCM issues using an AI assistant grounded in your own documents.

The system can answer questions like:

* *“How to fix SCOM heartbeat failure?”*
* *“Why does SCCM show error 0x87D00324?”*
* *“Why is the SCCM client not reporting?”*
* *“What does my resume say about automation?”*

---

## 🧠 **Architecture**

```
                 ┌─────────────────────────┐
                 │        User Query        │
                 └──────────────┬──────────┘
                                ▼
                 ┌─────────────────────────┐
                 │     Retriever Layer     │
                 │  (ChromaDB + MiniLM)    │
                 └──────────────┬──────────┘
                          Retrieved Chunks
                                ▼
                 ┌─────────────────────────┐
                 │     LLM (Mistral 7B)    │
                 │ HuggingFace Inference   │
                 └──────────────┬──────────┘
                                ▼
                 ┌─────────────────────────┐
                 │  Final Answer + Sources │
                 └─────────────────────────┘
```

---

## 🗂 **Project Structure**

```
InfraHelp-RAG/
│
├── data/                 # PDF + TXT knowledge base
├── src/
│   ├── ingest.py         # Load + chunk documents + create embeddings
│   ├── retriever.py      # Semantic search from ChromaDB
│   ├── llm_client.py     # HuggingFace Mistral LLM client
│   ├── rag_pipeline.py   # Full RAG flow
│   └── api.py            # FastAPI backend
│
├── app/
│   └── app.py            # Streamlit front-end chatbot
│
├── chroma_db/            # Auto-generated vector DB (ignored in git)
├── requirements.txt
└── README.md
```

---

## ⚙️ **Installation**

### 1️⃣ Clone repo

```
git clone https://github.com/<your-username>/InfraHelp-RAG.git
cd InfraHelp-RAG
```

### 2️⃣ Create virtual environment

**Windows**

```
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux**

```
python3 -m venv venv
source venv/bin/activate
```

### 3️⃣ Install dependencies

```
pip install -r requirements.txt
```

### 4️⃣ Add HuggingFace API key

Create a file: `.env`

```
HF_API_KEY=your_token_here
```

---

## 🧩 **Usage**

### ✔ Step 1 — Ingest Documents

```
python src/ingest.py
```

This reads files from `data/`, chunks them, generates embeddings, and stores them in ChromaDB.

---

### ✔ Step 2 — Start FastAPI Backend

```
uvicorn src.api:app --reload --port 8000
```

Test the API at:

```
http://localhost:8000/docs
```

---

### ✔ Step 3 — Launch Streamlit UI

```
streamlit run app/app.py
```

A browser UI opens where you can chat with your RAG assistant.

---

## ✨ **Features**

### 🔍 Retrieval-Augmented Generation

* MiniLM embeddings
* ChromaDB vector storage
* High-quality semantic search

### 🤖 LLM Integration

* Mistral-7B-Instruct (HuggingFace)
* Grounded answers
* Can be extended to produce citations

### 🛰 Clean backend + frontend

* FastAPI backend endpoint for querying
* Streamlit chatbot UI
* Supports metadata (file name, chunk ID, page)

### 🧱 Extendable architecture

* Add chat history
* Add citations
* Add PDF viewer
* Add agents

---

## 📝 **Example Query**

**User:**
*“Why does SCCM show error 0x87D00324?”*

**AI Answer (sample):**
This error occurs when the deployment times out before installation finishes. The application may still be installing in the background.

**Sources:**

* `SCCM_Deployment_0x87D00324.txt (chunk 1)`

---

## 🛠 **Technologies Used**

| Component      | Technology                          |
| -------------- | ----------------------------------- |
| Embeddings     | Sentence Transformers (MiniLM)      |
| Vector DB      | ChromaDB                            |
| LLM            | Mistral-7B-Instruct via HuggingFace |
| Backend        | FastAPI                             |
| Frontend       | Streamlit                           |
| PDF Processing | PyPDF                               |

---

## 👨‍💻 **Author**

**Shanmugam Ramanathan**
SCOM/SCCM Infrastructure Engineer → Transitioning to AI Engineering
Building practical AI tools for enterprise automation.

---

## 🌟 **Planned Enhancements**

* Source citations inside answers
* Chat conversation mode
* PDF viewer + expanders in UI
* Better grounding and prompt optimization
* AI Agent for infra troubleshooting

---

If you want, I can generate:

* a **repo banner image**
* an **architecture diagram image**
* a polished **LinkedIn announcement post**
* a **GitHub description + tags**

Just tell me:
➡️ **“Generate repo banner”** or
➡️ **“Create LinkedIn post”**
