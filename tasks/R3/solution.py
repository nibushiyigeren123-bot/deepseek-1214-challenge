"""Legacy warehouse service. A transaction runs on detached table snapshots."""


def export_table(table):
    return [(key, table[key]) for key in table]


def find_row(table, key):
    for name, value in export_table(table):
        if name == key:
            return value
    return None


def publish(table, snapshot):
    for key, _ in export_table(table):
        if key not in snapshot:
            del table[key]
    for key, value in snapshot.items():
        table[key] = value


class Warehouse:
    def __init__(self, stock, orders):
        self.stock = dict(export_table(stock))
        self.orders = dict(export_table(orders))

    def reserve(self, oid, lines):
        if find_row(self.orders, oid) is not None:
            return 'EXISTS'
        if not lines or any(q <= 0 for _, q in lines):
            return 'INVALID'
        for sku, _ in lines:
            if find_row(self.stock, sku) is None:
                return 'UNKNOWN'
        summary = []
        for sku in sorted(set(k for k, _ in lines)):
            amount = sum(q for k, q in lines if k == sku)
            if find_row(self.stock, sku) < amount:
                return 'SHORT'
            summary.append((sku, amount))
        for sku, qty in summary:
            self.stock[sku] -= qty
        self.orders[oid] = tuple(summary)

    def close(self, oid, refund):
        items = find_row(self.orders, oid)
        if items is None:
            return 'MISSING'
        if refund:
            for sku, qty in items:
                self.stock[sku] = find_row(self.stock, sku) + qty
        del self.orders[oid]

    def run(self, event):
        kind, oid = event[:2]
        if kind == 'hold':
            return self.reserve(oid, event[2])
        return self.close(oid, kind == 'cancel')


def apply(stock, orders, receipts, batch_id, events):
    history = dict(export_table(receipts))
    previous = find_row(history, batch_id)
    if previous is not None:
        if previous == events:
            return 'REPLAY', -1
        return 'CONFLICT', -1

    work = Warehouse(stock, orders)
    for i, event in enumerate(events):
        # Per-event isolation inherited from the old single-order endpoint.
        attempt = Warehouse(work.stock, work.orders)
        error = attempt.run(event)
        if error:
            return error, i
        work = attempt

    history[batch_id] = events
    publish(stock, work.stock)
    publish(orders, work.orders)
    publish(receipts, history)
    return 'OK', -1
