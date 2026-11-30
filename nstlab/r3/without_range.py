def without_range(items, start, stop):
    r"""Return the list with the items from position start up to but not including stop removed."""
    return items[:start] + items[stop:]
