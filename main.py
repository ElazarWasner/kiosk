import display
import orders
import stock



def show_menu() -> None:
    print()
    print("1. Show items")
    print("2. New order")
    print("3. Show receipt")
    print("0. Exit")
def main() -> None:
    while True:
        show_menu()
        choice = input("Choose: ")
        if choice == "1":
            display.show_items(stock.items)
        elif choice == "2":
            name = input("Item: ")
            count = int(input("How many? "))
            if orders.add_order(name, count):
                print("Order added")
        elif choice == "3":
            total = orders.payment(orders.order_list, stock.items)
            display.print_payment(orders.order_list, total)        
        elif choice == "0":
                print("Bye")
                break
        else:
            print("Invalid choice")
main()
