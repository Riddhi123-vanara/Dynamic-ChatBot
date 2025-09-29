from openai import OpenAI
from config.settings import OPENAI_API_KEY, EMBED_MODEL

def generate_embeddings(chucks):
    client = OpenAI(api_key=OPENAI_API_KEY)
    vectors = []
    for text in chucks:
        try:
            emb = client.embeddings.create(input=text, model=EMBED_MODEL).data[0].embedding
            vectors.append((text, emb))
        except Exception as e:
            print(f"Error generating embedding for text: {e}")
            continue
    return vectors