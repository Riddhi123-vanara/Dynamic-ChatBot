import os
from dotenv import load_dotenv

load_dotenv()

NEWS_API_KEY = os.getenv("NEWS_API_KEY")
print(f"NEWSAPI_KEY: {'SET' if NEWS_API_KEY else 'Not SET'}")

if NEWS_API_KEY:
    import requests
    url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={NEWS_API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        print(f"Status Code: {response.status_code}")
        print(f"Response: {response.text[:200]}...")

    except Exception as e:
        print(f"Error: {e}")