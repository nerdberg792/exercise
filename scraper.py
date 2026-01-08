import requests
from bs4 import BeautifulSoup
import  time 

BASE_URL = "https://quotes.toscrape.com"

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}
RATE_LIMIT_SECONDS = 2


def fetch_page(url):
    response = requests.get(url , headers = HEADERS)
    if not response.ok:
        raise Exception(f"Failed to fetch {url}: {response.status_code}")
    return response.text 

def parse_quotes(html):
    soup = BeautifulSoup(html, "html.parser")
    quotes = []
    quote_blocks = soup.find_all("div" , class_ = "quote")
    for block in quote_blocks:
        text = block.find("span" , class_ = "text").text.strip()
        author = block.find("small" , class_ = "author").text.strip()
        quotes.append({"text": text, "author": author})
    return quotes

def scrape_all_pages():
    page = 1 
    all_quotes = [] 
    while True:
        url = f"{BASE_URL}/page/{page}"
        html = fetch_page(url)
        quotes = parse_quotes(html)
        if not quotes:
            break 
        all_quotes.extend(quotes)
        page += 1
        print(f"quotes scraped from page {page}: {all_quotes}")
        time.sleep(RATE_LIMIT_SECONDS)
    return all_quotes

if __name__ == "__main__":
    quotes = scrape_all_pages()

    print("\nCollected Quotes:\n")
    for q in quotes[:5]:
        print(f"- {q['quote']} — {q['author']}")

    print(f"\nTotal quotes scraped: {len(quotes)}")