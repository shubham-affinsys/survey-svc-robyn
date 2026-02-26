def run():
    global slot_image_url
    global slot_abort
    global slot_abort
    global slot_txn_log_to_producer
    global api_status_code
    global picsum_res
    global channel_id
    if str(api_status_code) in ["200", "201"]:
        slot_image_url=picsum_res['path']
        slot_abort = "no"
    else:
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Confirmation Image Generation API Failed" + f" :  {slot_sia_initiation_channel}")
    
    
