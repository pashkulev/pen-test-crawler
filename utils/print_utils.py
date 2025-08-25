from constants.constants import LINE_SEPARATOR, INFO_LABEL

def print_info_line(text, label):
    print(LINE_SEPARATOR)
    print(f"{label}: {text}")
    print(LINE_SEPARATOR)

def print_crawler_summary(start, end, requests_count):
    seconds_running = round(end - start)

    if seconds_running < 60:
        print_info_line(f"It took {seconds_running} seconds to complete crawling!", INFO_LABEL)
    else:
        minutes_running = int(seconds_running / 60)
        remaining_seconds_running = seconds_running % 60

        if minutes_running < 60:
            print_info_line(f"It took {minutes_running} minutes and {remaining_seconds_running} seconds"
                            f" to complete crawling!", INFO_LABEL)
        else:
            hours_running = minutes_running / 60
            remaining_minutes_running = minutes_running % 60

            print_info_line(f"It took {hours_running}, hours, {remaining_minutes_running} minutes "
                            f"and {remaining_seconds_running} seconds to complete crawling!", INFO_LABEL)

    print_info_line(f"Made a total of {requests_count} requests!", INFO_LABEL)

def create_indentation_string(indent_value):
    indentation_string = ""
    for _ in range(indent_value):
        indentation_string += "\t"

    return indentation_string