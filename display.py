
import orders
def show_items(items: list) -> None:
    for item in items:
        print(f"{item['name']}: {item['price']} NIS, {item['amount']} left")

def print_payment(order_list: list, total: int):
    if not orders.order_list:
        print("No orders yet")
        return
    for order in orders.order_list:
        print(f"{order["name"]} * {order["count"]}") 
    print(f"Total: {orders.payment} NIS")      