# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 2 - Python Collections, Modules & Functions
# Question No : 2.1 - Modular Retail Inventory & Billing System (main driver)
#
# Concepts    : lists, sets, nested dictionaries, custom module (billing_utils.py),
#               standard libraries (math, datetime)
"""Main driver: run this file.  `billing_utils.py` must be in the same folder."""

import math
import datetime

import billing_utils as bu                       # our own custom module


def read_int(prompt, minimum=1):
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)
        except ValueError:
            print("  [!] Please enter a whole number.")
            continue
        if value < minimum:
            print(f"  [!] Value must be >= {minimum}.")
            continue
        return value


def print_invoice(bill, customer, now):
    """Print a timestamped GST invoice."""
    width = 81
    invoice_no = "INV-" + now.strftime("%Y%m%d-%H%M%S")      # datetime

    print("\n" + "=" * width)
    print("SHREE MART - TAX INVOICE".center(width))
    print("=" * width)
    print(f"Invoice No : {invoice_no}")
    print(f"Date & Time: {now.strftime('%d-%m-%Y %I:%M:%S %p')}")
    print(f"Customer   : {customer}")
    print("-" * width)
    print(f"{'Code':<6}{'Item':<22}{'Qty':>4}{'Rate':>10}{'Amount':>11}"
          f"{'Disc':>10}{'GST%':>7}{'Total':>11}")
    print("-" * width)
    for ln in bill["lines"]:
        print(f"{ln['code']:<6}{ln['name']:<22}{ln['qty']:>4}{ln['price']:>10.2f}"
              f"{ln['gross']:>11.2f}{ln['discount']:>10.2f}{ln['gst_rate']:>6}%"
              f"{ln['net']:>11.2f}")
    print("-" * width)

    payable = math.ceil(bill["grand_total"])                  # math: round up
    round_off = payable - bill["grand_total"]

    print(f"{'Subtotal':<60}{bill['subtotal']:>21.2f}")
    print(f"{'Tier discount (based on subtotal)':<60}{str(bill['tier_pct']) + '%':>21}")
    print(f"{'Promo bonus (per promo category bought)':<60}{str(bill['promo_pct']) + '%':>21}")
    print(f"{'Total discount @ ' + str(bill['total_pct']) + '%':<60}{-bill['discount']:>21.2f}")
    print(f"{'GST (category-wise)':<60}{bill['gst']:>21.2f}")
    print(f"{'Round off (rounded up to next rupee)':<60}{round_off:>21.2f}")
    print("=" * width)
    print(f"{'AMOUNT PAYABLE (Rs.)':<60}{payable:>21.2f}")
    print("=" * width)

    sets = bill["sets"]
    print("Category analysis (set operations)")
    print(f"  Purchased categories (A)       : {sorted(sets['purchased'])}")
    print(f"  Promotional categories (B)     : {sorted(sets['promo'])}")
    print(f"  Promo bought      (A & B)      : {sorted(sets['promo_bought'])}")
    print(f"  Promo not bought  (B - A)      : {sorted(sets['promo_missed'])}")
    print(f"  Non-promo bought  (A - B)      : {sorted(sets['non_promo_bought'])}")
    print(f"  All categories    (A | B)      : {sorted(sets['all_categories'])}")
    print(f"  In only one set   (A ^ B)      : {sorted(sets['either_not_both'])}")
    print("\nThank you for shopping with us!")
    return payable


MENU = """
===== RETAIL BILLING SYSTEM =====
 1. View inventory
 2. Add item to cart
 3. Remove item from cart
 4. View cart
 5. Checkout & print invoice
 0. Exit
---------------------------------"""


def main():
    inventory = bu.build_inventory()          # nested dict
    cart = []                                 # list of cart lines
    session_categories = set()                # unique categories bought today

    while True:
        print(MENU)
        choice = input("Choice: ").strip()

        if choice == "1":
            bu.show_inventory(inventory)

        elif choice == "2":
            bu.show_inventory(inventory)
            code = input("\n  Product code: ")
            qty = read_int("  Quantity    : ")
            ok, msg = bu.add_to_cart(inventory, cart, code, qty)
            print(("  [OK] " if ok else "  [!] ") + msg)

        elif choice == "3":
            if not cart:
                print("  [!] Cart is empty.")
                continue
            bu.show_cart(cart)
            code = input("\n  Product code to remove: ")
            qty = read_int("  Quantity to remove (use 9999 to remove all): ")
            ok, msg = bu.remove_from_cart(cart, code, qty)
            print(("  [OK] " if ok else "  [!] ") + msg)

        elif choice == "4":
            bu.show_cart(cart)

        elif choice == "5":
            if not cart:
                print("  [!] Cart is empty - add items first.")
                continue
            customer = input("  Customer name: ").strip() or "Walk-in Customer"
            bill = bu.calculate_bill(cart)
            now = datetime.datetime.now()
            print_invoice(bill, customer, now)

            bu.update_stock(inventory, cart)
            session_categories |= bill["sets"]["purchased"]   # set union update
            print(f"\n(Unique categories sold this session: {sorted(session_categories)})")
            cart.clear()

        elif choice == "0":
            print("Goodbye!")
            break
        else:
            print("  [!] Invalid choice, try again.")


if __name__ == "__main__":
    main()
