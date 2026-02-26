def run():
    global slot_txn_log_to_producer
    global channel_id
    global IMAGE_TIME_DELAY
    from datetime import datetime
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_txn_log_to_producer = log_stage('Final Response', 'Goal Completed', 'PF STL Referral Successfully Completed')
    # Sync check 2 jun
