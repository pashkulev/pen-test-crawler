from services import file_service, requester
from utils.print_utils import print_info_line
from utils.endpoint_utils import has_forbidden_endpoint_prefixes, filter_endpoints
from collectors.external_links_collector import is_external_link, process_external_link
from config.constants import *

processed_endpoints = {}

def export_endpoints():
    success_endpoints, error_endpoints = filter_endpoints(processed_endpoints)
    file_service.create_target_folder()
    file_service.export_endpoints(success_endpoints, error_endpoints)

def add_endpoint(url, results):
    processed_endpoints[url] = results

def update_endpoints(endpoints, hrefs):
    endpoints_counter = 0
    links_counter = 0

    for href in hrefs:
        if has_forbidden_endpoint_prefixes(href):
            continue

        url = requester.get_url(href)

        if is_external_link(href):
            if process_external_link(url):
                links_counter += 1
        elif url not in endpoints and url not in processed_endpoints:
            endpoints.append(url)
            endpoints_counter += 1

    print_info_line(f"Found {endpoints_counter} new endpoints and {links_counter} new external links.",
                    RESULT_LABEL)

    return endpoints
