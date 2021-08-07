# Product Requirements Document (PRD)

**Project Title:** Day 037 - Twitter AI Trend Analyzer
**Category:** Python - Autonomous AI Web Scrapers & Agents
**Target Audience:** Social Media Managers, Marketers, Journalists.

## 1. Executive Summary & Objective
The "Twitter AI Trend Analyzer" fetches tweets based on a specific hashtag or keyword over a rolling 24-hour window. It bypasses simple frequency counting and uses an LLM to determine the *underlying sentiment and core narratives* (e.g., "People are complaining about the new battery life, but praise the camera"). It outputs a highly readable trend report.

## 2. Core Features & Capabilities
- **Twitter API Ingestion:** Uses `tweepy` (or an unofficial scraper like `snscrape`/`twint` if API access is restricted) to gather recent tweets.
- **Noise Reduction:** Filters out retweets, links-only tweets, and suspected bot spam before sending data to the AI.
- **Narrative Extraction:** Asks the LLM to identify the top 3 dominant opinions or complaints within the dataset.
- **Report Generation:** Generates a daily `trend_report.md` with quoted examples of the most impactful tweets.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Data Pipeline (Fetch -> Filter -> Analyze -> Report).
- **Argument Parsing:** `argparse`.
- **Dependencies:** `python-dotenv`, `openai`, `tweepy`, `pandas`.

### 3.1 Required Directory Structure
```text
Day_037_Twitter_AI_Trend_Analyzer/
├── Day_037_Twitter_AI_Trend_Analyzer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── tweet_fetcher.py
│   ├── spam_filter.py
│   └── trend_analyzer.py
└── tests/
    ├── __init__.py
    └── test_filtering.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Marketing Automation" style. Focuses on actionable insights. Includes API key setup instructions.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Twitter Trend Analyzer`.
  - **Commit 2:** Message: `Add tweepy wrapper and basic spam filtering`.
  - **Commit 3:** Message: `Implement OpenAI narrative extraction and reporting`.

## 5. Security & Edge Cases
- **API Rate Limits:** Twitter's API has strict rate limits. The script must gracefully handle `429 Too Many Requests` by sleeping and backing off exponentially.
- **Data Privacy:** Strip out user handles (`@username`) from the text before sending the bulk data to the LLM to preserve privacy and reduce token usage.
