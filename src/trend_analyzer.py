"""
Day 037 - Twitter AI Trend Analyzer
src/trend_analyzer.py

Leverages OpenAI to find core narratives and generate trend reports.
CLI entry point.
"""

import os
import sys
import argparse
from pathlib import Path
import openai
from dotenv import load_dotenv

from .tweet_fetcher import fetch_tweets
from .spam_filter import filter_tweets

load_dotenv()

def generate_trend_report(tweets: list, keyword: str) -> str:
    """Sends cleaned tweets to OpenAI to summarize key trends/opinions."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    tweets_block = "\n".join(f"- {t}" for t in tweets)
    
    system_prompt = (
        f"You are a Social Listening Analyst. Analyze these tweets about: '{keyword}'.\n"
        "Identify the top 3 dominant opinions, narratives, or complaints.\n"
        "Format the response as a clean Markdown report with sections:\n"
        "## Overall Sentiment\n"
        "## Top 3 Narratives (include brief summaries for each)\n"
        "## Key Takeaways"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": tweets_block}
            ],
            temperature=0.3,
            max_tokens=800
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ OpenAI Analysis failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Twitter AI Trend Analyzer")
    parser.add_argument("keyword", help="Keyword or Hashtag to search (e.g. iPhone)")
    parser.add_argument("--count", "-c", type=int, default=30, help="Max tweets to fetch (default: 30)")
    parser.add_argument("--output", "-o", type=Path, default=Path("trend_report.md"), help="Path to write trend report.")
    
    args = parser.parse_args()
    
    print(f"🕷️ Fetching tweets for '{args.keyword}'...")
    raw_tweets = fetch_tweets(args.keyword, args.count)
    
    if not raw_tweets:
        print("❌ No tweets fetched.")
        sys.exit(1)
        
    print(f"🧹 Filtering and cleaning {len(raw_tweets)} tweets...")
    cleaned = filter_tweets(raw_tweets)
    
    if not cleaned:
        print("❌ All fetched tweets were filtered out as noise/spam.")
        sys.exit(1)
        
    print(f"🧠 Analyzing trends over {len(cleaned)} cleaned tweets...")
    report = generate_trend_report(cleaned, args.keyword)
    
    args.output.write_text(report, encoding="utf-8")
    
    print("\n" + "="*50)
    print("📈 AI TREND REPORT")
    print("="*50)
    print(report)
    print("="*50)
    print(f"\n🎉 Trend report saved to: {args.output}")

if __name__ == "__main__":
    main()
