import pytz
from datetime import datetime
from dotenv import load_dotenv

from services.news_service import fetch_ai_news
from services.summarizer import summarize_with_openai
from services.email_service import send_email

load_dotenv()


def compose_newsletter(news_articles):
    """Combine all news into a single prompt for batch summarization."""
    if not news_articles:
        return "No AI news found in the past few days."

    combined_content = "\n\n".join(
        [f"📰 {n['title']}\n{n['description'] or ''}" for n in news_articles]
    )

    prompt = (
        "Summarize the following recent AI, Generative AI, and Agentic AI news items "
        "that are SPECIFICALLY relevant to software development, SDLC process, and automation. "
        "Ignore generic company or market news. Focus on technological tools, research, "
        "and productivity improvements. Format it as a professional newsletter "
        "with bullet points (max 250 words):\n\n"
        f"{combined_content}"
    )

    summary = summarize_with_openai(prompt)
    return f"🧠 **AI Weekly Brief — {datetime.utcnow().strftime('%d %b %Y')}**\n\n{summary}"


def main():
    print("🚀 Running AI Newsletter Job...")

    # Fetch recent AI-related news
    news_articles = fetch_ai_news(days=3, max_results=10)
    newsletter = compose_newsletter(news_articles)

    # Send email
    send_email("📰 AI Weekly Brief", newsletter)
    print("✅ Newsletter sent successfully!")


if __name__ == "__main__":
    main()
