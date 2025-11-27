# app/app.py
import requests
import streamlit as st
import os
from pathlib import Path

# Config
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
API_URL = os.getenv("RAG_API_URL", "http://localhost:8000/query")  # optional: set if you deploy api separately

st.set_page_config(page_title="InfraHelp — RAG Assistant", layout="wide")

st.markdown("# InfraHelp — SCOM / SCCM RAG Assistant")
st.write("Ask questions about SCOM/SCCM and see evidence-backed answers. This demo uses a local RAG API.")

# Left: query panel
with st.sidebar:
    st.header("Query")
    user_question = st.text_area("Ask a question about SCOM / SCCM:", height=120)
    top_k = st.slider("Top-K retrieval chunks", min_value=1, max_value=6, value=3)
    use_api = st.checkbox("Call local FastAPI (recommended)", value=True)
    submit = st.button("Ask")

# Main layout
if submit:
    if not user_question.strip():
        st.warning("Please type a question.")
    else:
        with st.spinner("Fetching answer..."):
            if use_api:
                # call FastAPI endpoint /query that returns {answer, contexts}
                try:
                    resp = requests.post(API_URL, json={"query": user_question, "top_k": top_k}, timeout=60)
                    resp.raise_for_status()
                    data = resp.json()
                    answer = data.get("answer", "")
                    contexts = data.get("contexts", [])
                except Exception as e:
                    st.error(f"Error calling API: {e}")
                    answer = None
                    contexts = []
            else:
                # Fallback: call rag_pipeline locally by importing (quick dev mode)
                try:
                    import sys
                    sys.path.append(str(SRC_DIR))
                    from rag_pipeline import RAG_answer
                    answer = RAG_answer(user_question, top_k=top_k)
                    # note: RAG_answer prints retrieved chunks; we won't get structured contexts here
                    contexts = []
                except Exception as e:
                    st.error(f"Local pipeline error: {e}")
                    answer = None
                    contexts = []

        if answer:
            st.subheader("Answer")
            st.markdown(answer)

        if contexts:
            st.subheader("Retrieved Evidence")
            for i, c in enumerate(contexts):
                st.markdown(f"**Chunk {i+1} — score: {c.get('distance', 'N/A'):.4f}**")
                st.code(c.get("document", ""))
                meta = c.get("metadata", {})
                st.write(f"Source: {meta.get('source', {})}")