from config.config import DOMAIN
from constants.constants import INFO_LABEL
from services import file_service
from services import requester
from utils.print_utils import print_info_line

external_links = []

def export_external_links(path):
    """Exports all external links to a file via file_service"""
    file_service.export_external_links(filter_external_links(), path)

def process_external_link(url):
    """Adds the URL to the external_links list if not already present and returns True. If URL is present,
    False is returned"""
    if url not in external_links:
        external_links.append(url)
        return True

    return False

def is_external_link(link):
    """Returns True if a given link is external, False otherwise"""
    if link.startswith("http"):
        if link.find("?") > 0:
            no_params_url = link.split("?")[0]
            return no_params_url.find(DOMAIN) == -1
        else:
            return link.find(DOMAIN) == -1

    return False

def filter_external_links():
    """Use library similar to whois command to verify if tht DNS is valid"""
    print_info_line("Start validating external links", INFO_LABEL)

    valid_external_links = []
    invalid_external_links = []

    for ext_link in external_links:

        try:
            response = requester.send_get_request(ext_link)
            valid_external_links.append(f"{ext_link} -> {response.status_code}")
        except Exception as e:
            invalid_external_links.append(f"{ext_link} -> {e}")

    print(f"Found {len(valid_external_links)} valid external links and {len(invalid_external_links)} invalid.")

    return valid_external_links, invalid_external_links
