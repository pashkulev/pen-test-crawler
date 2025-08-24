import re
from config.config import DOMAIN

_EMAIL_REGEX = r"[a-zA-Z0-9_\-.]+[^._\-]@[a-zA-Z0-9\-_]+[^.\-_]\.[a-z]{2,3}"
_SUBDOMAIN_REGEX_PATTERN = re.compile(r"^https://(?!www\.)([a-zA-Z0-9\-_.]+[^.]\." + re.escape(DOMAIN) + r")/?.*$")
_FILE_EXTENSION_REGEX = re.compile(r"^https://.+\.(?!php|html|com)[a-zA-Z]{2,4}$")

def extract_emails(html_content):
    """Find all unique emails on a web page by regular expression and return them as a list"""
    emails = re.findall(_EMAIL_REGEX, html_content)
    return list(dict.fromkeys(emails))

def extract_subdomain(url):
    """Searches for a subdomain within a given URL by compiled regular expression.
    Returns a subdomain if a match is found. Otherwise, an empty string is returned"""
    match = _SUBDOMAIN_REGEX_PATTERN.search(url)
    if match:
        return match.group(1)
    else:
        return ""

def find_file_extension(endpoint):
    match = _FILE_EXTENSION_REGEX.search(endpoint)
    return True if match else False
