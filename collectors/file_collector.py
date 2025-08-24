from config.config import FILE_EXTENSIONS
from config.constants import LINE_SEPARATOR
from services import file_service
from services import regex_extractor

file_endpoints = []

def export_file_endpoints(path):
    file_service.export_file_endpoints(file_endpoints, path)

def is_file(endpoint):
    # for ext in FILE_EXTENSIONS:
    #     if endpoint.lower().endswith(ext):
    #         return True

    return regex_extractor.find_file_extension(endpoint)

def process_file_endpoint(file_endpoint):
    if file_endpoint not in file_endpoints:
        file_endpoints.append(file_endpoint)
        print("File endpoint added ...")
        print(LINE_SEPARATOR)
        return True

    return False