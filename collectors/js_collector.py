from parsers import html_parser
from services import file_service

scripts = {}
script_sources = []
scripts_by_url = {}

def export_scripts(path):
    file_service.export_scripts(scripts, script_sources, scripts_by_url, path)

def _get_new_script_sources(src_collection):
    """Used internally only to populate data from source to target collection, when data is not present
    within the target collection. Returns the newly added items"""
    new_script_sources = []

    for script in src_collection:
        if script not in script_sources:
            script_sources.append(script)
            new_script_sources.append(script)

    return new_script_sources

def add_script(script_collection, url):
    if len(script_collection) > 0:
        scripts[url] = script_collection

def find_scripts(html, url):
    """Finds all script tags within html page and processes them"""
    src_collection, script_collection = html_parser.extract_scripts(html)

    new_sources = _get_new_script_sources(src_collection)
    print(f"Found {len(new_sources)} new script sources out of {len(src_collection)}.")

    add_script(script_collection, url)
    # print(f"Found {len(new_scripts)} new inline scripts.")

    scripts_by_url[url] = {
        "sources": src_collection,
        "scripts": script_collection
    }


