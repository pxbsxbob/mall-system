"""mall-system 优惠券计算模块"""
from decimal import Decimal, ROUND_HALF_UP

MAX_DISCOUNT = 150.0  # 单笔订单最大优惠金额（采用 PM 风控上限）


def calculate_coupon(amount, coupon_type="full_reduction", threshold=0, discount=0):
    """计算优惠券抵扣后的应付金额。"""
    amt = Decimal(str(amount))
    if amt <= 0:
        raise ValueError("订单金额必须大于0")
    if coupon_type == "full_reduction":
        th, dis = Decimal(str(threshold)), Decimal(str(discount))
        if amt < th:
            return amt
        return amt - min(dis, Decimal(str(MAX_DISCOUNT)))
    if coupon_type == "discount":
        rate = Decimal(str(discount))
        pay = amt * rate / Decimal("10")
        return max(pay, amt - Decimal(str(MAX_DISCOUNT)))
    return amt
