"""
Day 037 - Twitter AI Trend Analyzer
src/spam_filter.py

Performs noise reduction, link-only filtering, and strips usernames to protect user privacy.
"""

import re
from typing import List, Dict

def clean_tweet_text(text: str) -> str:
    """Strips RT prefix, links, and user handles (@name)."""
    # Remove RT prefix
    text = re.sub(r"^RT\s+@\w+:\s*", "", text)
    
    # Remove user handles (@name)
    text = re.sub(r"@\w+", "", text)
    
    # Remove URLs
    text = re.sub(r"https?://\S+", "", text)
    
    # Normalize whitespaces
    return re.sub(r"\s+", " ", text).strip()

def filter_tweets(tweets: List[Dict]) -> List[str]:
    """Filters out retweets, link-only tweets, or very short spam."""
    cleaned_tweets = []
    
    for tweet in tweets:
        text = tweet["text"]
        
        # Link-only check
        # If it's mostly a link, ignore
        cleaned = clean_tweet_text(text)
        if len(cleaned) < 10:
            continue
            
        cleaned_tweets.append(cleaned)
        
    return cleaned_tweets
