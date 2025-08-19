import re
from config.config import DOMAIN

_EMAIL_REGEX = r"[a-zA-Z0-9_\-.]+[^._\-]@[a-zA-Z0-9\-_]+[^.\-_]\.[a-z]{2,3}"
_SUBDOMAIN_REGEX_PATTERN = re.compile(r"^https://(?!www\.)([a-zA-Z0-9\-_.]+[^.]\." + re.escape(DOMAIN) + r")/?.*$")

def extract_emails(html_content):
    emails = re.findall(_EMAIL_REGEX, html_content)
    return list(dict.fromkeys(emails))

def extract_subdomain(url):
    match = _SUBDOMAIN_REGEX_PATTERN.search(url)
    if match:
        return match.group(1)
    else:
        return ""
