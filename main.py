from config import (
    DEFAULT_PRODUCTS,
    DISCOUNT_PCT,
    TAX_PCT,
    init_invoices_file,
    load_invoices,
    load_products,
    save_invoice_line,
    save_products,
    save_report_and_charts,
    show_stats,
)


def main():
    save_products(DEFAULT_PRODUCTS)
    init_invoices_file()

    products = load_products()
    invoices = load_invoices()
    cart = []

    while True:
        print("\n1. Show products")
        print("2. Add to cart")
        print("3. Remove from cart")
        print("4. Print bill & checkout")
        print("5. Sales summary")
        print("6. Save report & charts")
        print("7. Exit")

        choice = input("Choice: ").strip()

        if choice == "1":
            for code, (name, price) in products.items():
                print(f"{code} - {name}: {price}")

        elif choice == "2":
            code = input("Product code (e.g. P01): ").strip().upper()
            if code not in products:
                print("Invalid code.")
                continue
            qty = int(input("Quantity: ").strip())
            name, price = products[code]
            cart.append((code, name, qty, price))
            print("Added.")

        elif choice == "3":
            code = input("Code to remove: ").strip().upper()
            new_cart = []
            for item in cart:
                if item[0] != code:
                    new_cart.append(item)
            cart = new_cart
            print("Updated cart.")

        elif choice == "4":
            if len(cart) == 0:
                print("Cart is empty.")
                continue

            subtotal = 0.0
            for code, name, qty, price in cart:
                subtotal = subtotal + (qty * price)

            discount = subtotal * DISCOUNT_PCT / 100
            after_discount = subtotal - discount
            tax = after_discount * TAX_PCT / 100
            total = after_discount + tax

            print("\n--- BILL ---")
            for code, name, qty, price in cart:
                line = qty * price
                print(f"{name} x{qty} = {line:.2f}")
                save_invoice_line(code, name, qty, line)
                invoices.append({"code": code, "name": name, "qty": qty, "total": line})

            print(f"Subtotal : {subtotal:.2f}")
            print(f"Discount : -{discount:.2f} ({DISCOUNT_PCT}%)")
            print(f"Tax      : +{tax:.2f} ({TAX_PCT}%)")
            print(f"Total    : {total:.2f}")
            cart = []

        elif choice == "5":
            show_stats(invoices)

        elif choice == "6":
            save_report_and_charts(invoices)

        elif choice == "7":
            break


if __name__ == "__main__":
    main()