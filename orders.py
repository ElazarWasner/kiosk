import stock 
order_list = []
def add_order(name: str, count: int) -> bool:
    if not stock.take_from_stock(name, count):
        return False
    order_list.append({"name": name, "count": count})
    return True
def cancel_last_order(): 
    if not order_list:
        return None 
    last_order = order_list.pop()
    stock.return_to_stock(last_order['name'],last_order['count'])
    return last_order

   