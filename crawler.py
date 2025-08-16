from bs4 import BeautifulSoup
from constants import *
from print_utils import print_info_line
from regex_extractor import extract_emails
from request_manager import *

processed_endpoints = {}
external_links = []
emails = []

def filter_endpoints():
    success_dict = {}
    error_dict = {}

    for key in processed_endpoints.keys():
        if "response_status" in processed_endpoints[key].keys() and processed_endpoints[key]["response_status"] == 200:
            success_dict[key] = processed_endpoints[key]
        else:
            error_dict[key] = processed_endpoints[key]

    return success_dict, error_dict

def update_endpoints(endpoints, hrefs):
    endpoints_counter = 0
    links_counter = 0

    for href in hrefs:
        url = get_url(href)

        if is_external_link(href):
            if href not in external_links:
                external_links.append(href)
                links_counter += 1
        elif url not in endpoints and url not in processed_endpoints:
            endpoints.append(url)
            endpoints_counter += 1

    print_info_line(f"Found {endpoints_counter} new endpoints and {links_counter} new external links.")

    return endpoints

def update_emails(new_emails):
    found_mails_counter = 0

    for email in new_emails:
        if email not in emails:
            emails.append(email)
            found_mails_counter += 1

    if found_mails_counter > 0:
        print(f"Info: Found {found_mails_counter} new emails and added them to the list of emails!")
    else:
        print("Info: No emails found on this page!")

def extract_hrefs(html):
    soup = BeautifulSoup(html, "html.parser")
    hrefs = {a.get("href") for a in soup.find_all("a", href=True)}
    print(f"Found hrefs: {len(hrefs)}")

    return hrefs

def crawl_recursively(endpoints):
    print_info_line(f"Received {len(endpoints)} endpoints in crawl_recursively() function...")
    if len(endpoints) == 0:
        return

    current_endpoint = endpoints[0]
    if is_external_link(current_endpoint):
        if current_endpoint not in external_links:
            external_links.append(current_endpoint)

        endpoints = endpoints[1:]
    else:
        try:
            url, response = send_request(current_endpoint)
            hrefs = extract_hrefs(response.text)
            found_emails = extract_emails(response.text)
            update_emails(found_emails)
            processed_endpoints[url] = {
                "response_status": 200,
                "found_hrefs": len(hrefs)
            }

            endpoints = update_endpoints(endpoints[1:], hrefs)
        except Exception as e:
            print(f"An error occurred: {e}")
            url = get_url(current_endpoint)

            processed_endpoints[url] = {
                "url": url,
                "error": e
            }
            endpoints = endpoints[1:]

    print(LINE_SEPARATOR)

    # call the function recursively
    crawl_recursively(endpoints)

def crawl(endpoints):
    while len(endpoints) > 0:
        print_info_line(f"Received {len(endpoints)} endpoints in the current while loop iteration...")
        current_endpoint = endpoints[0]

        if is_external_link(current_endpoint):
            print(f"INFO: {current_endpoint} is an external link.")
            if current_endpoint not in external_links:
                external_links.append(current_endpoint)
                print(f"INFO: Adding external link: {current_endpoint}")
            else:
                print("INFO: External link already added.")
        else:
            try:
                url, response = send_request(current_endpoint)
                hrefs = extract_hrefs(response.text)
                found_emails = extract_emails(response.text)
                update_emails(found_emails)
                processed_endpoints[url] = {
                    "response_status": 200,
                    "found_hrefs": len(hrefs)
                }

                endpoints = update_endpoints(endpoints, hrefs)
            except Exception as e:
                print(f"An error occurred: {e}")
                url = get_url(current_endpoint)

                processed_endpoints[url] = {
                    "url": url,
                    "error": e
                }

        endpoints = endpoints[1:]
