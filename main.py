# Menu Display:
def Display_menu():
    print("User Menu")
    print("1. View Products")
    print("2. Add Item")
    print("3. View Cart")
    print("4. Exit")
    print("Please Select a Task.")
Display_menu()

# Products
products = {
    "Milk": 65,
    "Cheese": 180,
    "Bread": 40,
    "Chocolate Cake": 350,
    "Laptop": 65000,
    "Smart TV": 42000,
    "Smartphone": 25000,
    "Smartwatch": 5000,
    "T-Shirt": 800,
    "Jeans": 1800
}

user_task = input("").lower()
print()

if user_task == "exit":
    print("Goodbye User...")
    exit()
elif user_task == "view products" or user_task == 1:
    print("These are the available products:")
    for i, j in products.items():
        print(f"{i}, Price = ₹{j}")
elif user_task == "add item" or user_task == 2:
    product = input("Enter a Product - ")
    if product in products:
        print(f"{product} available.")
        qty_inp = int(input("Enter Quantity - "))
        conf = input("Confirm Add to Cart? ").lower()
        if conf == "yes":
            pass
        elif conf == "no":
            pass



