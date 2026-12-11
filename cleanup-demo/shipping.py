import math


def calculate_shipping(order_total,remote_area=False):
    shipping_fee=0 if order_total >= 50_000 else 3_000
    if remote_area:
        shipping_fee+=3_000
    return shipping_fee
