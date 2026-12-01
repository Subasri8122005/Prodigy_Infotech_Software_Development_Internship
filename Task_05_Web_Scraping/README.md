# E-Commerce Web Scraper

**Prodigy Infotech – Software Development Internship**

## Project Overview

This project is a Python-based web scraping application that extracts book information from the Books to Scrape demo e-commerce website.

It collects product names, prices, ratings, and product URLs and exports the extracted information into a CSV file.

## Features

- Scrapes product information from an e-commerce website
- Extracts book names, prices, ratings, and URLs
- Supports scraping the first 5 pages or all available pages
- Uses pagination to navigate multiple pages
- Handles website request errors
- Exports collected data into CSV format
- Displays scraped product information in the terminal
- Includes automated tests using Pytest

## Website Used

Books to Scrape

https://books.toscrape.com/

This is a demo website designed for web scraping practice.

## Technologies Used

- Python
- Requests
- BeautifulSoup4
- CSV
- Pytest

## Project Structure

```text
Task_05_Web_Scraping/
│
├── main.py
├── scraper.py
├── exporter.py
├── test_scraper.py
├── requirements.txt
├── products.csv
└── README.md
```

## Installation

Install the required dependencies:

```bash
py -m pip install -r requirements.txt
```

## How to Run

Execute the following command:

```bash
py main.py
```

Choose one of the available options:

1. Scrape first 5 pages
2. Scrape all available pages
3. Exit

The application extracts product details and asks whether to export the data to CSV.

## CSV Output

The generated `products.csv` file contains:

| Column | Description |
|---|---|
| name | Book name |
| price | Book price |
| rating | Book star rating |
| product_url | Product webpage URL |

## Testing

Run automated tests using:

```bash
py -m pytest -v
```

The project includes tests for product extraction, ratings, URLs, missing information, empty HTML, and CSV export.

## Sample Execution

Successfully scraped 100 products from the first 5 pages and exported them into `products.csv`.

## Author

**Subasri S**

Software Development Intern – Prodigy Infotech