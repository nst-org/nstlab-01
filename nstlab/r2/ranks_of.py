def ranks_of(nums):
    r"""Return the rank of each item, where the smallest item has rank 1 and equal items share a rank.

    Examples:
        >>> ranks_of([40, 10, 30, 10])
        [4, 1, 3, 1]
        >>> ranks_of([5])
        [1]
    """
    order = sorted(set(nums))
    return [order.index(x) + 1 for x in nums]
