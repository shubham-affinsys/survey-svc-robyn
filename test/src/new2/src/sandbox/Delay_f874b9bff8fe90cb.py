def run():
    global slot_one_acc
    global slot_final_log_to_producer
    global slot_custom1
    global channel_id
    global IMAGE_TIME_DELAY
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_one_acc = None
    slot_final_log_to_producer = log_stage('Final Response', 'Goal Completed', None)
    slot_custom1 = 'EPP Booking'