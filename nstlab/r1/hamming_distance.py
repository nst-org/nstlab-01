def hamming_distance(a, b):
    """Return the number of positions at which a and b differ. They must have the same length or ValueError is raised."""
    if len(a) != len(b):
        raise ValueError("lengths differ")
    return sum(x != y for x, y in zip(a, b))
