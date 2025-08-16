from constants import LINE_SEPARATOR

def export_report(success_requests, error_requests):
    with open("report.txt", mode="w") as report:
        for url in success_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {url}\n" )
            report.write("Status Code: 200\n")

        for url in error_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {error_requests[url]["url"]}\n")
            report.write(f"Error: {error_requests[url]["error"]}\n")

def export_emails(emails):
    with open("found_emails.txt", mode="w") as emails_file:
        for email in emails:
            emails_file.write(email + "\n")
