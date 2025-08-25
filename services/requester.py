import requests
from config.config import DOMAIN
from collectors import external_links_collector

def is_domain(url):
    url_tokens = url.split("/")
    return url_tokens[2] == DOMAIN and len(url_tokens) == 3

def get_url(href_value, domain=DOMAIN):
    """
    - The function acts as a url builder based on the provided href_value parameter
    - External links or links starting with https:// are not processed and the href_value parameter
    becomes the actual URL
    - If the href_value starts with http, it will be replaced with https
    - If href_value starts with '/', it will be appended to the BASE URL
    - If href_value starts with '#', the BASE URL will be returned
    - For all other cases, BASE_URL, '/' and the href_value are concatenated to form the URL
    """
    base_url = "https://" + domain
    if external_links_collector.is_external_link(href_value):
        url = href_value
    else:
        if href_value.startswith("http"):
            if not href_value.startswith("https"):
                url = href_value.replace("http", "https")
            else:
                url = href_value
        elif href_value.startswith("/"):
            url = base_url + href_value
        elif href_value.startswith("#"):
            url = base_url
        else:
            url = base_url + '/' + href_value

    return url

def send_get_request(url):
    """
    The function sends a request to the provided URL.
    In case the status code is not 200 OK, an error is thrown which is handled by the calling function.
    If the request is successful, the function returns the response
    """
    print(f"Sending request to: {url}")
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    print(f"Status code: {response.status_code}")

    return response

def send_post_request(url, headers, data):
    try:
        print(f"Sending request to: {url}")
        response = requests.post(url, headers=headers, data=data)
        response.raise_for_status()
        print(response.status_code)
    except requests.exceptions.HTTPError as err:
        print(err)