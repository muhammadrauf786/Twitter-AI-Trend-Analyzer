# Twitter AI Trend Analyzer: Tweet Narratives Sketch, Honest Limits

A small Python sketch that searches recent tweets for a keyword with tweepy, strips handles and links, drops text under ten characters, and asks a language model for sentiment, top three narratives and takeaways in a Markdown report.

Write-up with honest limits: https://muhammadrauf.com/twitter-ai-trend-analyzer-tweet-narratives/

## Honest scope

- Credit: handles stripped before analysis, client rate limit waiting enabled, missing model key and provider failure exit with an error.
- No token, iPhone opinions for every topic. Missing bearer token or client failure returns five hardcoded iPhone tweets for any keyword, verified on an unrelated keyword with count ignored, and the saved report carries no mock marker. Unofficial scrapers in the plan are not in the code.
- Thirty tweets wearing a trend costume. No 24 hour window sent, captured request verified, query verbatim with no retweet exclusion or language filter, count unchecked with 5,000 sent verbatim verified, text field only so no author, date, metrics or language, no pagination.
- The filter cleans text, not noise. Retweet prefix stripped and tweet kept, duplicates kept twice verified, link heavy spam survived verified, short genuine text dropped, missing and null text crash verified. No bot detection.
- Narratives nobody counts. No sentiment distribution or cluster sizes, quoted impactful tweets promised but never requested, keyword system prompt injection and tweet injection verified in captured prompt, empty reply returned verified, 800 token truncation unchecked.
- One run, no memory. No scheduler, history, comparison or alerts, report has no query, date, sample size or mock metadata, silent overwrite, output folder not created, rate limit and error and empty all flatten to no tweets, pandas in requirements never imported, licence was empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Twitter-AI-Trend-Analyzer.git
cd Twitter-AI-Trend-Analyzer
pip install -r requirements.txt
# Create a .env file with TWITTER_BEARER_TOKEN and OPENAI_API_KEY, then:
python -m src.trend_analyzer "iPhone" --count 30 --output trend_report.md
```

## Testing

Checked 28 December 2026. All five Python files compile. Behaviour verified by direct execution with stubbed dependencies, covering mock fallback on an unrelated keyword, captured search arguments, rate limit single sleep without retry, retweet duplicates and link heavy spam surviving, short text dropped, missing and null text crashes, keyword and tweet injection, empty reply, missing key exit. Existing test suite not run, pytest, tweepy, model library and dotenv not installed. No live Twitter search or model call made.

## Build order

1. Label sample mode in the report or exit honestly without a token.
2. Real time window, retweet exclusion, deduplication, pagination, stated sample size.
3. Fetch author, date, language and metrics, record provenance.
4. Count sentiment and narrative share, compare with a stored previous run.
5. Fence tweet text, keep keyword out of system prompt, validate reply and truncation.
6. Report metadata, output folders created, no silent overwrite, distinct error states.
7. Test mock mode, rate limits, duplicates, injection and empty replies.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep sample provenance, counting and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
