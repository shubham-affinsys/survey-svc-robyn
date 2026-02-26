def run():
    global slot_reinput
    global slot_reinput
    global slot_iban_selection
    global slot_iban_button_list
    slot_reinput = "yes"
    
    if slot_iban_selection.lower() in [x.get("payload").lower() for x in slot_iban_button_list]:
        slot_reinput = "no"
