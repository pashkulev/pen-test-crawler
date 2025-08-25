from parsers import html_parser
from services import file_service
from constants.constants import *

URL_COUNT_THRESHOLD = 10

parsed_forms = {}

def export_forms(path):
    file_service.export_forms(parsed_forms, path)

def get_initial_form(form_tag, url):
    return {
        HTML_KEY: str(form_tag),
        ACTION_ATTR: form_tag.get(ACTION_ATTR),
        METHOD_ATTR: form_tag.get(METHOD_ATTR),
        NAME_ATTR: form_tag.get(NAME_ATTR),
        ID_ATTR: form_tag.get(ID_ATTR),
        URL_KEY: [url]
    }

def get_form_key(current_form):
    form_key = current_form[HTML_KEY]

    if current_form[ACTION_ATTR]:
        form_action_tokens = current_form[ACTION_ATTR].split(PARAMS_SEPARATOR)
        form_key = form_action_tokens[0]

        if len(form_action_tokens) > 1:
            current_form[QUERY_PARAMS_KEY] = [form_action_tokens[1]]
    elif current_form[ID_ATTR]:
        form_key = current_form[ID_ATTR]

    return form_key

def extract_form_buttons(form_tag):
    form_buttons = form_tag.find_all(BUTTON_TAG)
    buttons = []

    for btn in form_buttons:
        btn_obj = {
            NAME_ATTR: btn.get(NAME_ATTR),
            ID_ATTR: btn.get(ID_ATTR),
            TYPE_ATTR: btn.get(TYPE_ATTR),
            TEXT_KEY: btn.get_text(strip=True)
        }

        buttons.append(btn_obj)

    return buttons

def extract_form_inputs(form_tag):
    form_input_tags = form_tag.find_all(INPUT_TAG)
    form_inputs = []

    for form_input_tag in form_input_tags:
        input_obj = {
            TYPE_ATTR: form_input_tag.get(TYPE_ATTR),
            NAME_ATTR: form_input_tag.get(NAME_ATTR),
            ID_ATTR: form_input_tag.get(ID_ATTR),
            VALUE_ATTR: form_input_tag.get(VALUE_ATTR),
        }

        form_inputs.append(input_obj)

    return form_inputs

def extract_form_labels(form_tag):
    form_label_tags = form_tag.find_all(LABEL_TAG)
    form_labels = []

    for form_label_tag in form_label_tags:
        form_labels.append(form_label_tag.get_text(strip=True))

    return form_labels

def find_forms(html, url):
    form_tags =  html_parser.extract_forms(html)
    found_forms_counter = 0

    for form_tag in form_tags:
        current_form = get_initial_form(form_tag, url)
        form_key = get_form_key(current_form)

        if form_key in parsed_forms:
            existing_form = parsed_forms[form_key]
            is_within_threshold = len(existing_form[URL_KEY]) <= URL_COUNT_THRESHOLD

            if existing_form[ACTION_ATTR]:
                action_tokens = existing_form[ACTION_ATTR].split(PARAMS_SEPARATOR)

                if len(action_tokens) > 1:
                    params = action_tokens[1]
                    if params not in existing_form[QUERY_PARAMS_KEY] and is_within_threshold:
                        existing_form[QUERY_PARAMS_KEY].append(params)
            if url not in existing_form[URL_KEY] and is_within_threshold:
                existing_form[URL_KEY].append(url)

            continue

        current_form[INPUT_TAG] = extract_form_inputs(form_tag)
        current_form[BUTTON_TAG] = extract_form_buttons(form_tag)
        current_form[LABEL_TAG] = extract_form_labels(form_tag)

        parsed_forms[form_key] = current_form
        found_forms_counter += 1

    if found_forms_counter > 0:
        print(f"Found {found_forms_counter} forms")
    else:
        print("No forms found")
