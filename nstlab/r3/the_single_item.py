def the_single_item(items):
    r"""Return the item that occurs exactly once, assuming there is exactly one such item."""
    once = [x for x in items if items.count(x) == 1]
    return once[0]
