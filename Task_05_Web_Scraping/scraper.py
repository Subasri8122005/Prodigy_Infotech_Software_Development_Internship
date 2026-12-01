
import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

BASE_URL = "https://books.toscrape.com/"
START_URL = urljoin(BASE_URL, "catalogue/page-1.html")

HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; ProductScraper/1.0)"
}


def parse_products(html, page_url):
    """Extract product details from one catalogue page."""

    soup = BeautifulSoup(html, "html.parser")
    products = []

    for item in soup.select("article.product_pod"):
        title_tag = item.select_one("h3 a")
        price_tag = item.select_one(".price_color")
        rating_tag = item.select_one("p.star-rating")

        if not title_tag or not price_tag or not rating_tag:
            continue

        product = {
            "name": title_tag.get("title", "").strip(),
            "price": price_tag.get_text(strip=True),
            "rating": next(
                (
                    class_name
                    for class_name in rating_tag.get("class", [])
                    if class_name in [
                        "One", "Two", "Three", "Four", "Five"
                    ]
                ),
                "Not Rated"
            ),
            "product_url": urljoin(
                page_url,
                title_tag.get("href", "")
            )
        }

        products.append(product)

    return products


def scrape_books(max_pages=None):
    """Scrape books from the website page by page."""

    all_products = []
    page_url = START_URL
    pages_scraped = 0

    session = requests.Session()
    session.headers.update(HEADERS)

    try:
        while page_url and (
            max_pages is None or pages_scraped < max_pages
        ):
            print(f"Scraping page {pages_scraped + 1}...")

            response = session.get(page_url, timeout=15)
            response.raise_for_status()
            response.encoding = response.apparent_encoding
            products = parse_products(response.text, page_url)
            all_products.extend(products)

            pages_scraped += 1

            soup = BeautifulSoup(response.text, "html.parser")
            next_link = soup.select_one("li.next a")

            if next_link:
                page_url = urljoin(
                    page_url,
                    next_link.get("href", "")
                )
            else:
                page_url = None

    except requests.RequestException as error:
        print(f"Website request failed: {error}")

    finally:
        session.close()

    return all_products
