def show_inventory(inventory):
    if not inventory:
        print("\n[!] The warehouse is empty.")
        return

    print("\n" + "=" * 45)
    print(f"{'Item Name':<15} | {'Quantity':<10} | {'Price (Rials)':<12}")
    print("-" * 45)
    for name, details in inventory.items():
        print(f"{name:<15} | {details['quantity']:<10} | {details['price']:<12,}")
    print("=" * 45)


def add_or_update_item(inventory):
    name = input("Enter item name: ").strip().lower()
    if not name:
        print("[X] Item name cannot be empty.")
        return

    try:
        quantity = int(input("Enter quantity: "))
        price = float(input("Enter unit price (Rials): "))

        if quantity < 0 or price < 0:
            print("[X] Quantity and price cannot be negative.")
            return

        if name in inventory:
            inventory[name]["quantity"] += quantity
            inventory[name]["price"] = price 
            print(f"[✓] Item '{name}' updated successfully.")
        else:
            inventory[name] = {"quantity": quantity, "price": price}
            print(f"[✓] Item '{name}' added successfully.")

    except ValueError:
        print("[X] Error: Please enter valid numbers for quantity and price.")


def record_sale(inventory):
    name = input("Enter item name to sell: ").strip().lower()

    if name not in inventory:
        print(f"[X] Item '{name}' not found in inventory.")
        return

    try:
        sold_qty = int(input("Enter quantity to sell: "))

        if sold_qty <= 0:
            print("[X] Quantity must be greater than zero.")
            return

        current_qty = inventory[name]["quantity"]

        if sold_qty > current_qty:
            print(f"[X] Not enough stock! Available quantity: {current_qty}")
            return

        inventory[name]["quantity"] -= sold_qty
        print(f"[✓] Sale recorded. {sold_qty} unit(s) of '{name}' sold.")

        if inventory[name]["quantity"] == 0:
            print(f"[i] Notice: Item '{name}' is now out of stock.")

    except ValueError:
        print("[X] Error: Please enter a valid integer for quantity.")


def show_out_of_stock(inventory):
    out_of_stock_items = [
        name for name, details in inventory.items() if details["quantity"] == 0
    ]

    if not out_of_stock_items:
        print("\n[✓] No out-of-stock items found.")
        return

    print("\n--- Out of Stock Items ---")
    for name in out_of_stock_items:
        print(f"- {name}")


def calculate_total_value(inventory):
    total_value = sum(
        details["quantity"] * details["price"] for details in inventory.values()
    )
    print(f"\n[💰] Total Inventory Value: {total_value:,.2f} Rials")


def main():
    inventory = {}

    while True:
        print("\n--- Warehouse Management System ---")
        print("1. Show Inventory")
        print("2. Add / Update Item")
        print("3. Record Sale")
        print("4. Show Out-of-Stock Items")
        print("5. Calculate Total Inventory Value")
        print("6. Exit")

        choice = input("Select an option (1-6): ").strip()

        if choice == "1":
            show_inventory(inventory)
        elif choice == "2":
            add_or_update_item(inventory)
        elif choice == "3":
            record_sale(inventory)
        elif choice == "4":
            show_out_of_stock(inventory)
        elif choice == "5":
            calculate_total_value(inventory)
        elif choice == "6":
            print("Exiting program. Goodbye, Amir!")
            break
        else:
            print("[X] Invalid selection. Please choose a number between 1 and 6.")


if __name__ == "__main__":
    main()
