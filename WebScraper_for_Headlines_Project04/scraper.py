import json
import time
from pathlib import Path

import requests
from bs4 import BeautifulSoup
from requests.exceptions import RequestException

# Keep website URLs and CSS selectors here so they are easy to update.
BASE_URL = "https://quotes.toscrape.com"
START_URL = f"{BASE_URL}/"
SELECTORS = {
    "quote": "div.quote",
    "text": "span.text",
    "author": "small.author",
    "tags": "div.tags a.tag",
    "next_page": "li.next a",
}

OUTPUT_FILE = Path(__file__).with_name("quotes.json")
MAX_RECORDS = 20
REQUEST_DELAY_SECONDS = 1
HEADERS = {
    "User-Agent": "LearningWebScraper/1.0 (educational project)"
}


def fetch_page(url):
    """Download one page and return its HTML, or None if the request fails."""
    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15,
        )
        response.raise_for_status()
        return response.text
    except RequestException as error:
        print(f"Request failed for {url}: {error}")
        return None


def extract_quotes(html):
    """Extract quote text, author, and tags from one page of HTML."""
    soup = BeautifulSoup(html, "html.parser")
    records = []

    for quote_element in soup.select(SELECTORS["quote"]):
        text_element = quote_element.select_one(SELECTORS["text"])
        author_element = quote_element.select_one(SELECTORS["author"])

        # Check selectors before calling get_text().
        if text_element is None or author_element is None:
            continue

        tag_elements = quote_element.select(SELECTORS["tags"])
        records.append({
            "quote": text_element.get_text(strip=True),
            "author": author_element.get_text(strip=True),
            "tags": [tag.get_text(strip=True) for tag in tag_elements],
        })

    next_element = soup.select_one(SELECTORS["next_page"])
    next_url = None

    if next_element is not None and next_element.get("href"):
        next_url = requests.compat.urljoin(BASE_URL, next_element["href"])

    return records, next_url


def save_json(records):
    """Save extracted records as readable UTF-8 JSON."""
    with OUTPUT_FILE.open("w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=4)


def main():
    all_quotes = []
    current_url = START_URL

    while current_url and len(all_quotes) < MAX_RECORDS:
        print(f"Fetching: {current_url}")
        html = fetch_page(current_url)

        if html is None:
            break

        page_quotes, next_url = extract_quotes(html)
        if not page_quotes:
            print("No quotes found. The page structure may have changed.")
            break

        remaining = MAX_RECORDS - len(all_quotes)
        all_quotes.extend(page_quotes[:remaining])
        current_url = next_url if len(all_quotes) < MAX_RECORDS else None

        if current_url:
            time.sleep(REQUEST_DELAY_SECONDS)

    save_json(all_quotes)
    print(f"\nSaved {len(all_quotes)} quotes to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
