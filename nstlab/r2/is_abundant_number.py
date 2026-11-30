def is_abundant_number(n):
    r"""Return True if the sum of the proper divisors of n (all divisors except n) is bigger than n.

    Examples:
        >>> is_abundant_number(12)
        False
        >>> is_abundant_number(10)
        False
    """
    return sum(d for d in range(1, n) if n % d == 0) > n
