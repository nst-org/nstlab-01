def is_palindrome_word(s):
    """Return True if s reads the same forwards and backwards, ignoring upper/lower case."""
    t = s.lower()
    return t == t[::-1]
