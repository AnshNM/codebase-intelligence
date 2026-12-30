import re


def extract_identifiers(query):
    pattern = (
        r"`([^`]+)`"
        r"|\b[A-Za-z_]\w*(?:\.[A-Za-z_]\w*)+\b"
        r"|\b[a-z]+(?:[A-Z][a-zA-Z0-9]*)+\b"
        r"|\b[a-zA-Z]+(?:_[a-zA-Z0-9]+)+\b"
    )

    identifiers = []

    for match in re.finditer(pattern, query):
        identifier = match.group(1) or match.group(0)

        if identifier not in identifiers:
            identifiers.append(identifier)

    return identifiers