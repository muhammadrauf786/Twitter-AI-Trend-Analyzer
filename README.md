# Twitter AI Trend Analyzer

Finds what people actually think — not just what is trending.

## What it does

- Fetches tweets based on a hashtag or keyword over a rolling 24-hour window
- Goes beyond simple frequency counting: an LLM determines the *underlying sentiment and core narratives* (e.g. "People are complaining about the new battery life, but praise the camera")
- Outputs a highly readable daily trend report

## Features

- **Twitter API ingestion:** Gathers recent tweets with `tweepy` (or an unofficial scraper such as `snscrape`/`twint` if API access is restricted)
- **Noise reduction:** Filters out retweets, links-only tweets, and suspected bot spam before analysis
- **Narrative extraction:** Identifies the top 3 dominant opinions or complaints in the dataset
- **Report generation:** Produces a daily `trend_report.md` with quoted examples of the most impactful tweets

## Tech Stack

- Python 3.9+
- `argparse` for the command-line interface
- `python-dotenv`, `openai`, `tweepy`, `pandas`

## Usage

1. Install dependencies: `pip install -r requirements.txt`
2. Add your OpenAI and Twitter API keys to a `.env` file
3. Run the analyzer with a hashtag or keyword — the daily trend report is generated for you

## License

MIT — see the LICENSE file.
