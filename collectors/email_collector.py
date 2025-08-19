from services import regex_extractor, file_service

emails = []

def export_emails():
    file_service.export_emails(emails)

def _update_emails(new_emails):
    found_mails_counter = 0

    for email in new_emails:
        if email not in emails:
            emails.append(email)
            found_mails_counter += 1

    if found_mails_counter > 0:
        print(f"Info: Found {found_mails_counter} new emails and added them to the list of emails!")
    else:
        print("Info: No emails found on this page!")

def find_emails(html):
    found_emails = regex_extractor.extract_emails(html)
    _update_emails(found_emails)