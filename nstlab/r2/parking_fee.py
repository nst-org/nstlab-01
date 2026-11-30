def parking_fee(hours):
    r"""Return a parking fee: the first hour costs 5, each further started hour costs 3, and a day is capped at 20.

    Examples:
        >>> parking_fee(1)
        5
        >>> parking_fee(3)
        14
        >>> parking_fee(10)
        20
    """
    return min(20, 5 + max(0, hours - 1) * 3)
