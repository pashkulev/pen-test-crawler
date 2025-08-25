from constants.constants import *
from config.config import DOMAIN, CRAWL_PARAMETERS_FLAG
from pathlib import Path
from datetime import datetime

from parsers.html_parser import INPUT_TAG

RESPONSE_STATUS = "response_status"
RESPONSE_SIZE = "response_size"
TARGETS_FOLDER = "targets"
DATE_TIME_FORMAT = "%Y%m%d_%H%M"

def _handle_response_status_key(path_dictionary, base_url, report_file, path_list):
    if RESPONSE_STATUS in path_dictionary.keys():
        response_status = path_dictionary[RESPONSE_STATUS]
        full_url = f"{base_url}{ENDPOINT_SEPARATOR.join(path_list)}"
        report_file.write(f"URL: {full_url}, {response_status}\n")
        del path_dictionary[RESPONSE_STATUS]

    return path_dictionary

def _create_target_path(base_path, target_path):
    target_path = base_path / target_path
    target_path.mkdir(exist_ok=True, parents=True)

    return target_path

def import_file_as_list(path, filename):
    file_path = path / "endpoints" / filename
    with open(file_path, mode="r") as file:
        return file.read().splitlines()

def _internal_export(collection, filename, path):
    file_path = path / filename

    with file_path.open(mode="w") as output_file:
        for element in collection:
            output_file.write(element + "\n")

def create_target_folder():
    project_dir = Path(__file__).resolve().parent.parent
    timestamp = datetime.now().strftime(DATE_TIME_FORMAT)
    target_dir = project_dir / TARGETS_FOLDER / DOMAIN / timestamp
    target_dir.mkdir(parents=True, exist_ok=True)

    return target_dir

def export_endpoints(success_requests, error_requests, path):
    target_dir = _create_target_path(path, "endpoints")
    file_path = target_dir / ENDPOINTS_FILE

    with file_path.open(mode="w") as report:
        for url in success_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {url}\n" )
            report.write(f"Status Code: 200\n")
            # report.write(f"Response Size: {success_requests[url][RESPONSE_SIZE]}\n")

        for url in error_requests.keys():
            report.write(LINE_SEPARATOR + "\n")
            report.write(f"URL: {error_requests[url]["url"]}\n")
            report.write(f"Error: {error_requests[url]["error"]}\n")

def export_emails(private_emails, company_emails, path):
    target_path = _create_target_path(path, "emails")
    _internal_export(private_emails, PRIVATE_EMAILS_FILE, target_path)
    _internal_export(company_emails, COMPANY_EMAILS_FILE, target_path)

def export_external_links(external_links, path):
    target_path = _create_target_path(path, "ext_links")
    _internal_export(external_links[0], VALID_EXTERNAL_LINKS_FILE, target_path)
    _internal_export(external_links[1], INVALID_EXTERNAL_LINKS_FILE, target_path)

def export_wordlist(wordlist, path):
    target_path = _create_target_path(path, "wordlist")
    _internal_export(wordlist, WORDLIST_FILE, target_path)

def traverse_endpoint_dictionary(endpoint_dictionary, base_url, report_file, paths=None):
    if paths is None:
        paths = []

    endpoint_dictionary = _handle_response_status_key(endpoint_dictionary, base_url, report_file, paths)

    for key, value in sorted(endpoint_dictionary.items()):
        if not CRAWL_PARAMETERS_FLAG and key == QUERY_PARAMS_KEY:
            continue

        current_path = paths + [key]

        if len(value.keys()) == 1 and RESPONSE_STATUS in value.keys():
            if not key.startswith(ENDPOINT_SEPARATOR) and not base_url.endswith(ENDPOINT_SEPARATOR):
                base_url += ENDPOINT_SEPARATOR

            full_url = f"{base_url}{ENDPOINT_SEPARATOR.join(current_path)}"
            report_file.write(f"URL: {full_url}, {value[RESPONSE_STATUS]}\n")
        else:
            # Recurse into the nested dictionary
            traverse_endpoint_dictionary(value, base_url, report_file, current_path)

def export_endpoints_report(endpoint_dictionary, path):
    target_dir = path / "endpoints"
    subdomains = sorted(endpoint_dictionary.keys())

    for subdomain in subdomains:
        dir_path = target_dir / subdomain
        dir_path.mkdir(parents=True, exist_ok=True)

        file_path = dir_path / ENDPOINTS_REPORT
        with file_path.open(mode="w") as report:
            report.write(LINE_SEPARATOR + "\n")
            report.write(subdomain + "\n")
            report.write(LINE_SEPARATOR + "\n")

            traverse_endpoint_dictionary(endpoint_dictionary=endpoint_dictionary[subdomain],
                                         base_url=f"https://{subdomain}",
                                         report_file=report)

