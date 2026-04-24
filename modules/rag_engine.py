import os
os.environ["HF_HOME"] = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".hf_cache"))

from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

import streamlit as st

@st.cache_resource
def load_model():
    return SentenceTransformer("all-MiniLM-L6-v2")

model = load_model()


def split_text(text, chunk_size=500):
    chunks = []
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])
    return chunks

def build_index(chunks):
    if model is None:
        return None, chunks
    vectors = model.encode(chunks)
    dim = len(vectors[0])

    index = faiss.IndexFlatL2(dim)
    index.add(np.array(vectors).astype("float32"))

    return index, chunks

def search_chunks(index, chunks, query, k=3):
    if model is None or index is None:
        return "Model not loaded. Cannot search."
    q = model.encode([query]).astype("float32")
    D, I = index.search(q, k)

    results = []
    for idx in I[0]:
        results.append(chunks[idx])

    return "\n".join(results)