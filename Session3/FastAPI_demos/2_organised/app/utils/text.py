# Utils: small general tools, with nothing specific to prices or to HTTP.
def clean_name(name: str) -> str:
    """Remove the spaces at both ends and put the name in lower case: " Rice " becomes "rice"."""
    return name.strip().lower()
