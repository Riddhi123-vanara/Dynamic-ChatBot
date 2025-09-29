import faiss
import numpy as np
import pickle
import os 
from config.settings import DB_PATH, META_PATH

DB_PATH = "data/vector_store.faiss"

def load_vector_store():
    if os.path.exists(DB_PATH) and os.path.exists(META_PATH):
        index = faiss.read_index(DB_PATH)
        with open(META_PATH, "rb") as f:
            metadata = pickle.load(f)

    else:
        index = faiss.IndexFlat(1536)
        metadata = []
    return index, metadata

def save_vector_store(index, metadata):
    faiss.write_index(index, DB_PATH)
    with open(META_PATH, "wb") as f:
        pickle.dump(metadata, f)

def update_vectore_db(vectores):
    index, metadata = load_vector_store()
    embeddings = np.array([v[1] for v in vectores]).astype("float32")
    index.add(embeddings)
    metadata.extend([v[0] for v in vectores])
    save_vector_store(index, metadata)