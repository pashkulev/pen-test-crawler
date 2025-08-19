import time
from utils.print_utils import print_info_line
from config.constants import INFO_LABEL

start = 0
end = 0

def _print_time_running():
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

def start_timer():
    global start
    start = time.perf_counter()

def stop_timer():
    global end
    # time.sleep(123)
    end = time.perf_counter()
    _print_time_running()
