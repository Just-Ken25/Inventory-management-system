inventory = []

def add_item():
    item = input("Enter item name: ")
    quantity = int(input("Enter quantity: "))
    inventory.append({"item": item, "quantity": quantity})
    print("Item added successfully")

def view_inventory():
    if not inventory:
        print("Inventory is empty")
    else:
        for item in inventory:
            print(item["item"], "- Quantity:", item["quantity"])

def main():
    while True:
        print("1. Add Item")
        print("2. View Inventory")
        print("3. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_item()
        elif choice == "2":
            view_inventory()
        elif choice == "3":
            break
        else:
            print("Invalid option")

main()
