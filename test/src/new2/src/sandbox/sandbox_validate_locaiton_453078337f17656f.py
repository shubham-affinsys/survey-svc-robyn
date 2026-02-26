def run():
    global slot_reinput
    global slot_reinput
    global slot_dispute_type
    global slot_btn_list
    slot_reinput = "yes"
    
    if slot_dispute_type.lower() in [x.get("payload").lower() for x in slot_btn_list]:
        slot_reinput = "no"
