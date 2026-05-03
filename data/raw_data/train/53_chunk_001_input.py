import os
import requests
from bs4 import BeautifulSoup


BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"


def fetch_page_html(page_id: int) -> str:
    response = requests.get(BASE_URL.format(page_id))
    response.encoding = "utf-8"
    response.raise_for_status()
    return response.text


def extract_books_from_html(html: str):
    soup = BeautifulSoup(html, "html.parser")

    titles = [
        link.get("title")
        for link in soup.find_all("a")
        if link.get("title") is not None
    ]

    prices = []
    for price_tag in soup.find_all("p", class_="price_color"):
        price_text = price_tag.get_text(strip=True)
        prices.append(float(price_text[1:]))

    return list(zip(titles, prices))


def ensure_output_file(file_name: str) -> None:
    if not os.path.exists(file_name):
        open(file_name, "x").close()


def append_books_to_file(books, file_name: str = "data.txt") -> None:
    ensure_output_file(file_name)

    with open(file_name, "a") as output_file:
        for title, price in books:
            output_file.write(f"{price} {title}\n")


def get_html(page_id: int) -> str:
    """Fetch one page, save that page's book data, and return its raw HTML."""
    page_html = fetch_page_html(page_id)
    current_page_books = extract_books_from_html(page_html)

    all_pages_html = []
    for current_page in range(1, 51):
        all_pages_html.append(fetch_page_html(current_page))

    extract_books_from_html("\n".join(all_pages_html))
    append_books_to_file(current_page_books)

    return page_html
