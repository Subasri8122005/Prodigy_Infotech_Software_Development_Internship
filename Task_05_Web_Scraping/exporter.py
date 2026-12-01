
import csv


def export_to_csv(products, filename="products.csv"):
    """Export scraped product details into a CSV file."""

    if not products:
        print("No product data available to export.")
        return False

    fieldnames = [
        "name",
        "price",
        "rating",
        "product_url"
    ]

    try:
        with open(
            filename,
            mode="w",
            newline="",
            encoding="utf-8-sig"
        ) as csv_file:

            writer = csv.DictWriter(
                csv_file,
                fieldnames=fieldnames
            )

            writer.writeheader()
            writer.writerows(products)

        print(f"\nData exported successfully to {filename}")
        print(f"Total products exported: {len(products)}")

        return True

    except (OSError, csv.Error) as error:
        print(f"CSV export failed: {error}")
        return False
