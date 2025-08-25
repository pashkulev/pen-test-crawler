from constants.constants import ENDPOINT_SEPARATOR
from services import file_service
from config.config import DOMAIN
from constants.constants import ENDPOINTS_FILE
from services import regex_extractor
from utils.endpoint_utils import has_forbidden_endpoint_prefixes

PARAMS = "params"
OK_STATUS = "Status Code: 200"
RESPONSE_STATUS_KEY = "response_status"

paths_dictionary = {}

def _contains_forbidden_prefix(path_tokens):
    if len(path_tokens) > 0:
        first_path = path_tokens[0]

        if has_forbidden_endpoint_prefixes(first_path):
            return True

    return False

def _received_domain(path_tokens):
    if len(path_tokens) == 0:
        return True
    elif len(path_tokens) == 1:
        return path_tokens[0] == "" or path_tokens[0] == ENDPOINT_SEPARATOR

    return False

def _process_path_tokens(path_tokens, domain, status_line):
    if _contains_forbidden_prefix(path_tokens):
        return

    if domain not in paths_dictionary:
        paths_dictionary[domain] = {}

    if _received_domain(path_tokens):
        if "/" not in paths_dictionary[domain]:
            paths_dictionary[domain]["/"] = {RESPONSE_STATUS_KEY: status_line}

        return

    last_token = path_tokens[len(path_tokens) - 1]
    current_node = paths_dictionary[domain]

    for path in path_tokens:
        params = []

        if path == last_token and path.find("?") != -1:
            path, params = path.split("?")
            params = params.split("&")

        if path not in current_node.keys():
            if path == last_token:
                current_node[path] = {RESPONSE_STATUS_KEY: status_line}
            else:
                current_node[path] = {}

        if len(params) > 0:
            if PARAMS not in current_node[path].keys():
                current_node[path][PARAMS] = []

            current_node[path][PARAMS].append(params)

        current_node = current_node[path]

def export_parsed_endpoints(path):
    endpoints_report = file_service.import_file_as_list(path, ENDPOINTS_FILE)
    print(f"Received a list of {len(endpoints_report)} lines to parse from report")

    index = 1

    while index < len(endpoints_report):
        url = endpoints_report[index].split()[1]
        status_text = endpoints_report[index + 1]
        url_tokens = url.split("/")
        path_tokens = url_tokens[3:]
        subdomain = regex_extractor.extract_subdomain(url)

        if subdomain:
            _process_path_tokens(path_tokens, subdomain, status_text)
        else:
            _process_path_tokens(path_tokens, DOMAIN, status_text)

        index += 3

    file_service.export_endpoints_report(paths_dictionary, path)
