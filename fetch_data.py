import requests
from config.settings import NEWS_API_KEY

def fetch_latest_articles():
    """
    Fetch latest news articles from News API
    Replace with your own API or data source if needed
    """
    
    url = f"https://newsapi.org/v2/top-headline?country=us&apiKey={NEWS_API_KEY}"

    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        articles = data.get("articles", [])

        print(f"Debug: Received{len(articles)} articles")
        return [a['title'] + " - " + (a.get("description") or "")for a in articles]
    
    except requests.exceptions.RequestException as e:
        print(f"News API request failed: {e}")
        return[]
    
    except ValueError as e:
        print(f"Json decode error: {e}")
        print(f"Debug: Responce content : {response.text[:200]}...")
        return []
    
    except Exception as e:
        print(f"Unexpected error: {e}")
        return []
      