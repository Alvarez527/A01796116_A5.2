# pylint: disable=invalid-name
"""Compute total sales cost from a product catalog and sales records."""

import json
import sys
import time


def load_json(file_path):
    """Load and return JSON data from a file."""
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Error: File not found: {file_path}")
        sys.exit(1)
    except json.JSONDecodeError as exc:
        print(f"Error: Invalid JSON in file {file_path}: {exc}")
        sys.exit(1)
    return data


def build_price_catalog(products):
    """Build a dictionary mapping product title to price."""
    catalog = {}
    for product in products:
        title = product.get("title")
        price = product.get("price")
        if title is None or price is None:
            print(f"Warning: Skipping product with missing data: {product}")
            continue
        try:
            catalog[title] = float(price)
        except (ValueError, TypeError):
            print(f"Warning: Invalid price for product '{title}': {price}")
    return catalog


def compute_sales(price_catalog, sales):
    """Compute total sales cost from sales records and a price catalog."""
    total = 0.0
    errors = []
    for record in sales:
        product = record.get("Product")
        quantity = record.get("Quantity")
        sale_id = record.get("SALE_ID", "N/A")

        if product is None or quantity is None:
            msg = (
                f"Error: Sale ID {sale_id} - "
                f"Missing product or quantity data."
            )
            print(msg)
            errors.append(msg)
            continue

        if product not in price_catalog:
            msg = (
                f"Error: Sale ID {sale_id} - "
                f"Product '{product}' not found in catalog."
            )
            print(msg)
            errors.append(msg)
            continue

        try:
            total += price_catalog[product] * float(quantity)
        except (ValueError, TypeError):
            msg = (
                f"Error: Sale ID {sale_id} - "
                f"Invalid quantity '{quantity}' for '{product}'."
            )
            print(msg)
            errors.append(msg)

    return total, errors


def main():
    """Main entry point: parse args, load data, compute, and output."""
    if len(sys.argv) != 3:
        print(
            "Usage: python computeSales.py "
            "priceCatalogue.json salesRecord.json"
        )
        sys.exit(1)

    catalog_path = sys.argv[1]
    sales_path = sys.argv[2]

    start_time = time.time()

    products = load_json(catalog_path)
    price_catalog = build_price_catalog(products)

    sales = load_json(sales_path)
    total, _ = compute_sales(price_catalog, sales)

    elapsed = time.time() - start_time

    total = round(total, 2)

    separator = "-" * 41
    results = (
        f"{separator}\n"
        f"Sales Results\n"
        f"{separator}\n"
        f"Total Sales: ${total:,.2f}\n"
        f"Time Elapsed: {elapsed:.4f}s\n"
        f"{separator}\n"
    )

    print(results)

    with open("SalesResults.txt", "a", encoding="utf-8") as file:
        file.write(results + "\n")


if __name__ == "__main__":
    main()
