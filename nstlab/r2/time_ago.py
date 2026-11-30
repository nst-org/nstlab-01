def time_ago(seconds):
    r"""Say how long ago something was: under 60 seconds 'just now', then minutes, then hours, then days.

    Examples:
        >>> time_ago(30)
        'just now'
        >>> time_ago(120)
        '2 hours ago'
        >>> time_ago(7200)
        '2 hours ago'
        >>> time_ago(172800)
        '2 days ago'
    """
    if seconds < 60:
        return "just now"
    if seconds < 3600:
        return f"{seconds // 60} minutes ago"
    if seconds < 86400:
        return f"{seconds // 3600} hours ago"
    return f"{seconds // 86400} days ago"
