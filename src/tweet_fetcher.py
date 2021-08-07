"""
Day 037 - Twitter AI Trend Analyzer
src/tweet_fetcher.py

Tweepy client wrapper with rate limiting backoff and mock fallback options.
"""

import os
import time
import tweepy
from dotenv import load_dotenv

load_dotenv()

def get_tweepy_client() -> tweepy.Client:
    """Instantiates Tweepy Client v2."""
    bearer_token = os.getenv("TWITTER_BEARER_TOKEN")
    if not bearer_token:
        print("⚠️ Warning: TWITTER_BEARER_TOKEN missing. Running fetcher in mock mode.")
        return None
        
    try:
        return tweepy.Client(bearer_token=bearer_token, wait_on_rate_limit=True)
    except Exception as e:
        print(f"❌ Failed to initialize Twitter client: {e}")
        return None

def fetch_tweets(query: str, max_results: int = 20) -> list:
    """
    Searches recent tweets. Handles rate limits or falls back 
    to mock data if bearer token is unavailable.
    """
    client = get_tweepy_client()
    if not client:
        # Return mock datasets for demonstration
        return [
            {"text": "RT @user1: Loving the new iPhone camera! But the battery life seems identical.", "id": "1"},
            {"text": "RT @user2: I hate the battery drain on this update, unacceptable! @apple", "id": "2"},
            {"text": "Just check this link https://example.com/ad", "id": "3"},
            {"text": "Wow, Apple's CPU performance is through the roof this generation.", "id": "4"},
            {"text": "The price point is too high. 1200 dollars for a phone? No thanks.", "id": "5"},
        ]
        
    try:
        # Search recent tweets (last 7 days)
        # We fetch raw text field
        response = client.search_recent_tweets(query=query, max_results=max_results, tweet_fields=["text"])
        if response.data:
            return [{"text": tweet.text, "id": str(tweet.id)} for tweet in response.data]
        return []
    except tweepy.errors.TooManyRequests:
        print("⚠️ Rate limit reached. Backing off for 15 seconds...")
        time.sleep(15)
        return []
    except Exception as e:
        print(f"⚠️ Error fetching tweets: {e}")
        return []
