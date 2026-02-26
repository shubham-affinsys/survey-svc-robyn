def run():
    global slot_offer_not_interested_reason
    global slot_txn_log_to_producer
    global channel_id
    global slot_offer_not_interested_reason
    global slot_txn_log_to_producer
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    # print(f"slot_offer_not_interested_reason ===> {slot_offer_not_interested_reason}")
    if slot_offer_not_interested_reason == "low":
        #slot_final_log_to_producer = log_stage("Final Response","Offer Not Interested - Amount Is Too Low")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: Offer Not Interested - Amount Is Too Low")
    elif slot_offer_not_interested_reason == "had":
        #slot_final_log_to_producer = log_stage("Final Response","Offer Not Interested – Already Had Finance")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: Offer Not Interested - Already Had Finance")
    else:
        #slot_final_log_to_producer = log_stage("Final Response","Offer Not Interested - No Longer Required")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: Offer Not Interested - No Longer Required")
    
