def run():
    global slot_abort
    global IMAGE_TIME_DELAY
    from datetime import datetime
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_abort = 'no'