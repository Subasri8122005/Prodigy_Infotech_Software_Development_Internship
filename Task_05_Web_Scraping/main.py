
from scraper import scrape_books
from exporter import export_to_csv


def main():
    print("\n" + "=" * 55)
    print("          E-COMMERCE WEB SCRAPER")
    print("              PRODIGY INFOTECH")
    print("=" * 55)

    print("\nWebsite: Books to Scrape")
    print("Available data: Book name, price, rating and URL")

    print("\nSelect scraping option:")
    print("1. Scrape first 5 pages")
    print("2. Scrape all available pages")
    print("3. Exit")

    choice = input("\nEnter your choice (1-3): ").strip()

    if choice == "1":
        max_pages = 5

    elif choice == "2":
        max_pages = None

    elif choice == "3":
        print("\nThank you for using Web Scraper!")
        return

    else:
        print("\nInvalid choice. Please select 1, 2 or 3.")
        return

    print("\nStarting web scraping...")

    products = scrape_books(max_pages=max_pages)

    if not products:
        print("\nNo products were scraped.")
        print("Please check your internet connection or try again.")
        return

    print("\n" + "=" * 55)
    print("             SCRAPING COMPLETED")
    print("=" * 55)

    print(f"\nTotal products collected: {len(products)}")

    print("\nPRODUCT DETAILS (First 10)")
    print("-" * 55)

    for index, product in enumerate(products[:10], start=1):
        print(f"\nProduct {index}")
        print(f"Name   : {product['name']}")
        print(f"Price  : {product['price']}")
        print(f"Rating : {product['rating']}")
        print(f"URL    : {product['product_url']}")

    print("\n" + "-" * 55)

    export_choice = input(
        "\nDo you want to export data to CSV? (y/n): "
    ).strip().lower()

    if export_choice == "y":
        export_to_csv(products)
    else:
        print("\nCSV export skipped.")

    print("\nThank you for using Web Scraper!")


if __name__ == "__main__":
    main()
