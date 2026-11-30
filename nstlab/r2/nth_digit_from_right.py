def nth_digit_from_right(n, pos):
    r"""Return the digit at the given position counted from the right, starting at 0. A position beyond the number gives 0.

    Examples:
        >>> nth_digit_from_right(9512, 0)
        2
        >>> nth_digit_from_right(9512, 3)
        5
        >>> nth_digit_from_right(9512, 6)
        0
    """
    return abs(n) // 10 ** pos % 10
