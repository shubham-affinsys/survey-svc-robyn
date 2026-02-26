def run():
    global slot_reinput
    global slot_reason_letter
    global slot_reinput
    global slot_reason_offer_btn_list
    slot_reinput = "yes"
    
    if slot_reason_letter in [i.get("payload") for i in slot_reason_offer_btn_list]:
        slot_reinput = "no"
