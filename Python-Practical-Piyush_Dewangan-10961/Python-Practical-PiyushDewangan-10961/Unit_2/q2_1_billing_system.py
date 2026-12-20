# Name     : Piyush Dewangan
# Roll No  : 10961
# Unit     : 2
# Question : 2.1 - Modular Retail Inventory & Billing System (main driver)
import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Notebook", "price": 60.0, "stock": 100, "category": "Stationery"},
    "P102": {"name": "Pen Pack", "price": 120.0, "stock": 80, "category": "Stationery"},
    "P201": {"name": "Headphones", "price": 1500.0, "stock": 15, "category": "Electronics"},
    "P202": {"name": "Power Bank", "price": 1800.0, "stock": 10, "category": "Electronics"},
    "P301": {"name": "Water Bottle", "price": 350.0, "stock": 40, "category": "Home"},
    "P302": {"name": "Lunch Box", "price": 450.0, "stock": 30, "category": "Home"},
}
promo_items = {"P102", "P201", "P302"}       # promotional product codes
cart = []                                    # list of (code, qty)


def show_inventory():
    print(f"\n{'Code':<7}{'Item':<14}{'Category':<13}{'Price':>9}{'Stock':>7}")
    for code, d in inventory.items():
        star = " *PROMO*" if code in promo_items else ""
        print(f"{code:<7}{d['name']:<14}{d['category']:<13}{d['price']:>9.2f}{d['stock']:>7}{star}")


def add_to_cart():
    code = input("Product code: ").strip().upper()
    if code not in inventory:
        print("  Invalid product code.")
        return
    try:
        qty = int(input("Quantity: "))
    except ValueError:
        print("  Quantity must be a number.")
        return
    if qty <= 0 or qty > inventory[code]["stock"]:
        print(f"  Invalid quantity (available stock: {inventory[code]['stock']}).")
        return
    cart.append((code, qty))
    inventory[code]["stock"] -= qty
    print("  Added to cart.")


def checkout():
    if not cart:
        print("  Cart is empty.")
        return
    subtotal = 0
    categories = set()
    purchased = set()
    print("\n" + "=" * 52)
    print("               RETAIL INVOICE")
    print("  Date/Time:", datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    print("=" * 52)
    for code, qty in cart:
        d = inventory[code]
        amt = bu.line_total(d["price"], qty)
        subtotal += amt
        categories.add(d["category"])
        purchased.add(code)
        print(f"{d['name']:<16}{qty:>4} x {d['price']:>8.2f} = {amt:>10.2f}")
    rate = bu.tier_discount_rate(subtotal)
    discount = subtotal * rate
    taxable = subtotal - discount
    gst = bu.calc_gst(taxable)
    payable = math.ceil(taxable + gst)       # round up to next rupee
    print("-" * 52)
    print(f"Subtotal          : {bu.money(subtotal)}")
    print(f"Discount ({rate * 100:.0f}%)     : -{bu.money(discount)}")
    print(f"GST (18%)         : {bu.money(gst)}")
    print(f"TOTAL PAYABLE     : {bu.money(payable)}")
    print("-" * 52)
    print("Unique categories bought :", sorted(categories))
    print("Promo items bought       :", sorted(purchased & promo_items) or "None")
    print("Promo items NOT bought   :", sorted(promo_items - purchased) or "None")
    print("Thank you for shopping!")
    cart.clear()


def main():
    while True:
        print("\n1.Show inventory 2.Add to cart 3.View cart 4.Checkout 0.Exit")
        ch = input("Choice: ").strip()
        if ch == "1":
            show_inventory()
        elif ch == "2":
            add_to_cart()
        elif ch == "3":
            print(cart if cart else "  Cart empty")
        elif ch == "4":
            checkout()
        elif ch == "0":
            break
        else:
            print("  Invalid choice.")


if __name__ == "__main__":
    main()
