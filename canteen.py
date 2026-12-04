"""Smart Canteen Order System - Bennett University (CTP 2026CSAE100)"""
from datetime import datetime

# Menu stored in a dictionary: item number -> (name, price)
MENU = {
    1: ("Veg Burger", 60),
    2: ("Cold Coffee", 50),
    3: ("French Fries", 40),
    4: ("Masala Dosa", 70),
    5: ("Veg Sandwich", 45),
    6: ("Samosa (2 pcs)", 25),
}
W = 46


def show_menu():
    print("=" * W)
    print("       SMART CANTEEN - DIGITAL MENU")
    print("=" * W)
    print(f"{'No.':<5}{'Food Item':<26}{'Price':>8}")
    print("-" * W)
    for k, (name, price) in MENU.items():
        print(f"{k:<5}{name:<26}{'₹' + str(price):>8}")
    print("=" * W)


def read_int(prompt, lo, hi):
    """Keep asking until the user enters a whole number between lo and hi."""
    while True:
        try:
            v = int(input(prompt))
        except ValueError:
            print("  [!] Invalid input. Please enter a whole number.")
            continue
        if lo <= v <= hi:
            return v
        print(f"  [!] Please enter a number between {lo} and {hi}.")


def calc(price, qty):
    return price * qty


def print_bill(order):
    print()
    print("=" * 50)
    print("         SMART CANTEEN - ORDER SUMMARY")
    print("=" * 50)
    print(f"{'Food Item':<20}{'Qty':>5}{'Price':>11}{'Amount':>13}")
    print("-" * 50)
    total = 0
    for name, qty, price in order:
        amt = calc(price, qty)
        total += amt
        print(f"{name:<20}{qty:>5}{'₹' + str(price):>11}{'₹' + str(amt):>13}")
    print("-" * 50)
    print(f"{'Total Amount':<36}{'₹' + str(total):>14}")
    print("=" * 50)
    return total


def save_order(order, total):
    with open("orders.txt", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now():%Y-%m-%d %H:%M} | {order} | Total={total}\n")


def main():
    order = []
    show_menu()
    while True:
        item = read_int("Enter item number (1-%d): " % len(MENU), 1, len(MENU))
        qty = read_int("Enter quantity (1-20): ", 1, 20)
        name, price = MENU[item]
        for i, (n, q, p) in enumerate(order):  # merge repeated items
            if n == name:
                order[i] = (n, q + qty, p)
                break
        else:
            order.append((name, qty, price))
        print(f"  Added: {name} x {qty} = ₹{calc(price, qty)}")
        if input("Add more items? (y/n): ").strip().lower() != "y":
            break
    total = print_bill(order)
    save_order(order, total)
    print("Order saved to orders.txt. Thank you!")


if __name__ == "__main__":
    main()
