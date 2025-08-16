from crawler import *
from print_utils import print_info_line
from file_manager import export_report, export_emails

def main():
    print_info_line("Start Crawling " + BASE_URL)
    endpoints = ["/"]
    crawl(endpoints)

    success_endpoints, error_endpoints = filter_endpoints()
    export_report(success_endpoints, error_endpoints)
    export_emails(emails)

# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    main()
