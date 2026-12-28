import stock
order_list = []
def add_order(name: str, count: int) -> bool:
    if not stock.take_from_stock(name, count):
        return False
    order_list.append({"name": name, "count": count})
    return True

def payment(order_list: list, items: list):
    total = 0 
    for order in order_list:
        item = stock.find_item(order["name"])
        if item is not None:
            total += item["price"] * order["count"]
    return total
