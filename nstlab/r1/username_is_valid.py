def username_is_valid(name):
    """Return True if name is 3-12 characters long and has only letters, digits or '_'."""
    return 3 <= len(name) <= 12 and all(c.isalnum() or c == "_" for c in name)
