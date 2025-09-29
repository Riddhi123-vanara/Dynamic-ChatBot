import numpy as np 
from openai import OpenAI
from src.database.vector_db import load_vector_store
from config.settings import OPENAI_API_KEY, EMBED_MODEL

def query_chatbot(question):
    cleint = OpenAI(api_key=OPENAI_API_KEY)
    
    index, metadata = load_vector_store()

    q_emb = cleint.embeddings.create(input=question, model=EMBED_MODEL).data[0].embedding
    q_emb = np.array([q_emb]).astype("float32")

    k = 5
    distances, ids = index.search(q_emb, k)
    context = "\n".join([metadata[i] for i in ids[0]])
     
    prompt = f"use the context to answer:\n{context}\n\nQuestion: question"
    response = cleint.chat.completions.create(
        model="gpt-40-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