def export_scripts(scripts, script_sources, script_dictionary, path):
    scripts_path = _create_target_path(path, "scripts")

    # export script sources
    _internal_export(script_sources, SCRIPT_SOURCES_FILE, scripts_path)

    # export inline scripts
    exported_scripts = {}

    for url in scripts.keys():
        inline_scripts = scripts[url]
        for inline_script in inline_scripts:
            if inline_script not in exported_scripts.keys():
                exported_scripts[inline_script] = [url]
            elif url not in exported_scripts[inline_script]:
                exported_scripts[inline_script].append(url)

    script_index = 1
    for key in exported_scripts.keys():
        url_list = exported_scripts[key]

        script_file_path = scripts_path / f"script_{script_index}.js"
        with script_file_path.open(mode="w") as script_file:
            script_file.write("// The script is used at the following urls\n")

            for url in url_list:
                script_file.write(f"// {url}\n")

            script_file.write(key)

    # export scripts by URL
    # scripts_by_url_file_path = f"targets/{DOMAIN}/{SCRIPTS_BY_URL_REPORT}"
    # with open(scripts_by_url_file_path, mode="w") as report:
    #     for url in script_dictionary.keys():
    #         report.write(LINE_SEPARATOR + "\n")
    #         report.write("URL: " + url + "\n")
    #         report.write(LINE_SEPARATOR + "\n")
    #
    #         sources = script_dictionary[url]["sources"]
    #         report.write("Script Sources:" + "\n")
    #         for script_src in sources:
    #             report.write("\t" + script_src + "\n")
    #
    #         report.write(LINE_SEPARATOR + "\n")
    #         report.write("Scripts:\n")
    #         report.write(LINE_SEPARATOR + "\n")
    #
    #         scripts = script_dictionary[url]["scripts"]
    #         for script in scripts:
    #             report.write(script + "\n")
    #             report.write(LINE_SEPARATOR + "\n")

def export_file_endpoints(file_endpoints, path):
    target_path = _create_target_path(path, "files")
    _internal_export(file_endpoints, FILE_ENDPOINTS_FILE, target_path)

def export_forms(forms, path):
    target_path = _create_target_path(path, "forms")
    form_index = 1

    for form_key in forms.keys():
        if form_key.find("<") != -1:
            filename = f"form_{form_index}.txt"
            form_index += 1
        else:
            filename = form_key.replace(ENDPOINT_SEPARATOR, UNDERSCORE) + ".txt"

        file_path = target_path / filename
        with file_path.open(mode="w") as forms_file:

            forms_file.write(LINE_SEPARATOR + "\n")
            forms_file.write(filename + "\n")
            forms_file.write(LINE_SEPARATOR + "\n")

            current_form = forms[form_key]

            for key in current_form.keys():
                if key == INPUT_TAG:
                    form_inputs = current_form[INPUT_TAG]
                    forms_file.write(DASH_SEPARATOR)
                    forms_file.write("Form Inputs:\n")
                    forms_file.write(DASH_SEPARATOR)

                    for input_obj in form_inputs:
                        for input_key in input_obj:
                            if input_obj[input_key]:
                                forms_file.write(f"\t{input_key} = {input_obj[input_key]}\n")

                        forms_file.write(DASH_SEPARATOR)
                elif key == BUTTON_TAG:
                    form_buttons = current_form[BUTTON_TAG]

                    forms_file.write(DASH_SEPARATOR)
                    forms_file.write("Form Buttons:\n")
                    forms_file.write(DASH_SEPARATOR)

                    for btn_obj in form_buttons:
                        for btn_key in btn_obj.keys():
                            if btn_obj[btn_key]:
                                forms_file.write(f"\t{btn_key} = {btn_obj[btn_key]}\n")

                        forms_file.write(DASH_SEPARATOR)
                elif key == LABEL_TAG:
                    form_labels = current_form[LABEL_TAG]
                    forms_file.write(DASH_SEPARATOR)
                    forms_file.write("Form Labels:\n")
                    forms_file.write(DASH_SEPARATOR)

                    for label in form_labels:
                        forms_file.write(f"\t{label}\n")
                elif key == HTML_KEY:
                    forms_file.write("HTML" + "\n")
                    forms_file.write(DASH_SEPARATOR)
                    forms_file.write(f"{current_form[key]}\n")
                    forms_file.write(DASH_SEPARATOR)
                elif key == URL_KEY:
                    forms_file.write(DASH_SEPARATOR)
                    forms_file.write("The Form is found at the following URLs:\n")

                    for url in current_form[URL_KEY]:
                        forms_file.write(f"\t{url}\n")

                    forms_file.write(DASH_SEPARATOR)
                elif key == QUERY_PARAMS_KEY:
                    forms_file.write("Query Params:" + "\n")
                    for params in current_form[QUERY_PARAMS_KEY]:
                        forms_file.write(f"\t{params}\n")
                else:
                    if current_form[key]:
                        forms_file.write(f"{key} = {current_form[key]}\n")
                        forms_file.write(DASH_SEPARATOR)
