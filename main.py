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

cart = {}

def additem():
    print("Type Exit to cancel.")
    prod = input("Type Product - ")

    if prod in products:
        print(f"{prod} is available.")
        qty = int(input("Enter Quantity - "))
        print(f"Item added to cart!")
        additem()
        price = products.get(prod)
        cart = cart.update({prod: price})
    elif prod == "Exit":
        with open("cart.txt", "w+") as Cart_File:
            Cart_File.write(str(cart))
        print(f"Exiting..")
        print("Exitted!")
    else:
        print(f"{prod} not available try something different.")
        additem()

additem()
    



