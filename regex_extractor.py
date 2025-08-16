import re

EMAIL_REGEX = r"[a-zA-Z0-9_\-.]+[^._\-]@[a-zA-Z0-9\-_]+[^.\-_]\.[a-z]{2,3}"

def extract_emails(html_content):
    emails = re.findall(EMAIL_REGEX, html_content)
    return list(dict.fromkeys(emails))
