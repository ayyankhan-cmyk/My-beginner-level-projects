"""
Restaurant Order Manager
------------------------
Console program that shows a menu, takes orders with quantities,
and prints a bill with tax and an optional tip. Bills are also
saved to a text file (bills.txt).

Requires Python 3.10+
"""

from datetime import datetime

# ---------- Configuration ----------
TAX_RATE = 0.05          # 5% tax
BILL_FILE = "bills.txt"  # every finished bill is appended here

# Menu: item number -> (name, price)
MENU = {
    1: ("Veg Burger", 120.00),
    2: ("Paneer Wrap", 150.00),
    3: ("Margherita Pizza", 250.00),
    4: ("Pasta Alfredo", 220.00),
    5: ("French Fries", 90.00),
    6: ("Cold Coffee", 110.00),
    7: ("Fresh Lime Soda", 70.00),
    8: ("Brownie", 130.00),
}


# ---------- Display helpers ----------
def show_menu():
    """Print the menu in a neat table."""
    print("\n" + "=" * 40)
    print(f"{'MENU':^40}")
    print("=" * 40)
    print(f"{'No.':<5}{'Item':<22}{'Price':>10}")
    print("-" * 40)
    for number, (name, price) in MENU.items():
        print(f"{number:<5}{name:<22}{price:>10.2f}")
    print("-" * 40)


def show_order(order):
    """Print the current order (item -> quantity)."""
    if not order:
        print("\nYour order is empty.")
        return
    print("\nCurrent order:")
    for number, qty in order.items():
        name, price = MENU[number]
        print(f"  {name:<20} x{qty:<3} = {price * qty:>8.2f}")


# ---------- Input helpers (with validation) ----------
def read_int(prompt, low, high):
    """Keep asking until the user enters a whole number in [low, high]."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print("  Please enter a whole number.")
            continue
        if low <= value <= high:
            return value
        print(f"  Please enter a number between {low} and {high}.")


def read_tip_percent():
    """Ask for an optional tip percentage (0 = no tip)."""
    while True:
        text = input("Tip percentage (0 for no tip): ").strip()
        try:
            percent = float(text)
        except ValueError:
            print("  Please enter a number, e.g. 10.")
            continue
        if 0 <= percent <= 100:
            return percent
        print("  Tip must be between 0 and 100.")


# ---------- Order taking ----------
def take_order():
    """Let the user add/remove items until they choose to finish."""
    order = {}  # item number -> quantity
    while True:
        print("\n1) Add item   2) Remove item   3) View order   4) Finish")
        choice = read_int("Choose: ", 1, 4)

        if choice == 1:
            show_menu()
            item = read_int("Item number: ", 1, len(MENU))
            qty = read_int("Quantity (1-50): ", 1, 50)
            order[item] = order.get(item, 0) + qty
            print(f"  Added {qty} x {MENU[item][0]}.")

        elif choice == 2:
            if not order:
                print("  Nothing to remove.")
                continue
            show_order(order)
            item = read_int("Item number to remove: ", 1, len(MENU))
            if item in order:
                del order[item]
                print(f"  Removed {MENU[item][0]}.")
            else:
                print("  That item is not in your order.")

        elif choice == 3:
            show_order(order)

        else:  # Finish
            if order:
                return order
            print("  Order is empty. Add at least one item.")


# ---------- Billing ----------
def calculate_totals(order, tip_percent):
    """Return (subtotal, tax, tip, total) for the order."""
    subtotal = sum(MENU[n][1] * q for n, q in order.items())
    tax = subtotal * TAX_RATE
    tip = subtotal * tip_percent / 100
    return subtotal, tax, tip, subtotal + tax + tip


def build_bill(order, tip_percent):
    """Build the bill as a string so it can be printed and saved."""
    subtotal, tax, tip, total = calculate_totals(order, tip_percent)
    lines = [
        "=" * 40,
        f"{'RESTAURANT BILL':^40}",
        f"{datetime.now():%d-%m-%Y %H:%M}".center(40),
        "=" * 40,
        f"{'Item':<20}{'Qty':>5}{'Amount':>15}",
        "-" * 40,
    ]
    for number, qty in order.items():
        name, price = MENU[number]
        lines.append(f"{name:<20}{qty:>5}{price * qty:>15.2f}")
    lines += [
        "-" * 40,
        f"{'Subtotal':<25}{subtotal:>15.2f}",
        f"{f'Tax ({TAX_RATE * 100:.0f}%)':<25}{tax:>15.2f}",
        f"{f'Tip ({tip_percent:g}%)':<25}{tip:>15.2f}",
        "=" * 40,
        f"{'TOTAL':<25}{total:>15.2f}",
        "=" * 40,
        "",
    ]
    return "\n".join(lines)


def save_bill(bill):
    """Append the bill to a text file; report if saving fails."""
    try:
        with open(BILL_FILE, "a", encoding="utf-8") as f:
            f.write(bill + "\n")
        print(f"(Bill saved to {BILL_FILE})")
    except OSError as err:
        print(f"Could not save bill: {err}")


# ---------- Main program ----------
def main():
    print("Welcome to the Restaurant Order Manager!")
    while True:
        show_menu()
        order = take_order()
        show_order(order)
        tip = read_tip_percent()
        bill = build_bill(order, tip)
        print("\n" + bill)
        save_bill(bill)

        again = input("\nNew customer? (y/n): ").strip().lower()
        if again != "y":
            print("Goodbye!")
            break


if __name__ == "__main__":
    main()
