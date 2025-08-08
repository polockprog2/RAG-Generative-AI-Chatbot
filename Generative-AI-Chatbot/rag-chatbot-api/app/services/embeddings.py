# Embedding generation logic using HuggingFace sentence-transformers
from sentence_transformers import SentenceTransformer

# Load the model once at module level for efficiency
_embedder = SentenceTransformer('all-MiniLM-L6-v2')

def generate_embeddings(texts):
    """
    Accepts a list of texts and returns a list of embeddings using HuggingFace sentence-transformers.
    Adds debug output for troubleshooting.
    
    """
    print(f"[DEBUG] Generating embeddings for {len(texts)} texts using HuggingFace model...")
    try:
        embeddings = _embedder.encode(texts, convert_to_numpy=True).tolist()
        print(f"[DEBUG] Embeddings generated. Shape: {len(embeddings)} x {len(embeddings[0]) if embeddings else 0}")
        return embeddings
    except Exception as e:
        print(f"[ERROR] Failed to generate embeddings: {e}")
        raise
