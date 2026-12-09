# MINI GROCERY STORE MANAGEMENT SYSTEM
# MEMBER 2 - CUSTOMER & CHECKOUT
from data_manager import load_products, display_products, save_products, save_sales

cart = []



# 1. VIEW AVAILABLE PRODUCTS

def view_products():

    display_products()

#view_products()




# 2. ADD PRODUCTS TO SHOPPING CART

def add_to_cart():

    products = load_products()

    display_products()

    product_id = input("\nEnter Product ID: ").upper()

    found = False

    for product in products:

        if product["id"] == product_id:

            found = True

            try:
                quantity = int(input("Enter Quantity: "))

                if quantity <= 0:
                    print("Quantity must be greater than zero.")

                elif quantity > product["quantity"]:
                    print("Sorry! Not enough stock available.૮ ྀིᴗ͈ . ᴗ͈ ྀིა")

                else:

                    cart_found = False

                    for item in cart:

                        if item["id"] == product_id:

                            if item["quantity"] + quantity > product["quantity"]:
                                print("Sorry! Not enough stock available.")
                            else:
                                item["quantity"] += quantity
                                print("Product quantity updated in cart!")

                            cart_found = True
                            break

                    if cart_found == False:

                        cart_item = {
                            "id": product["id"],
                            "name": product["name"],
                            "price": product["price"],
                            "quantity": quantity
                        }

                        cart.append(cart_item)

                        print("Product added to cart successfully!ᯓ★")

            except ValueError:
                print("Please enter a valid number.(¬`‸´¬) ")

            break

    if found == False:
        print("Product ID not found.")

#add_to_cart()
#print(cart)



# 3. VIEW SHOPPING CART

def view_cart():

    print("\n✧ ˖°==== MY SHOPPING CART ==== ✧ ˖°")

    if len(cart) == 0:

        print("Your shopping cart is empty.")

    else:

        total = 0

        for item in cart:

            subtotal = item["price"] * item["quantity"]

            total += subtotal

            print(
                f"{item['id']} | "
                f"{item['name']} | "
                f"Quantity: {item['quantity']} | "
                f"Price: {item['price']} MMK | "
                f"Subtotal: {subtotal} MMK"
            )

        print("------------.∗Ი𐑼★ ⋆𐙚 ̊. --------------")
        print(f"Total Amount: {total} MMK")



#add_to_cart()
#add_to_cart()
#view_cart()



# 4. REMOVE PRODUCTS FROM SHOPPING CART

def remove_from_cart():

    if len(cart) == 0:

        print("Your shopping cart is empty.")

    else:

        view_cart()

        product_id = input("\nEnter Product ID to remove: ").upper()

        found = False

        for item in cart:

            if item["id"] == product_id:

                cart.remove(item)

                print("Product removed successfully!")

                found = True

                break

        if found == False:

            print("Product not found in shopping cart.")

'''add_to_cart()
add_to_cart()

view_cart()

remove_from_cart()

view_cart()'''


# 5. CALCULATE TOTAL PRICE

def calculate_total():

    total = 0

    for item in cart:

        subtotal = item["price"] * item["quantity"]

        total += subtotal

    return total

'''
add_to_cart()
add_to_cart()

view_cart()

total = calculate_total()

print("\nTotal Payment:", total, "MMK")'''

# 6. VALIDATE PRODUCT STOCK

def validate_stock():

    products = load_products()

    for item in cart:

        found = False

        for product in products:

            if product["id"] == item["id"]:

                found = True

                if item["quantity"] > product["quantity"]:

                    print(
                        "Not enough stock for",
                        item["name"]
                    )

                    print("Available stock:", product["quantity"])
                    print("Requested quantity:", item["quantity"])

                    return False

                break

        if found == False:

            print("Product not found:", item["name"])

            return False

    return True


'''add_to_cart()

if validate_stock():
    print("All products are available.")
else:
    print("Please update your shopping cart.")'''


# 7. CHECKOUT AND UPDATE PRODUCT STOCK


def checkout():

    if len(cart) == 0:

        print("Your shopping cart is empty.")
        return

    print("\n========== CHECKOUT ==========")

    view_cart()

    if validate_stock() == False:

        print("Checkout failed. Please check your cart.")
        return

    total = calculate_total()

    print("\nTotal Payment:", total, "MMK")

    confirm = input("Confirm purchase? (Y/N): ").upper()

    if confirm == "Y":

        products = load_products()

        for item in cart:

            for product in products:

                if product["id"] == item["id"]:

                    product["quantity"] -= item["quantity"]

                    break

        save_products(products)

        save_sales(cart)

        print("\n========== PURCHASE RECEIPT ==========")

        view_cart()

        print("\nThank you for shopping!")

        cart.clear()

    else:

        print("Purchase cancelled.")


'''add_to_cart()

view_cart()

checkout()'''


# 8. CUSTOMER MENU
def customer_menu():

    while True:

        print("\n========== CUSTOMER MENU ==========")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart")
        print("4. Remove from Cart")
        print("5. Checkout")
        print("6. Back to Main Menu")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            view_products()

        elif choice == "2":
            add_to_cart()

        elif choice == "3":
            view_cart()

        elif choice == "4":
            remove_from_cart()

        elif choice == "5":
            checkout()

        elif choice == "6":
            print("Returning to Main Menu...")
            break

        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    customer_menu()