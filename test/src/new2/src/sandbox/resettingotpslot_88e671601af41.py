def run():
    global slot_otp_done
    global slot_otp_done
    global slot_second_instance
    global slot_second_instance
    global slot_second_instance
    try:
        if slot_otp_done:
            slot_second_instance = "yes"
        else:
            slot_second_instance = None
    except NameError as e:
        slot_second_instance = "yes"
    slot_otp_done = None
