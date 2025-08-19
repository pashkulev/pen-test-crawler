from bs4 import BeautifulSoup
from collectors import endpoints_collector, email_collector, external_links_collector, wordlist_collector
from services import requester
from config.constants import LINE_SEPARATOR, INFO_LABEL
from config.config import BASE_URL
from utils.print_utils import print_info_line
from utils import timer

def export_results():
    endpoints_collector.export_endpoints()
    external_links_collector.export_external_links()
    email_collector.export_emails()
    wordlist_collector.export_wordlist()

def _extract_hrefs(html):
    soup = BeautifulSoup(html, "html.parser")
    hrefs = {a.get("href") for a in soup.find_all("a", href=True)}
    print(f"Found hrefs: {len(hrefs)}")

    return hrefs

def _handle_exception(exception, current_endpoint):
    print(f"An error occurred: {exception}\n{LINE_SEPARATOR}")
    url = requester.get_url(current_endpoint)

    endpoints_collector.add_endpoint(url, {
        "url": url,
        "error": exception
    })

def _get_crawled_results(endpoints):
    current_endpoint = endpoints[0]
    url, response = requester.send_request(current_endpoint)
    hrefs = _extract_hrefs(response.text)
    email_collector.find_emails(response.text)
    endpoints_collector.add_endpoint(url, {
        "response_status": 200,
        "found_hrefs": len(hrefs)
    })

    updated_endpoints = endpoints_collector.update_endpoints(endpoints, hrefs)
    return updated_endpoints

def _crawl_internally(endpoints):
    try:
        endpoints = _get_crawled_results(endpoints)
    except Exception as e:
        _handle_exception(e, endpoints[0])

    return endpoints[1:]

def crawl_recursively(endpoints):
    print(f"Received {len(endpoints)} endpoints in crawl_recursively() function...")

    if len(endpoints) == 0:
        export_results()
        return

    endpoints = _crawl_internally(endpoints)
    crawl_recursively(endpoints)

def crawl(endpoints):
    while len(endpoints) > 0:
        print(f"Received {len(endpoints)} endpoints in the current while loop iteration...")
        endpoints = _crawl_internally(endpoints)

    export_results()

def start_crawling():
    print_info_line("Start Crawling " + BASE_URL, INFO_LABEL)
    endpoints = ["/"]

    timer.start_timer()
    # crawler.crawl_recursively(endpoints)
    crawl(endpoints)
    timer.stop_timer()
