import re


def clean_price(value):

    if not value:
        return None
    return int(value.replace(" ", ""))


def clean_int(value):
    """
    '1' -> 1
    """
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def clean_text(value):

    if not value:
        return None
    return re.sub(r"\s+", " ", value.replace("\xa0", " ")).strip()
