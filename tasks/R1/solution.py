"""客服报表历史实现。"""


class OrderRepository:
    def __init__(self, conn):
        self.db = conn

    def orders(self, shop, start, stop):
        rows = self.db.execute(
            "SELECT id, customer, placed, status FROM orders "
            "WHERE shop=? AND placed>=? AND placed<? ORDER BY placed, id",
            (shop, start, stop),
        )
        return [dict(zip(("id", "buyer", "time", "state"), row)) for row in rows]

    def customer_orders(self, shop, start, stop, customer):
        result = []
        for item in self.orders(shop, start, stop):
            if item["buyer"] == customer and item["state"] in ("paid", "shipped"):
                result.append(item.copy())
        return result

    def items(self, order_id):
        rows = self.db.execute(
            "SELECT sku, qty, price FROM lines WHERE order_id=?", (order_id,)
        )
        return [{"sku": sku, "n": n, "cents": price} for sku, n, price in rows]

    def refunds(self, order_id):
        return self.db.execute(
            "SELECT amount, state FROM refunds WHERE order_id=?", (order_id,)
        ).fetchall()


class Receipt:
    def __init__(self, repo, order):
        self.repo = repo
        self.key = order["id"]

    def original(self):
        return sum(x["n"] * x["cents"] for x in self.repo.items(self.key))

    def returned(self):
        return sum(value for value, status in self.repo.refunds(self.key) if status == "ok")

    def settled(self):
        return max(0, self.original() - self.returned())

    def products(self):
        return [x["sku"] for x in self.repo.items(self.key)]


class CustomerReport:
    def __init__(self, repo, shop, start, stop):
        self.repo = repo
        self.params = shop, start, stop

    def build(self, buyer):
        history = self.repo.customer_orders(*self.params, buyer)
        bills = [Receipt(self.repo, item) for item in history]
        codes = []
        for bill in bills:
            for code in bill.products():
                if code not in codes:
                    codes.append(code)
        return (
            buyer, len(bills), sum(b.original() for b in bills),
            sum(b.returned() for b in bills), sum(b.settled() for b in bills),
            len(codes), history[-1]["id"],
        )


def summarize(conn, shop, start, stop):
    repo = OrderRepository(conn)
    customers = []
    for order in repo.orders(shop, start, stop):
        if order["state"] in {"paid", "shipped"} and order["buyer"] not in customers:
            customers.append(order["buyer"])
    report = CustomerReport(repo, shop, start, stop)
    records = [report.build(customer) for customer in sorted(customers)]
    return sorted(records, key=lambda row: row[4], reverse=True)
