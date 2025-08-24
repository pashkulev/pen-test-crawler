import time

start = 0
end = 0

def start_timer():
    global start
    start = time.perf_counter()

def stop_timer():
    global end
    # time.sleep(123)
    end = time.perf_counter()

    return start, end
