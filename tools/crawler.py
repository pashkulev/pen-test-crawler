from collectors import endpoints_collector
from collectors import email_collector
from collectors import js_collector
from collectors import file_collector
from collectors import forms_collector
from collectors import external_links_collector
from services import requester
from services import file_service
from parsers import html_parser
from parsers import endpoint_parser
from constants.constants import *
from config.config import *
from utils.print_utils import print_info_line, print_crawler_summary
from utils.endpoint_utils import is_part_of_exclude_list
from utils import timer

request_counter = 0

def _export_results():
    target_path = file_service.create_target_folder()
    endpoints_collector.export_endpoints(target_path)
    external_links_collector.export_external_links(target_path)
    email_collector.export_emails(target_path)
    # wordlist_collector.export_wordlist()
    js_collector.export_scripts(target_path)
    file_collector.export_file_endpoints(target_path)
    forms_collector.export_forms(target_path)
    endpoint_parser.export_parsed_endpoints(target_path)

def _handle_exception(exception, current_endpoint):
    global request_counter
    request_counter += 1

    print(f"An error occurred: {exception}\n{LINE_SEPARATOR}")
    url = requester.get_url(current_endpoint)

    endpoints_collector.add_endpoint(url, {
        "url": url,
        "error": exception
    })

def _get_crawled_results(endpoints):
    global request_counter
    current_endpoint = endpoints[0]
    url = requester.get_url(current_endpoint)

    if requester.is_domain(url) or is_part_of_exclude_list(url):
        return endpoints

    if not CRAWL_PARAMETERS_FLAG and url.find(PARAMS_SEPARATOR) != -1:
        url = url.split(PARAMS_SEPARATOR)[0]

        if endpoints_collector.contains_endpoint(url):
            print("Not crawling parameters, thus skipping current endpoint")
            print(LINE_SEPARATOR)
            return endpoints

    if not CRAWL_FILES_FLAG and file_collector.is_file(url):
        file_collector.process_file_endpoint(url)
        return endpoints

    response = requester.send_get_request(url)
    request_counter += 1

    hrefs = html_parser.extract_a_hrefs(response.text)
    email_collector.find_emails(response.text)
    js_collector.find_scripts(response.text, url)
    forms_collector.find_forms(response.content, url)
    endpoints_collector.add_endpoint(url, {
        "response_status": 200,
        "response_size": len(response.content),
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

def _crawl_recursively(endpoints):
    print(f"Received {len(endpoints)} endpoints in crawl_recursively() function...")

    if len(endpoints) == 0:
        _export_results()
        return

    endpoints = _crawl_internally(endpoints)
    _crawl_recursively(endpoints)

def _crawl(endpoints):
    while len(endpoints) > 0:
        print(f"Received {len(endpoints)} endpoints in the current while loop iteration...")
        endpoints = _crawl_internally(endpoints)

def start_crawling():
    print_info_line("Start Crawling " + DOMAIN, INFO_LABEL)
    endpoints = ["/"]

    timer.start_timer()
    # crawler.crawl_recursively(endpoints)
    _crawl(endpoints)
    start, end = timer.stop_timer()
    print_crawler_summary(start, end, request_counter)

    _export_results()
