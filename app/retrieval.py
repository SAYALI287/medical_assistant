import chromadb

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_collection(name="medicine_docs")

def retrieve_context(query: str, top_k: int = 4):
    results = collection.query(query_texts=[query], n_results=top_k)
    return [
        {"text": doc, "metadata": meta}
        for doc, meta in zip(results["documents"][0], results["metadatas"][0])
    ]
