def add_new_orders(orders, new_orders):
    for order in new_orders:
        orders.append(order)


def process_orders(orders, num_to_process):
    num = min(num_to_process, len(orders))
    processed = orders[:num]
   
    orders[:] = orders[num:]   
    return processed


def cancel_order(orders, order_id):
    if order_id in orders:
        orders.remove(order_id)   
        return True
    return False


def manage_orders(initial_orders, new_orders_to_add, orders_to_process, order_to_cancel):
    current_orders = initial_orders[:]
    add_new_orders(current_orders, new_orders_to_add)
    cancel_order(current_orders, order_to_cancel)
    processed = process_orders(current_orders, orders_to_process)
    return current_orders, processed


initial = [101, 102, 103, 104]
new = [105, 106]
process_count = 3
cancel_id = 103

# When you call your function, you can receive the two returned lists like this:
final_state, processed = manage_orders(initial, new, process_count, cancel_id)


print('final_state: ', final_state)

print('processed: ', processed)

print('Original initial list (should be unchanged):',initial)