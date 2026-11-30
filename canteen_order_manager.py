orders = []

for i in range(1, 6):
    order = input(f"Enter order {i}: ")
    orders.append(order)

print("Original Orders:")
print(orders)

additional = input("Enter additional order: ")
orders.append(additional)

print("Updated Orders:")
print(orders)

priority = input("Enter priority order: ")
orders.insert(0, priority)

print("Updated Orders:")
print(orders)

search = input("Search for an order: ")

if search in orders:
    print(f"Number of Occurrences: {orders.count(search)}")
    print(f"First Index: {orders.index(search)}")
else:
    print("Order not found")

cancel = input("Enter order to cancel: ")
orders.remove(cancel)

print("Updated Orders:")
print(orders)

removed = orders.pop()

print(f"Last Order Removed: {removed}")

orders.sort()

print("===== FINAL ORDER REPORT =====")
print(f"Orders: {orders}")
print(f"Total Remaining Orders: {len(orders)}")