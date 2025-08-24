from services import regex_extractor, file_service
from config.config import DOMAIN

private_emails = []
company_emails = []

def export_emails(path):
    """Exports e-mails to a text file via file_service"""
    file_service.export_emails(private_emails, company_emails, path)

def _update_emails(new_emails):
    """Checks for each e-mail if it contains the domain, and then makes a check
    if it is already present in the private_emails or company_emails list accordingly.
     If the email is not present, it will be added"""
    found_private_emails = 0
    found_company_emails = 0

    for email in new_emails:
        if email.find(DOMAIN) == -1:
            if email not in private_emails:
                private_emails.append(email)
                found_private_emails += 1
        else:
            if email not in company_emails:
                company_emails.append(email)
                found_company_emails += 1

    if found_private_emails > 0:
        print(f"Found {found_private_emails} new private emails and added them to the list of emails!")
    else:
        print("No private emails found on this page!")

    if found_company_emails > 0:
        print(f"Found {found_company_emails} new company emails and added them to the list of emails!")
    else:
        print("No company emails found on this page!")

def find_emails(html):
    """Extracts all e-mails from the provided html via the regex_extractor and updates the emails list"""
    found_emails = regex_extractor.extract_emails(html)
    _update_emails(found_emails)