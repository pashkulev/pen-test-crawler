import requests
from config.config import BASE_URL
from collectors import external_links_collector

def get_url(href_value):
    if external_links_collector.is_external_link(href_value) or href_value.startswith('https://'):
        url = href_value
    else:
        if href_value.startswith("http"):
            url = href_value.replace("http", "https")
        elif href_value.startswith("/"):
            url = BASE_URL + href_value
        elif href_value.startswith("#"):
            url = BASE_URL
        else:
            url = BASE_URL + '/' + href_value

    return url

def send_request(href):
    url = get_url(href)
    print(f"Sending request to: {url}")
    response = requests.get(url, timeout=3)
    response.raise_for_status()
    print(f"Status code: {response.status_code}")

    return url, response
