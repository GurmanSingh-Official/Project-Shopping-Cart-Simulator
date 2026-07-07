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

cart = {}

if user_task == "exit":
    print("Goodbye User...")
    exit()
elif user_task == "view products" or user_task == "1":
    print("These are the available products:")
    for i, j in products.items():
        print(f"{i}, Price = ₹{j}")
elif user_task == "add item" or user_task == "2":
    def additem():
        print("Type Exit to cancel.")
        prod = input("Type Product - ")
        if prod in products:
            print(f"{prod} is available.")
            qty = int(input("Enter Quantity - "))
            print(f"Item added to cart!")
            price = products.get(prod)
            cart.update({prod: price})
            additem()
        elif prod.lower() == "exit":
            with open("cart.txt", "a+") as Cart_File:
                for i, j in cart.items():
                    j = str(j)
                    Cart_File.write(str(i, ":", j))
            print(f"Exiting..")
            print("Exitted!")
        else:
            print(f"{prod} not available try something different.")
            additem()
    additem()
        



