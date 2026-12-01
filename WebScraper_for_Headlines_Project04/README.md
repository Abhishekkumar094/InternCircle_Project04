Web Scraper: Quotes to Scrape
A beginner-friendly Python project that fetches public quote pages and extracts quote text, author names, and tags using requests and BeautifulSoup.
Source chosen
- Website: https://quotes.toscrape.com/
- Why this source: It is a public practice website created for learning web scraping. The project only reads publicly visible quote text, author names, and tags. It does not access accounts, logins, or personal data.
- Responsible use: This script requests at most the first 20 records and waits one second between page requests. It uses a request timeout and handles HTTP/request errors. Always review a website's terms and robots.txt before scraping other sites.
Requirements
- Python 3.9 or newer
- Internet connection
Setup in VS Code
1. Open this folder in VS Code.
2. Open the VS Code terminal.
3. (Optional but recommended) Create and activate a virtual environment:
   Windows:
   python -m venv .venv
   .venv\Scripts\activate
   macOS/Linux:
   python3 -m venv .venv
   source .venv/bin/activate
4. Install the dependencies:
   pip install -r requirements.txt
5. Run the scraper:
   python scraper.py
6. Open quotes.json. The script writes up to 20 extracted records there.
Output format
Each record has this structure:
{
    "quote": "Quote text appears here",
    "author": "Author name",
    "tags": ["tag-one", "tag-two"]
}
The included quotes.json starts as an empty JSON array. Run scraper.py to populate it with live results.
How it works
1. requests.get() downloads the public page.
2. raise_for_status() detects unsuccessful HTTP responses.
3. BeautifulSoup(..., "html.parser") parses the HTML.
4. CSS selectors find quote containers, text, author, tags, and the next-page link.
5. Missing elements are checked before extracting text.
6. json.dump() saves clean, readable JSON.
Troubleshooting
- If you see a request error, check your internet connection and try again later.
- If zero records are found, the website's HTML/selectors may have changed. Review the page in browser Developer Tools and update the SELECTORS dictionary in scraper.py.
- Do not increase request frequency unnecessarily.
Files to submit
- scraper.py — project source code
- README.md — setup, explanation, and source justification
- requirements.txt — required Python packages
- quotes.json — generated output after running the script