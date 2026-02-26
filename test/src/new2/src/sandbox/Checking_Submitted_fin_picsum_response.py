def run():
    global slot_image_url
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    if str(api_status_code) in ["200", "201"]:
        slot_image_url=picsum_res['result']
        slot_abort = "no"
    else:
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Final Submitted Image Generation Failed")
