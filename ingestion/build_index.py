import chromadb, json

client = chromadb.PersistentClient(path="./chroma_db")
collection = client.get_or_create_collection(name="medicine_docs")

with open("data/processed/chunks.json") as f:
    chunks = json.load(f)

collection.add(
    documents=[c["text"] for c in chunks],
    metadatas=[c["metadata"] for c in chunks],
    ids=[f"chunk_{i}" for i in range(len(chunks))]
)
print(f"Indexed {len(chunks)} chunks into ChromaDB (saved in ./chroma_db)")
