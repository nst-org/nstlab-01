def is_harshad_number(n):
    r"""Return True if the number can be divided by the sum of its own digits (a Harshad number).

    Examples:
        >>> is_harshad_number(18)
        True
        >>> is_harshad_number(19)
        True
    """
    return n > 0 and n % sum(int(c) for c in str(n)) == 0
