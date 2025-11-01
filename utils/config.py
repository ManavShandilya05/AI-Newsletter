import os
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")
EMAIL_SENDER = os.getenv("SENDER_EMAIL")  
EMAIL_PASSWORD = os.getenv("GMAIL_APP_PASSWORD")  
EMAIL_RECEIVER = os.getenv("RECEIVER_EMAIL")
