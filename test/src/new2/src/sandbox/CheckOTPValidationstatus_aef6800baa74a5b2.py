def run():
    global slot_is_otp_validated
    global slot_is_otp_validated
    global slot_validate_otp_response
    global slot_validate_otp_response
    global slot_is_otp_validated
    global slot_otp_counter
    global slot_is_otp_validated
    global slot_otp_counter
    global slot_is_otp_validated
    slot_is_otp_validated = "no"
    error_code = get_value_of(xml_to_dict(slot_validate_otp_response),"StatusCode")
    error_description = get_value_of(xml_to_dict(slot_validate_otp_response),"StatusDescription")
    if error_code =="GTWOTP00000":
        slot_is_otp_validated = "yes"
    elif error_description == "OTP is not active":
        slot_is_otp_validated="inactive"
        slot_otp_counter += 1
    elif error_code == "GTWOTP00005":
        slot_is_otp_validated = "invalid"
        slot_otp_counter += 1
    else:
        slot_is_otp_validated = "failed"
