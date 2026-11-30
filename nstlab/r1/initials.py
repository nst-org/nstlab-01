def initials(name):
    """Return the upper-case initials of each name word, each followed by a dot."""
    return "".join(w[0].upper() + "." for w in name.split())
