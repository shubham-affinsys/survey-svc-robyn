def run():
    global slot_original_message_subscribe
    global original_message
    global slot_original_message_subscribe
    global slot_choice_subscribe
    if "slot_choice_subscribe" in locals() and slot_choice_subscribe != None:
        slot_original_message_subscribe = "Hi"
    
    slot_original_message_subscribe = original_message
