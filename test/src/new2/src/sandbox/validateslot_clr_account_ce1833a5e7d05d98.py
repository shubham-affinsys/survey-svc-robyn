def run():
    global slot_clr_account
    global slot_reinput
    global slot_clr_account
    global slot_reinput
    global slot_clr_account
    global slot_clr_payment_mode
    slot_clr_account = slot_clr_account.lower()
    slot_reinput = "yes"
    
    if slot_clr_account in [x.get("payload").lower() for x in slot_clr_payment_mode]:
        slot_reinput = "no"
