def run():
    global slot_otp_inactive
    global slot_correct_otp
    global slot_correct_otp
    global slot_validate_otp_response
    global slot_validate_otp_response
    global slot_otp_inactive
    #print("slot_validate_otp_response",slot_validate_otp_response)
    #print("slot_validate_otp_request",slot_validate_otp_request)
    slot_otp_inactive = "no"
    slot_correct_otp = "no"
    error_code = get_value_of(xml_to_dict(slot_validate_otp_response),"StatusCode")
    error_description = get_value_of(xml_to_dict(slot_validate_otp_response),"StatusDescription")
    if error_code =="GTWOTP00000":
        slot_correct_otp = "yes"
    elif error_description == "OTP is not active":
        slot_otp_inactive="yes"
