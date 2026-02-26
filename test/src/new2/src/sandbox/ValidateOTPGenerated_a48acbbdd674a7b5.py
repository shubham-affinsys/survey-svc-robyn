def run():
    global slot_otp_is_generated
    global slot_is_otp_validated
    global slot_otp_counter
    global slot_otp_is_generated
    global slot_otp_is_generated
    global slot_generate_otp_response
    global slot_generate_otp_response
    slot_otp_is_generated = "no"
    slot_is_otp_validated = "no"
    slot_otp_counter = 0
    if get_value_of(xml_to_dict(slot_generate_otp_response),"StatusCode")=="GTWOTP00000":
        slot_otp_is_generated = "yes"
    elif get_value_of(xml_to_dict(slot_generate_otp_response),"StatusCode")=="GTWRESFAIL9":
        slot_otp_is_generated = "count_exceeded"
    
    """
    print("slot_generate_otp_request",slot_generate_otp_request)
    print("slot_generate_otp_response",slot_generate_otp_response)
    slot_otp_is_generated = "yes" #for dummy otp
    print("slot_otp_is_generated", slot_otp_is_generated)
    """
