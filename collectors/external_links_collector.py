from config.config import DOMAIN
from services import file_service

external_links = []

def export_external_links():
    file_service.export_external_links(external_links)

def process_external_link(url):
    if url not in external_links:
        external_links.append(url)
        return True

    return False

def is_external_link(link):
    if link.startswith("http"):
        if link.find("?") > 0:
            no_params_url = link.split("?")[0]
            return no_params_url.find(DOMAIN) == -1
        else:
            return link.find(DOMAIN) == -1

    return False
