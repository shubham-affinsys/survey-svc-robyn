def run():
    global slot_otp_done
    global slot_valid_session
    global slot_get_customer_info_response
    global slot_faq_menu
    global channel_id
    clear_slots(channel_id)
    slot_otp_done = None
    slot_valid_session = None
    slot_get_customer_info_response = None
    slot_faq_menu = None
