from typing import List
from product import Product

PRODUCT_FILE = "products.txt"


def add_product(product: Product) -> None:
    with open(PRODUCT_FILE, "a", encoding="utf-8") as product_file:
        product_file.write(product.to_record())


def view_products() -> None:
    try:
        with open(PRODUCT_FILE, "r", encoding="utf-8") as product_file:
            products = [line.strip() for line in product_file if line.strip()]

        if not products:
            print("No products found.")
            return

        print("\nProduct List:")
        for product_line in products:
            product_data = product_line.split(",")
            if len(product_data) >= 4:
                print(
                    f"ID: {product_data[0]}, Name: {product_data[1]}, Price: {product_data[2]}, Quantity: {product_data[3]}"
                )
            else:
                print(product_line)
    except FileNotFoundError:
        print("No inventory file found. Add a product first.")
