'''
🧪 Ejercicio A3 – Join en memoria tipo “SQL join”

Te dan dos listas que simulan tablas:
'''

users = [
    {"user_id": 1, "name": "Alice"},
    {"user_id": 2, "name": "Bob"},
    {"user_id": 3, "name": "Charlie"},
]

orders = [
    {"order_id": 10, "user_id": 1, "amount": 100},
    {"order_id": 11, "user_id": 1, "amount": 50},
    {"order_id": 12, "user_id": 2, "amount": 75},
]

'''
Implementa una funcion Que haga un LEFT JOIN de users con orders por user_id, y retorne registros tipo:
[
    {"user_id": 1, "name": "Alice",   "order_id": 10, "amount": 100},
    {"user_id": 1, "name": "Alice",   "order_id": 11, "amount": 50},
    {"user_id": 2, "name": "Bob",     "order_id": 12, "amount": 75},
    {"user_id": 3, "name": "Charlie", "order_id": None, "amount": None},
]

'''

from typing import List, Dict, Any

from typing import List, Dict, Any


def join_users_orders(users: List[Dict[str, Any]], orders: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    # 1. Indexar las órdenes por user_id
    orders_by_user = {}
    for order in orders:
        uid = order.get("user_id")
        if uid not in orders_by_user:
            orders_by_user[uid] = []
        orders_by_user[uid].append(order)

    result: List[Dict[str, Any]] = []

    # 2. LEFT JOIN: todos los users salen, tengan o no orders
    for user in users:
        uid = user.get("user_id")
        user_name = user.get("name")

        user_orders = orders_by_user.get(uid)

        if user_orders:
            # Tiene órdenes: una fila por cada order
            for order in user_orders:
                result.append({
                    "user_id": uid,
                    "name": user_name,
                    "order_id": order.get("order_id"),
                    "amount": order.get("amount"),
                })
        else:
            # No tiene órdenes: fila con order info en None
            result.append({
                "user_id": uid,
                "name": user_name,
                "order_id": None,
                "amount": None,
            })

    return result

print(join_users_orders(users, orders))