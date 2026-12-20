def sort_products_by_price(products):
    return sorted(products, key=lambda item: item["price"])


def main():
    products = [
        {"name": "Laptop", "price": 45000000},
        {"name": "Mouse", "price": 850000},
        {"name": "Keyboard", "price": 1800000},
        {"name": "Monitor", "price": 12000000},
    ]

    print("--- Products Before Sorting ---")
    for p in products:
        print(f"- {p['name']}: {p['price']:,} Rials")

    sorted_products = sort_products_by_price(products)

    print("\n--- Products Sorted by Price (Low to High) ---")
    for p in sorted_products:
        print(f"- {p['name']}: {p['price']:,} Rials")


if __name__ == "__main__":
    main()
