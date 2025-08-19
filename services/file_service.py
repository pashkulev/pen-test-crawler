from config.constants import LINE_SEPARATOR
from config.config import DOMAIN
from pathlib import Path

def import_file_as_list(filename):
    file_path = f"targets/{DOMAIN}/{filename}"
    with open(file_path, mode="r") as file:
        return file.read().splitlines()

def _internal_export(collection, filename):
    file_path = f"targets/{DOMAIN}/{filename}"

    with open(file_path, mode="w") as output_file:
        for element in collection:
            output_file.write(element + "\n")

def create_target_folder():
    project_dir = Path(__file__).resolve().parent.parent
    target_dir = project_dir / "targets" / DOMAIN
    target_dir.mkdir(parents=True, exist_ok=True)

def export_endpoints(success_requests, error_requests):
    file_path = f"targets/{DOMAIN}/report.txt"

    with open(file_path, mode="w") as report:
        for url in success_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {url}\n" )
            report.write("Status Code: 200\n")

        for url in error_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {error_requests[url]["url"]}\n")
            report.write(f"Error: {error_requests[url]["error"]}\n")

def export_emails(emails):
    _internal_export(emails, "found_emails.txt")

def export_external_links(external_links):
    _internal_export(external_links, "external_links.txt")

def export_wordlist(wordlist):
    _internal_export(wordlist, "wordlist.txt")

def export_endpoints_report(endpoint_dictionary):
    print(len(endpoint_dictionary))
