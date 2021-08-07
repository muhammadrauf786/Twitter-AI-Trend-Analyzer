import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from spam_filter import clean_tweet_text, filter_tweets

def test_clean_tweet_text():
    raw_tweet = "RT @elonmusk: Tesla stock is doing great! Check https://tesla.com"
    cleaned = clean_tweet_text(raw_tweet)
    
    assert "RT @" not in cleaned
    assert "@elonmusk" not in cleaned
    assert "https://" not in cleaned
    assert cleaned == "Tesla stock is doing great! Check"

def test_filter_tweets():
    tweets = [
        {"text": "https://short.url", "id": "1"}, # spam/link only
        {"text": "Regular tweet about standard things.", "id": "2"}
    ]
    
    filtered = filter_tweets(tweets)
    assert len(filtered) == 1
    assert filtered[0] == "Regular tweet about standard things."
