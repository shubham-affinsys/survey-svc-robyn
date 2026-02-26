def run():
    global slot_abort
    global slot_acc_card
    global slot_msg
    global slot_abort
    global slot_dispute_type
    global slot_card_found
    global slot_abort
    global slot_msg
    global slot_card_found
    global slot_acc_found
    slot_abort = "no"
    if slot_dispute_type == "card_payment" and (slot_card_found == "no"):
        slot_msg = "You don't have any cards"
        slot_abort = "yes"
    
    elif (slot_card_found == "no") and (slot_acc_found == "no"):
        slot_abort = "yes"
        slot_msg = "You don't have any cards or accounts"
    
    slot_acc_card = ""
