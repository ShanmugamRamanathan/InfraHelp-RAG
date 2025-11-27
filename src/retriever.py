import chromadb
from pathlib import Path
from chromadb.config import Settings
from sentence_transformers import SentenceTransformer

# Paths
BASE_DIR = Path(__file__).resolve().parent.parent
CHROMA_DB_DIR = str(BASE_DIR / "chroma_db")
COLLECTION_NAME = "infra_help"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Initialize Chroma client
client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

# Load the collection
collection = client.get_collection(COLLECTION_NAME)

# Load embedder
embedder = SentenceTransformer(EMBED_MODEL)

def retrieve(query, top_k=3):
    """
    Takes a user query, embeds it, 
    performs similarity search in Chroma,
    and returns top-k chunks.
    """
    query_emb = embedder.encode([query]).tolist()

    # print(query_emb)

    results = collection.query(
        query_embeddings=query_emb,
        n_results=top_k,
        include=["documents", "metadatas", "distances"]
    )

    # print(results['metadatas'][0])
    # print(results['documents'][0])

    return results

if __name__ == "__main__":
    # Quick test
    q = "The SCOM agent is not reachable"
    print("🔍 Query:", q)
    res = retrieve(q, top_k=3)
    print("\n🧩 Retrieved Chunks:")
    for i in range(3):
        print(f"\nChunk {i+1}:")
        print(res['documents'][0][i])
        print("Score:", res['distances'][0][i])