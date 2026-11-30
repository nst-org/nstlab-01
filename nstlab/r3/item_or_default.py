def item_or_default(items, i, default):
    r"""Return the item at the given position, or the default when the position is outside the list."""
    return items[i] if i < len(items) else default
