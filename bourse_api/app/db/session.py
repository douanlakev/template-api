"""
database session
"""


def capital(country: str) -> str | None:
    """
    _summary_

    Args:
        country (str): _description_

    Returns:
        str | None: _description_
    """
    if country == "England":
        return "London"
    elif country == "France":
        return "Paris"
    elif country == "Poland":
        return "Warsaw"
    elif country == "Romania":
        return "Bucharest"
    elif country == "Spain":
        return "Madrid"
    elif country == "Thailand":
        return "Bangkok"
    else:
        return None


def capital_fm(country: str) -> str | None:
    """
    _summary_

    Args:
        country (str): _description_

    Returns:
        str | None: _description_
    """
    capitals = {
        "England": "London",
        "France": "Paris",
        "Poland": "Warsaw",
        "Romania": "Bucharest",
        "Spain": "Madrid",
        "Thailand": "Bangkok",
    }
    return capitals.get(country)
