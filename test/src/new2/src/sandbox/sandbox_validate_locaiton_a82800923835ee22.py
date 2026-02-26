def run():
    global slot_reinput
    global slot_reinput
    global slot_selected_epp
    global slot_epp_button_list
    slot_reinput = "yes"
    
    if slot_selected_epp.lower() in [x.get("payload").lower() for x in slot_epp_button_list]:
        slot_reinput = "no"
