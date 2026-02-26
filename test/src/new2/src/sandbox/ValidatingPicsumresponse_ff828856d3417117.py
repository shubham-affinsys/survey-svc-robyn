def run():
    global slot_got_image
    global slot_affimage_avg_url
    global slot_got_image
    global picsum_res
    global slot_txn_log_to_producer
    global channel_id
    slot_got_image = "no"
    try:
        # print("image path is ",picsum_res)
        slot_affimage_avg_url=picsum_res['path']
        # print(f"slot_image_url set: {slot_image_url}")
        slot_got_image = "yes"
    except Exception as e:
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Affordability Image Generation API Failed")
        # print("Exception : ", e)
        #slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
