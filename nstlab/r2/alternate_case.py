def alternate_case(s):
    r"""Alternate the case of letters starting with upper case: letters at even positions are upper case, at odd positions lower case.

    Examples:
        >>> alternate_case('python')
        'pYtHoN'
        >>> alternate_case('ab')
        'Ab'
    """
    return "".join(c.upper() if i % 2 == 0 else c.lower() for i, c in enumerate(s))
