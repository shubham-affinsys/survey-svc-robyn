def run():
    global slot_pubsub_done_flag
    global slot_pubsub_done_flag
    global channel_id
    global slot_customer_type_internal
    global channel_code
    USER_TYPE_MAPPING = {
        "olduser":"ETB",
        "etb":"ETB",
        "unregistered":"UKN",
        "ntb":"NTB",
    }
    if ("slot_pubsub_done_flag" not in globals() and "slot_pubsub_done_flag" not in locals()) or not slot_pubsub_done_flag:
        publish_user_type(USER_TYPE_MAPPING.get(slot_customer_type_internal),channel_id,channel_code)
        slot_pubsub_done_flag = "done"
    
    else:
        print("User session already active")
