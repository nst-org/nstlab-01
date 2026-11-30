def prev_in_circle(items, i):
    r"""Return the item before position i in the list, going to the end before the first item."""
    return items[(i - 1) % len(items)]
