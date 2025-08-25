from bs4 import BeautifulSoup
from constants.constants import *

SOUP_PARSER = "html.parser"

def extract_a_hrefs(html):
    soup = BeautifulSoup(html, SOUP_PARSER)
    hrefs = {a.get(HREF_ATTR) for a in soup.find_all(A_TAG, href=True)}
    print(f"Found hrefs: {len(hrefs)}")

    return hrefs

def extract_scripts(html):
    soup = BeautifulSoup(html, SOUP_PARSER)
    script_tags = soup.find_all(SCRIPT_TAG)

    script_src_collection = []
    inline_script_collection = []

    for script_tag in script_tags:
        if script_tag.get(SRC_ATTR):
            script_src_collection.append(script_tag[SRC_ATTR])
        elif script_tag.string:
            inline_script_collection.append(script_tag.string.strip())

    return script_src_collection, inline_script_collection

def extract_forms(html):
    soup = BeautifulSoup(html, SOUP_PARSER)
    return soup.find_all(FORM_TAG)
