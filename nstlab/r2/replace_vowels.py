def replace_vowels(s, ch):
    r"""Replace every vowel with the given character.

    Examples:
        >>> replace_vowels('hello', '*')
        'h*llo'
        >>> replace_vowels('sky', '*')
        'sky'
    """
    return "".join(ch if c.lower() in "aeiou" else c for c in s)
