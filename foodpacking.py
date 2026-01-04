# Food Packing System - CLI Version

menu = {
    "Burger": 100,
    "Pizza": 150,
    "Sandwich": 80,
    "Coffee": 50
}

orders = []

def show_menu():
    print("\n--- MENU ---")
    for item, price in menu.items():
        print(f"{item} : ₹{price}")

def take_order():
    item = input("Enter food item: ")
    if item not in menu:
        print("Item not available!")
        return
    qty = int(input("Enter quantity: "))
    total = menu[item] * qty
    orders.append({
        "item": item,
        "qty": qty,
        "total": total,
        "status": "Packed"
    })
    print("Order packed successfully!")

def show_orders():
    print("\n--- PACKED ORDERS ---")
    for o in orders:
        print(o)

while True:
    print("\n1. Show Menu")
    print("2. Place Order")
    print("3. View Packed Orders")
    print("4. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_menu()
    elif choice == "2":
        take_order()
    elif choice == "3":
        show_orders()
    elif choice == "4":
        print("Thank you!")
        break
    else:
        print("Invalid choice")


