def run():
    global slot_otp_is_generated
    global slot_otp_is_generated
    global slot_generate_otp_response
    slot_otp_is_generated = "no"
    if get_value_of(xml_to_dict(slot_generate_otp_response),"StatusCode")=="GTWOTP00000" :
        slot_otp_is_generated = "yes"
    
    
    """
    print("slot_generate_otp_request",slot_generate_otp_request)
    print("slot_generate_otp_response",slot_generate_otp_response)
    slot_otp_is_generated = "yes" #for dummy otp
    print("slot_otp_is_generated", slot_otp_is_generated)
    """
