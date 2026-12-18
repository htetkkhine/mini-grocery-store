from product import add_product, update_product_stock
from customer import*
from data_manager import create_product_report
def owner_menu():
    while True:
        print("\n========= OWNER MENU =========")
        print("1. Add Product")
        print("2. Update Stock")
        print("3. Back to Main Menu")
        print("4. Create Product Report")
        choice = input("Enter your choice: ")
        if choice == "1":
            add_product()
        elif choice == "2":
            update_product_stock()
        elif choice == "3":
            break
        elif choice == "4":
            create_product_report()
        else:
            print("Invalid choice. Please try again.")

def main_menu():
    while True:
        print("\n========= MINI GROCERY STORE =========")
        print("1. Customer")
        print("2. Owner")
        print("3. Exit")

        choice = input("Enter your choice: ")
        # print("I RECEIVED:", choice)
       
        if choice == "1":
            customer_menu()
        elif choice == "2":
            owner_menu()
        elif choice == "3":
            print("Thank you for visiting!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main_menu()