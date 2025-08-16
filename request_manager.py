import requests
from constants import BASE_URL, DOMAIN

def is_external_link(endpoint):
    if endpoint.startswith("http"):
        if endpoint.find("?") > 0:
            base_url = endpoint.split("?")[0]
            return base_url.find(DOMAIN) == -1
        else:
            return endpoint.find(DOMAIN) == -1

    return False

def get_url(href):
    if is_external_link(href):
        url = href
    else:
        if href.startswith("http"):
            if href.startswith('https://'):
                url = href
            else:
                url = href.replace("http", "https")
        elif href.startswith("/"):
            url = BASE_URL + href
        elif href.startswith("#"):
            url = BASE_URL
        else:
            url = BASE_URL + '/' + href

    return url

def send_request(href):
    url = get_url(href)
    print(f"Sending request to: {url}")
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    print(f"Status code: {response.status_code}")

    return url, response

