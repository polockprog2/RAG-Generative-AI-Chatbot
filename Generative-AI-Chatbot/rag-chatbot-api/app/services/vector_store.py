# FAISS handling logic

import faiss
import numpy as np

# In-memory FAISS index and metadata store
faiss_index = None
metadata_store = []

def store_embeddings(embeddings, ids=None, chunk_texts=None, collection_name="rag_collection"):
    global faiss_index, metadata_store
    embeddings = np.array(embeddings).astype("float32")
    if faiss_index is None:
        faiss_index = faiss.IndexFlatL2(embeddings.shape[1])
    faiss_index.add(embeddings)
    # Store metadata for each embedding
    if chunk_texts is not None:
        metadata_store.extend(chunk_texts)
    else:
        metadata_store.extend([""] * len(embeddings))
    print(f"[DEBUG] Stored {len(embeddings)} embeddings in FAISS index.")

def query_similar_embeddings(query_embedding, top_k=3, collection_name="rag_collection"):
    global faiss_index, metadata_store
    if faiss_index is None or faiss_index.ntotal == 0:
        return {"documents": [[]], "ids": [[]]}
    query_embedding = np.array(query_embedding).astype("float32").reshape(1, -1)
    D, I = faiss_index.search(query_embedding, top_k)
    chunk_texts = [metadata_store[i] for i in I[0]]
    ids = [str(i) for i in I[0]]
    return {"documents": [chunk_texts], "ids": [ids]}

# Optional: Save/load FAISS index to/from disk for persistence
def save_faiss_index(path="faiss.index"):
    global faiss_index
    if faiss_index is not None:
        faiss.write_index(faiss_index, path)
        print(f"[DEBUG] FAISS index saved to {path}")

def load_faiss_index(path="faiss.index"):
    global faiss_index
    faiss_index = faiss.read_index(path)
    print(f"[DEBUG] FAISS index loaded from {path}")


