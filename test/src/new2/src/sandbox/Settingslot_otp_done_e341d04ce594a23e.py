def run():
    global slot_abort
    global slot_second_instance
    global slot_otp_done
    if 'slot_second_instance' in locals():
        if slot_second_instance == "yes":
            slot_otp_done = "done"
    slot_abort = "yes"
    #slot_final_status = "Success"
