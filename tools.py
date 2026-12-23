
# Deterministic Tool: Order Status Lookup

ORDERS = {
    "ORD101": "Shipped",
    "ORD102": "Delivered",
    "ORD103": "Processing",
    "ORD104": "Cancelled"
}


def lookup_order_status(order_id: str) -> str:

    return ORDERS.get(order_id, "Order Not Found")
