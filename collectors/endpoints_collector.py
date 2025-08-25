from services import file_service, requester
from utils.print_utils import print_info_line
from utils.endpoint_utils import has_forbidden_endpoint_prefixes, filter_endpoints
from collectors.external_links_collector import is_external_link, process_external_link
from collectors.file_collector import is_file, process_file_endpoint
from constants.constants import *

processed_endpoints = {}

def export_endpoints(target_path):
    """Exports all found endpoints to a file using file_service"""
    success_endpoints, error_endpoints = filter_endpoints(processed_endpoints)
    file_service.export_endpoints(success_endpoints, error_endpoints, target_path)

def add_endpoint(url, results):
    """Adds an endpoint to the processed endpoints"""
    processed_endpoints[url] = results

def contains_endpoint(endpoint):
    """Checks if the endpoint is already present within the processed endpoints collection"""
    return endpoint in processed_endpoints.keys()

def update_endpoints(endpoints, hrefs):
    """Updates current endpoint collection as well as the external links collection via the
    external_links_collector"""
    endpoints_counter = 0
    links_counter = 0

    for href in hrefs:
        if has_forbidden_endpoint_prefixes(href):
            continue

        url = requester.get_url(href)

        if is_external_link(url):
            if process_external_link(url):
                links_counter += 1
        elif url not in endpoints and url not in processed_endpoints:
            if is_file(url):
                process_file_endpoint(url)

            endpoints.append(url)
            endpoints_counter += 1

    print_info_line(f"Found {endpoints_counter} new endpoints and {links_counter} new external links.",
                    RESULT_LABEL)

    return endpoints
