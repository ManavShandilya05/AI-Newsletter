# services/news_service.py
import requests
from datetime import datetime, timedelta
from utils.config import NEWS_API_KEY

def fetch_ai_news(days=3, max_results=10):
    """
    Fetch AI/GenAI/AgenticAI news specifically related to software engineering and SDLC advancements.
    """
    end_date = datetime.utcnow()
    start_date = end_date - timedelta(days=days)

    # More domain-specific queries
    search_queries = [
        "(AI OR artificial intelligence) AND (software development OR SDLC OR DevOps OR coding OR automation OR programming OR testing)",
        "(generative AI) AND (software engineering OR app development OR code generation OR productivity OR design)",
        "(agentic AI OR autonomous agent) AND (workflow OR software development OR automation OR business process)"
    ]

    articles = []
    seen_titles = set()

    for query in search_queries:
        url = (
            f"https://newsapi.org/v2/everything?"
            f"q={query}"
            f"&from={start_date.strftime('%Y-%m-%d')}"
            f"&to={end_date.strftime('%Y-%m-%d')}"
            f"&language=en"
            f"&sortBy=publishedAt"
            f"&pageSize={max_results}"
            f"&apiKey={NEWS_API_KEY}"
        )

        response = requests.get(url)
        if response.status_code != 200:
            print("⚠️ News API error:", response.text)
            continue

        data = response.json()
        for article in data.get("articles", []):
            title = article["title"]
            if title not in seen_titles:  # simple deduplication
                seen_titles.add(title)
                articles.append({
                    "title": title,
                    "description": article.get("description"),
                    "url": article["url"],
                    "publishedAt": article["publishedAt"]
                })

    # Sort by date descending
    articles.sort(key=lambda x: x["publishedAt"], reverse=True)

    # Limit final results
    return articles[:max_results]
