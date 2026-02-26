def run():
    global slot_reinput
    global slot_reinput
    global slot_selected_bank
    global slot_banks_button_list
    slot_reinput = "yes"
    
    if slot_selected_bank.lower() in [x.get("payload").lower() for x in slot_banks_button_list]:
        slot_reinput = "no"
