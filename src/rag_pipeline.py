from .retriever import retrieve
from .llm_client import generate_answer

def RAG_answer(query, top_k=3):
    """
    Full Retrieval-Augmented Generation pipeline:
    1. Retrieve relevant chunks
    2. Send to LLM with final prompt
    3. Return grounded answer
    """
    print(f"\n🔍 User Query: {query}\n")

    # Step 1: Retrieve relevant chunks
    results = retrieve(query, top_k=top_k)

    # print(results)

    documents = results["documents"][0]
    distances = results["distances"][0]

    print("📥 Retrieved Chunks:")
    for i, doc in enumerate(documents):
        print(f"\nChunk {i+1} (score={distances[i]:.4f}):\n{doc}")

    # Step 2: Send chunks + question to LLM
    response = generate_answer(documents, query)

    print("\n🤖 Final LLM Answer:\n")
    return response

if __name__ == "__main__":
    # Test queries
    questions = [
        "Why does SCCM give error 0x87D00324?",
        "How to fix SCOM heartbeat failure?",
        "What does my resume say about automation experience?"
    ]

    for q in questions:
        answer = RAG_answer(q)
        print(answer)
        print("\n" + "="*80)