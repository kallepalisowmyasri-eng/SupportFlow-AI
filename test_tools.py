
from tools import lookup_order_status

# Test order IDs

print("===== ORDER STATUS CHECK =====")

print("ORD101:", lookup_order_status("ORD101"))

print("ORD102:", lookup_order_status("ORD102"))

print("ORD999:", lookup_order_status("ORD999"))
