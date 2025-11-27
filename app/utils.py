import re
from string import digits, ascii_letters
from secrets import choice

ALPHABET = digits + ascii_letters 

def generate_short_link(len: int = 6) -> str:
    return ''.join(choice(ALPHABET) for i in range(len))

def url_checker(url: str) -> bool:
    # Regular expression for URL validation
    # This regex covers common URL patterns including http/https, domain, port, path, query, and fragment.
    regex = re.compile(
        r'^(?:http|ftp)s?://'  # http:// or https://
        r'(?:(?:[A-Z0-9](?:[A-Z0-9-]{0,61}[A-Z0-9])?\.)+(?:[A-Z]{2,6}\.?|[A-Z0-9-]{2,}\.?)|'  # domain...
        r'localhost|'  # localhost...
        r'\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3})'  # ...or ip
        r'(?::\d+)?'  # optional port
        r'(?:/?|[/?]\S+)$', re.IGNORECASE)
    return re.match(regex, url) is not None

