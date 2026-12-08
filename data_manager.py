
import csv
from datetime import datetime


# ==========================================
# 1. READ PRODUCT INFORMATION
# ==========================================

def load_products():

    data = []

    with open("products.csv", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        data = list(reader)

    # Convert price and quantity into integers
    def convert_int(record):
        record["price"] = int(record["price"])
        record["quantity"] = int(record["quantity"])
        return record

    data = list(map(convert_int, data))

    return data


# ==========================================
# 2. DISPLAY AVAILABLE PRODUCTS
# ==========================================

def display_products():

    data = load_products()

    filtered_data = list(
        filter(lambda x: x["quantity"] > 0, data)
    )

    result = []

    for number, product in enumerate(filtered_data, start=1):

        item_record = {
            "number": number,
            "id": product["id"],
            "name": product["name"],
            "category": product["category"],
            "price": product["price"],
            "quantity": product["quantity"]
        }

        result.append(item_record)

    print("\n========== GROCERY PRODUCT LIST ==========")

    for item in result:
        print(
            f"{item['number']}. "
            f"{item['id']} | "
            f"{item['name']} | "
            f"{item['category']} | "
            f"Price: {item['price']} MMK | "
            f"Stock: {item['quantity']}"
        )

    return result


# ==========================================
# 3. SAVE UPDATED PRODUCT STOCK
# ==========================================

def save_products(data):

    with open("products.csv", "w", newline="", encoding="utf-8") as target:

        fieldnames = ["id", "name", "category", "price", "quantity"]

        writer = csv.DictWriter(target, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(data)


# ==========================================
# 4. SAVE SALES RECORDS
# ==========================================

def save_sales(cart):

    sale_id = datetime.now().strftime("%Y%m%d%H%M%S")
    sale_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    total = sum(
        item["price"] * item["quantity"] for item in cart
    )

    fieldnames = [
        "sale_id",
        "date",
        "product_id",
        "product_name",
        "quantity",
        "unit_price",
        "subtotal",
        "total"
    ]

    with open("sales.csv", "a", newline="", encoding="utf-8") as target:

        writer = csv.DictWriter(target, fieldnames=fieldnames)

        # Create the header if the file is empty
        if target.tell() == 0:
            writer.writeheader()

        for item in cart:

            subtotal = item["price"] * item["quantity"]

            sale_record = {
                "sale_id": sale_id,
                "date": sale_date,
                "product_id": item["id"],
                "product_name": item["name"],
                "quantity": item["quantity"],
                "unit_price": item["price"],
                "subtotal": subtotal,
                "total": total
            }

            writer.writerow(sale_record)

    print("Sales record saved successfully!")


# ==========================================
# 5. READ SALES RECORDS
# ==========================================

def load_sales():

    data = []

    try:
        with open("sales.csv", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            data = list(reader)

    except FileNotFoundError:
        print("No sales records found.")

    return data


# ==========================================
# 6. DISPLAY SALES RECORDS FOR OWNER
# ==========================================

def display_sales():

    data = load_sales()

    print("\n========== SALES RECORDS ==========")

    if len(data) == 0:
        print("No sales have been made yet.")

    else:
        for number, sale in enumerate(data, start=1):

            print(
                f"{number}. "
                f"Sale ID: {sale['sale_id']} | "
                f"Date: {sale['date']} | "
                f"Product: {sale['product_name']} | "
                f"Quantity: {sale['quantity']} | "
                f"Subtotal: {sale['subtotal']} MMK"
            )


# ==========================================
# 7. CREATE PRODUCT REPORT
# ==========================================

def create_product_report():

    data = load_products()

    filtered_data = list(
        filter(lambda x: x["quantity"] > 0, data)
    )

    result = []

    for number, product in enumerate(filtered_data, start=1):

        item_record = {
            "number": number,
            "id": product["id"],
            "name": product["name"],
            "category": product["category"],
            "price": product["price"],
            "quantity": product["quantity"]
        }

        result.append(item_record)

    with open("product_report.csv", "w", newline="", encoding="utf-8") as target:

        fieldnames = [
            "number", "id", "name", "category", "price", "quantity"
        ]

        writer = csv.DictWriter(target, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(result)

    print("Product report saved successfully!")
