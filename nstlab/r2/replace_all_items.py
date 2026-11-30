def replace_all_items(items, old, new):
    r"""Replace every item equal to old with new and return the new list.

    Examples:
        >>> replace_all_items([1, 2, 1], 1, 9)
        [9, 2, 1]
        >>> replace_all_items([1], 5, 6)
        [1]
    """
    return [new if x == old else x for x in items]
