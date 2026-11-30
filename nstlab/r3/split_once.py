def split_once(s, sep):
    r"""Split the text at the first separator into a (before, after) pair."""
    a, b = s.split(sep, 1)
    return (a, b)
