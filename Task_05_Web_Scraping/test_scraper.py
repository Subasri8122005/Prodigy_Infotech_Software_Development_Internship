
from scraper import parse_products
from exporter import export_to_csv
import csv


SAMPLE_HTML = """
<html>
<body>
    <article class="product_pod">
        <p class="star-rating Three"></p>
        <h3>
            <a href="book1.html" title="Python Programming Book">
                Python Programming Book
            </a>
        </h3>
        <p class="price_color">£25.99</p>
    </article>

    <article class="product_pod">
        <p class="star-rating Five"></p>
        <h3>
            <a href="book2.html" title="Web Development Guide">
                Web Development Guide
            </a>
        </h3>
        <p class="price_color">£35.50</p>
    </article>
</body>
</html>
"""


def test_parse_product_details():
    products = parse_products(
        SAMPLE_HTML,
        "https://books.toscrape.com/catalogue/page-1.html"
    )

    assert len(products) == 2
    assert products[0]["name"] == "Python Programming Book"
    assert products[0]["price"] == "£25.99"
    assert products[0]["rating"] == "Three"


def test_product_rating():
    products = parse_products(
        SAMPLE_HTML,
        "https://books.toscrape.com/catalogue/page-1.html"
    )

    assert products[1]["rating"] == "Five"


def test_product_url():
    products = parse_products(
        SAMPLE_HTML,
        "https://books.toscrape.com/catalogue/page-1.html"
    )

    assert products[0]["product_url"] == (
        "https://books.toscrape.com/catalogue/book1.html"
    )


def test_missing_product_fields():
    html = """
    <article class="product_pod">
        <h3><a href="book.html">Incomplete Book</a></h3>
    </article>
    """

    products = parse_products(
        html,
        "https://books.toscrape.com/catalogue/page-1.html"
    )

    assert products == []


def test_empty_html():
    products = parse_products(
        "<html><body></body></html>",
        "https://books.toscrape.com/"
    )

    assert products == []


def test_csv_export(tmp_path):
    products = parse_products(
        SAMPLE_HTML,
        "https://books.toscrape.com/catalogue/page-1.html"
    )

    output_file = tmp_path / "test_products.csv"

    result = export_to_csv(products, str(output_file))

    assert result is True
    assert output_file.exists()

    with open(output_file, newline="", encoding="utf-8-sig") as file:
        rows = list(csv.DictReader(file))

    assert len(rows) == 2
    assert rows[0]["name"] == "Python Programming Book"


def test_empty_csv_export(tmp_path):
    output_file = tmp_path / "empty.csv"

    result = export_to_csv([], str(output_file))

    assert result is False
    assert not output_file.exists()
