# SofaScore Data Scraper

This Python script uses Playwright to scrape the last 3 matches for RB Leipzig, last 3 for Union Berlin, and last 3 head-to-head matches between them from SofaScore.

## Setup

1. Install Python 3.7 or higher.

2. Install the required packages:
   ```
   pip install playwright
   ```

3. Install Playwright browsers:
   ```
   playwright install
   ```

## Run the Script

Run the script with:
```
python sofascore_scraper.py
```

The script will output the scraped match data to the console.

## Notes

- The script assumes the team URLs are correct as of the time of writing.
- Dates are not scraped for simplicity; they are marked as 'N/A'.
- Error handling is included for network issues or parsing errors.