import os
from langchain_community.document_loaders import PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
from chromadb.config import Settings

# Folder containing your dataset
DATA_FOLDER = "../data"
CHROMA_DB_DIR = "../chroma_db"
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

def load_documents(folder_path):
    docs = []
    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if filename.lower().endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            docs.extend(loader.load())

        elif filename.lower().endswith(".txt"):
            loader = TextLoader(file_path, encoding="utf-8")
            docs.extend(loader.load())

        else:
            print(f"Skipping unsupported file: {filename}")

    print(f"✅ Loaded {len(docs)} documents/chunks from dataset.")
    # print(docs)
    return docs

def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,      # approx 350-450 words
        chunk_overlap=100,   # keeps context between chunks
        separators=["\n\n", "\n", ".", " ", ""]
    )
    chunks = splitter.split_documents(documents)
    print(f"✅ Split into {len(chunks)} text chunks.")
    # print(chunks)
    return chunks

def embed_and_store(chunks):
    # Initialize ChromaDB
    
    # Use the persistent client (local on-disk)
    client = chromadb.PersistentClient(path=CHROMA_DB_DIR)

    # Create collection
    if "infra_help" in [c.name for c in client.list_collections()]:
        collection = client.get_collection("infra_help")
    else:
        collection = client.create_collection("infra_help")

    embedder = SentenceTransformer(EMBED_MODEL)

    texts = [chunk.page_content for chunk in chunks]
    metadatas = [{"source": chunk.metadata.get("source", "unknown")} for chunk in chunks]
    ids = [f"doc_{i}" for i in range(len(texts))]

    print("⏳ Generating embeddings... please wait")
    embeddings = embedder.encode(texts, show_progress_bar=True).tolist()

    # print(embeddings)
    # print(embeddings[0])

    collection.add(
        documents=texts,
        embeddings=embeddings,
        metadatas=metadatas,
        ids=ids
    )
    print(f"✅ Stored {len(texts)} chunks into ChromaDB successfully.")

if __name__ == "__main__":
    docs = load_documents(DATA_FOLDER)
    chunks = chunk_documents(docs)
    embed_and_store(chunks)
    print("🎉 Ingestion completed — Vector DB ready!")