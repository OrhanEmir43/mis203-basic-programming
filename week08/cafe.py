CATEGORIES = ("coffee", "tea", "food")


class MenuItem:
    def __init__(self, code, name, category, price, stock):
        self.code = code
        self.name = name
        self.category = category
        self.price = float(price)
        self.stock = int(stock)

    def can_sell(self, quantity):
        return 1 <= quantity <= self.stock

    def sell(self, quantity):
        if self.can_sell(quantity):
            self.stock -= quantity
            return True
        return False

    def to_line(self):
        return f"{self.code}|{self.name}|{self.category}|{self.price:.2f}|{self.stock}"

    def __str__(self):
        return (
            f"{self.code:<5}{self.name:<15}{self.category:<8}"
            f"{self.price:>7.2f} TRY   stock: {self.stock}"
        )


class Order:
    def __init__(self, order_id, customer):
        self.order_id = order_id
        self.customer = customer
        self.lines = []

    def add(self, item, quantity):
        if item.sell(quantity):
            line_total = round(item.price * quantity, 2)
            self.lines.append((item.code, item.name, quantity, line_total))
            return True
        return False

    def subtotal(self):
        return round(sum(line[3] for line in self.lines), 2)

    def discount(self):
        sub = self.subtotal()
        if sub >= 300:
            return round(sub * 0.10, 2)
        return 0.0

    def total(self):
        return round(self.subtotal() - self.discount(), 2)

    def to_line(self):
        items_part = ",".join(f"{code}:{qty}" for code, _, qty, _ in self.lines)
        return f"{self.order_id}|{self.customer}|{items_part}|{self.total():.2f}"

    def receipt(self):
        output = [f"--- Order {self.order_id}: {self.customer} ---"]
        for _, name, qty, line_total in self.lines:
            left = f"{qty} x {name}"
            output.append(f"{left:<20}{line_total:>7.2f} TRY")
        output.append(f"Subtotal: {self.subtotal():.2f} TRY")
        output.append(f"Discount: {self.discount():.2f} TRY")
        output.append(f"Total: {self.total():.2f} TRY")
        return "\n".join(output)
