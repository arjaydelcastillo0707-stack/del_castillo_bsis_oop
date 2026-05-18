from product import Product
from inventory_manager import add_product, view_products


def search_apd():
    apd_id = input("Enter Product ID: ")

    try:
        with open("products.txt", "r", encoding="utf-8") as apd_file:
            for apd_line in apd_file:
                apd_data = apd_line.strip().split(",")
                if apd_data and apd_data[0] == apd_id:
                    print(
                        f"Product Found: ID: {apd_data[0]}, Name: {apd_data[1]}, Price: {apd_data[2]}, Quantity: {apd_data[3]}"
                    )
                    return

            print("Product not found")
    except FileNotFoundError:
        print("Inventory file not found")


def main():
    while True:
        print("\nINVENTORY MANAGEMENT SYSTEM")
        print("1. Add Product")
        print("2. View Products")
        print("3. Search Product")
        print("4. Exit")

        apd_choice = input("Enter choice: ")

        if apd_choice == "1":
            try:
                apd_product_id = input("Enter Product ID: ")
                apd_name = input("Enter Product Name: ")
                apd_price = float(input("Enter Price: "))
                apd_quantity = int(input("Enter Quantity: "))

                apd_product = Product(
                    apd_product_id,
                    apd_name,
                    apd_price,
                    apd_quantity
                )
                add_product(apd_product)
                print("Product added successfully")
            except ValueError:
                print("Invalid input")
        elif apd_choice == "2":
            view_products()
        elif apd_choice == "3":
            search_apd()
        elif apd_choice == "4":
            print("Program Ended")
            break
        else:
            print("Invalid option")


if __name__ == "__main__":
    main()