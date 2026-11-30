def mask_email(s):
    """Hide the name part of an email except its first letter, using '*'. A one-letter name is left as it is."""
    name, _, domain = s.partition("@")
    return name[:1] + "*" * (len(name) - 1) + "@" + domain
