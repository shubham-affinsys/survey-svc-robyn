def run():
    global slot_reinput
    global slot_epp_counter
    global slot_reinput
    global slot_epp_counter
    slot_reinput = "no"
    if slot_epp_counter == 0:
        slot_reinput = "yes"
    else:
        slot_epp_counter -= 1
