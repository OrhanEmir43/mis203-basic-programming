from pathlib import Path
from cafe import MenuItem, CATEGORIES

DATA = Path(__file__).resolve().parent / "data"


def load_menu():
    menu_path = DATA / "menu.txt"
    menu = {}

    with open(menu_path, "r", encoding="utf-8") as f:
        for line_num, raw_line in enumerate(f, start=1):
            line = raw_line.rstrip("\r\n")
            parts = line.split("|")

            if len(parts) != 5:
                print(f"Skipped line {line_num}: {line}")
                continue

            code, name, category, price_str, stock_str = [p.strip() for p in parts]
            code = code.upper()

            if not code or not name or category not in CATEGORIES:
                print(f"Skipped line {line_num}: {line}")
                continue

            try:
                price = float(price_str)
                stock = int(stock_str)
            except ValueError:
                print(f"Skipped line {line_num}: {line}")
                continue

            if price < 0 or stock < 0:
                print(f"Skipped line {line_num}: {line}")
                continue

            menu[code] = MenuItem(code, name, category, price, stock)

    return menu


def save_menu(menu):
    DATA.mkdir(parents=True, exist_ok=True)
    menu_path = DATA / "menu.txt"

    with open(menu_path, "w", encoding="utf-8") as f:
        for item in menu.values():
            f.write(item.to_line() + "\n")


def append_order(order):
    DATA.mkdir(parents=True, exist_ok=True)
    orders_path = DATA / "orders.txt"

    with open(orders_path, "a", encoding="utf-8") as f:
        f.write(order.to_line() + "\n")


def load_orders():
    orders_path = DATA / "orders.txt"
    if not orders_path.exists():
        return []

    orders = []
    with open(orders_path, "r", encoding="utf-8") as f:
        for raw_line in f:
            line = raw_line.strip()
            if not line:
                continue

            parts = line.split("|")
            if len(parts) != 4:
                continue

            order_id = int(parts[0])
            customer = parts[1]
            items_str = parts[2]
            total = float(parts[3])

            items = {}
            if items_str:
                for pair in items_str.split(","):
                    code, qty_str = pair.split(":")
                    code = code.strip().upper()
                    items[code] = items.get(code, 0) + int(qty_str)

            orders.append((order_id, customer, items, total))

    return orders


def write_report(lines):
    DATA.mkdir(parents=True, exist_ok=True)
    report_path = DATA / "report.txt"

    with open(report_path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
