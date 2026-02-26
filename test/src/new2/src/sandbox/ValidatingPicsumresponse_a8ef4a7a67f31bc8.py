def run():
    global slot_got_image
    global slot_image_url
    global slot_got_image
    global slot_txn_log_to_producer
    global picsum_res
    global channel_id
    global slot_txn_log_to_producer
    global channel_id
    slot_got_image = "no"
    try:
        # print("image path is ",picsum_res)
        slot_image_url=picsum_res['path']
        # print(f"slot_image_url set: {slot_image_url}")
        slot_got_image = "yes"
        slot_txn_log_to_producer = log_stage("Final Response","Goal Completed","Personal Finance Successfully Completed")    
    except Exception as e:
        # print("Exception : ", e)
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Error in Image Generation")
        #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Image Generation API Failed")    
