import chromadb
import os

CHROMA_HOST = os.getenv("CHROMA_HOST", "localhost")
CHROMA_PORT = int(os.getenv("CHROMA_PORT", "8000"))

def get_chroma_client():
    return chromadb.HttpClient(host=CHROMA_HOST, port=CHROMA_PORT)

def add_to_vector_store(collection_name: str, documents: list, ids: list, metadatas: list = None):
    client = get_chroma_client()
    collection = client.get_or_create_collection(name=collection_name)
    collection.add(
        documents=documents,
        ids=ids,
        metadatas=metadatas
    )

def query_vector_store(collection_name: str, query_text: str, n_results: int = 5):
    client = get_chroma_client()
    collection = client.get_or_create_collection(name=collection_name)
    return collection.query(
        query_texts=[query_text],
        n_results=n_results
    )
