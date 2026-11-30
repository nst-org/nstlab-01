def price_after_coupon(price, coupon):
    r"""Return the price after taking a flat coupon amount off, rounded to 2 decimals."""
    return round(float(price - coupon), 2)
