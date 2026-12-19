# Name        : Aishwary Tiwari
# Roll Number : Your Roll No
# Unit        : 2 - Python Collections, Modules & Functions
# Question No : 2.1 - Modular Retail Inventory & Billing System (custom helper module)
"""Helper module imported by q2_1_retail_billing.py.

Data structures used
    * inventory : nested dict   {code: {name, category, price, stock}}
    * cart      : list of dicts (one dict per cart line)
    * sets      : unique purchased categories vs. promotional categories
"""

# ---------------------------- configuration -------------------------------
GST_RATES = {                        # category -> GST %
    "Grocery": 5,
    "Stationery": 12,
    "Electronics": 18,
    "Personal Care": 18,
}
DEFAULT_GST = 18
DISCOUNT_TIERS = [(5000, 15), (3000, 10), (1000, 5), (0, 0)]   # (min subtotal, % off)
PROMO_CATEGORIES = {"Grocery", "Stationery"}                    # a SET
PROMO_BONUS_PERCENT = 2              # extra % off per promo category purchased
MAX_DISCOUNT_PERCENT = 20


# ------------------------------ inventory ---------------------------------
def build_inventory():
    """Return the store inventory as a nested dictionary."""
    return {
        "P101": {"name": "Basmati Rice 5kg", "category": "Grocery", "price": 450.0, "stock": 25},
        "P102": {"name": "Sunflower Oil 1L", "category": "Grocery", "price": 160.0, "stock": 40},
        "P103": {"name": "Notebook 200pg", "category": "Stationery", "price": 60.0, "stock": 100},
        "P104": {"name": "Gel Pen Pack(10)", "category": "Stationery", "price": 90.0, "stock": 80},
        "P105": {"name": "Wireless Mouse", "category": "Electronics", "price": 799.0, "stock": 15},
        "P106": {"name": "USB Keyboard", "category": "Electronics", "price": 1299.0, "stock": 10},
        "P107": {"name": "BT Speaker", "category": "Electronics", "price": 2499.0, "stock": 6},
        "P108": {"name": "Shampoo 340ml", "category": "Personal Care", "price": 285.0, "stock": 30},
        "P109": {"name": "Face Wash 100ml", "category": "Personal Care", "price": 175.0, "stock": 35},
        "P110": {"name": "Earphones", "category": "Electronics", "price": 599.0, "stock": 20},
    }


def show_inventory(inventory):
    print(f"\n{'Code':<6}{'Item':<20}{'Category':<15}{'Price':>10}{'Stock':>8}")
    print("-" * 59)
    for code, item in sorted(inventory.items()):
        flag = "  *PROMO*" if item["category"] in PROMO_CATEGORIES else ""
        print(f"{code:<6}{item['name']:<20}{item['category']:<15}"
              f"{item['price']:>10.2f}{item['stock']:>8}{flag}")


# -------------------------------- cart ------------------------------------
def find_line(cart, code):
    """Return the cart line for a product code (or None)."""
    for line in cart:
        if line["code"] == code:
            return line
    return None


def add_to_cart(inventory, cart, code, qty):
    """Add qty units of product `code`. Returns (success, message)."""
    code = code.strip().upper()
    if code not in inventory:
        return False, f"Product code '{code}' does not exist."
    if qty <= 0:
        return False, "Quantity must be at least 1."

    item = inventory[code]
    line = find_line(cart, code)
    already = line["qty"] if line else 0
    if already + qty > item["stock"]:
        left = item["stock"] - already
        return False, f"Only {left} more unit(s) of {item['name']} available."

    if line:
        line["qty"] += qty
    else:
        cart.append({"code": code, "name": item["name"], "category": item["category"],
                     "price": item["price"], "qty": qty})
    return True, f"Added {qty} x {item['name']} to cart."


def remove_from_cart(cart, code, qty=None):
    """Remove qty units (or the whole line when qty is None / too large)."""
    code = code.strip().upper()
    line = find_line(cart, code)
    if line is None:
        return False, f"'{code}' is not in the cart."
    if qty is None or qty >= line["qty"]:
        cart.remove(line)
        return True, f"Removed {line['name']} from cart."
    line["qty"] -= qty
    return True, f"Removed {qty} unit(s) of {line['name']}."


def show_cart(cart):
    if not cart:
        print("\n  (cart is empty)")
        return
    print(f"\n{'Code':<6}{'Item':<20}{'Category':<15}{'Qty':>5}{'Rate':>10}{'Amount':>12}")
    print("-" * 68)
    for line in cart:
        amount = line["price"] * line["qty"]
        print(f"{line['code']:<6}{line['name']:<20}{line['category']:<15}"
              f"{line['qty']:>5}{line['price']:>10.2f}{amount:>12.2f}")


# ----------------------------- set analysis -------------------------------
def analyse_categories(cart, promo_categories=PROMO_CATEGORIES):
    """Use SET operations to compare purchased categories with promo ones."""
    purchased = {line["category"] for line in cart}          # set comprehension
    return {
        "purchased": purchased,
        "promo": set(promo_categories),
        "promo_bought": purchased & promo_categories,        # intersection
        "promo_missed": promo_categories - purchased,        # difference
        "non_promo_bought": purchased - promo_categories,    # difference
        "all_categories": purchased | promo_categories,      # union
        "either_not_both": purchased ^ promo_categories,     # symmetric difference
    }


# --------------------------- discounts & billing ---------------------------
def get_tier_discount(subtotal):
    """Tiered discount % based on the cart subtotal."""
    for minimum, percent in DISCOUNT_TIERS:
        if subtotal >= minimum:
            return percent
    return 0


def calculate_bill(cart):
    """Return a dict with line-wise and overall billing figures."""
    sets = analyse_categories(cart)
    subtotal = sum(line["price"] * line["qty"] for line in cart)

    tier_pct = get_tier_discount(subtotal)
    promo_pct = PROMO_BONUS_PERCENT * len(sets["promo_bought"])
    total_pct = min(tier_pct + promo_pct, MAX_DISCOUNT_PERCENT)

    lines = []
    total_discount = total_gst = 0.0
    for line in cart:
        gross = line["price"] * line["qty"]
        discount = round(gross * total_pct / 100, 2)
        taxable = gross - discount
        gst_rate = GST_RATES.get(line["category"], DEFAULT_GST)
        gst = round(taxable * gst_rate / 100, 2)
        lines.append({**line, "gross": gross, "discount": discount,
                      "gst_rate": gst_rate, "gst": gst, "net": taxable + gst})
        total_discount += discount
        total_gst += gst

    grand_total = subtotal - total_discount + total_gst
    return {"lines": lines, "subtotal": subtotal, "tier_pct": tier_pct,
            "promo_pct": promo_pct, "total_pct": total_pct,
            "discount": total_discount, "gst": total_gst,
            "grand_total": grand_total, "sets": sets}


def update_stock(inventory, cart):
    """Reduce stock after a successful checkout."""
    for line in cart:
        inventory[line["code"]]["stock"] -= line["qty"]
