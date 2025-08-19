from config.constants import LINE_SEPARATOR

def print_info_line(text, label):
    print(LINE_SEPARATOR)
    print(f"{label}: {text}")
    print(LINE_SEPARATOR)