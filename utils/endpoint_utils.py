from config.config import FORBIDDEN_ENDPOINT_PREFIXES

def filter_endpoints(processed_endpoints):
    success_dict = {}
    error_dict = {}

    for key in processed_endpoints.keys():
        if "response_status" in processed_endpoints[key].keys() and processed_endpoints[key]["response_status"] == 200:
            success_dict[key] = processed_endpoints[key]
        else:
            error_dict[key] = processed_endpoints[key]

    return success_dict, error_dict


def has_forbidden_endpoint_prefixes(href):
    for prefix in FORBIDDEN_ENDPOINT_PREFIXES:
        if href.startswith(prefix):
            return True

    return False