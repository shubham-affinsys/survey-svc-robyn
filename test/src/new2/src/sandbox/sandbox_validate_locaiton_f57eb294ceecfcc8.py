def run():
    global slot_reinput
    global slot_reinput
    global slot_atm_type
    global slot_btn_list
    slot_reinput = "yes"
    
    if slot_atm_type.lower() in [x.get("payload").lower() for x in slot_btn_list]:
        slot_reinput = "no"
