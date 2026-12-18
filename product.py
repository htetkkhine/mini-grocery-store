from data_manager import load_products, save_products

class Product:
    def __init__(self, id, name, category, price, quantity):
        self.id = id
        self.name = name
        self.category = category
        self.price = price
        self.quantity = quantity
    def display_info(self):
        print(f"ID: {self.id}, Name: {self.name}, Category: {self.category}, Price: {self.price} MMK, Stock: {self.quantity}")
    def update_stock(self, new_quantity):
        self.quantity = new_quantity
    def add_stock(self, amount):
        self.quantity += amount
    def reduce_stock(self, amount):
        if amount <= 0:
            print("Amount must be above zero.")
        elif amount > self.quantity:
            print("No enough stock!")
        else:
            self.quantity -= amount
            print("Stock reduced successfully.") 
def add_product():
    new_id = input("Enter Product ID: ")
    products = load_products()
    if any(item["id"] == new_id for item in products):
        print("Error: Product ID already exists!")
        return
    new_name = input("Enter Product Name: ")
    new_category = input("Enter Product Category: ")
   
    try:
        new_price = int(input("Enter Product Price: "))
    except ValueError:
        print("Please enter a valid number!")
        return

    if new_price <= 0:
        print("Price must be greater than zero!")
        return
    
    try:   
        new_quantity = int(input("Enter Product Quantity: "))
    except ValueError:
        print("Please enter a valid number")
        return

    if new_quantity < 0:
        print("Quantity cannot be negative!")
        return
    new_product = {
        "id": new_id,
        "name": new_name,
        "category": new_category,
        "price": new_price,
        "quantity": new_quantity
    }
    products.append(new_product)
    save_products(products)
    print("Product added Successfully!")

def update_product_stock():
    products = load_products()
    product_id = input("Enter Product ID to update: ")
    for product in products:
        if product["id"] == product_id:
            print("Product found!")
            try:
                new_quantity = int(input("Enter new quantity: "))
            except ValueError:
                print("Please enter a valid number!")
                return
            if new_quantity < 0:
                print("Quantity cannot be negative!")
                return
            
            product["quantity"] = new_quantity
            save_products(products)
            print("Stock updated successfully!")
            return
    print("Product ID not found!")






