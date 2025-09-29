import schedule
import time
from config.settings import UPDATE_INTERVAL

def update_kmowledge():
    print("🔄 Updating Knowlege base ......")
    try:
        from src.fetcher.fetch_data import fetch_latest_articles
        from src.processor.process import preprocess_documents
        from src.embeddings.embedder import generate_embeddings
        from src.database.vector_db import update_vectore_db
        
        docs = fetch_latest_articles()
        print(f"Fetched {len(docs)} documents")
    
        chunks = preprocess_documents(docs)
        print(f"Created {len(chunks)} chunks")

        vectors = generate_embeddings(chunks)
        print(f"generated {len(vectors)} embeddings")

        update_vectore_db(vectors)
        print("✅Knwledge Base Updated...")
    except Exception as e:
        print(f"Error updating knowledge base: {e}")
        import traceback
        traceback.print_exc()

def start_scheduler():
    update_kmowledge()
    schedule.every(UPDATE_INTERVAL).hours.do(update_kmowledge)
    while True:
        schedule.run_pending()
        time.sleep(60)

    