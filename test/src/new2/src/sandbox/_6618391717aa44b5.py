def run():
    global slot_abort
    global slot_card_found
    global slot_abort
    global slot_msg
    slot_abort = "no"
    if slot_card_found == "no":
        slot_abort = "yes"
        slot_msg = "You don't have any cards or accounts"
    
