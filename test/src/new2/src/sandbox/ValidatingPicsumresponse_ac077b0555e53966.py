def run():
    global slot_got_image
    global slot_af_offer_image_url
    global slot_image_url
    global slot_af_offer_image_base64
    global slot_got_image
    global picsum_res
    global picsum_res
    global slot_af_offer_image_url
    global slot_txn_log_to_producer
    global channel_id
    slot_got_image = "no"
    try:
        # print("image path is ",picsum_res)
        slot_af_offer_image_url=picsum_res['path']
        slot_image_url = picsum_res['path']
        print("before conversion.... ")
        slot_af_offer_image_base64 = image_b64_convert(slot_af_offer_image_url)
        print("after conversion.... ")
        # print(f"slot_image_url set: {slot_image_url}")
        slot_got_image = "yes"
    except Exception as e:
        # print("Exception : ", e)
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","Error in Image Generation")
        #slot_final_log_to_producer = log_stage("Final Response","System Aborted")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Transaction Failure: Image Generation API Failed")
