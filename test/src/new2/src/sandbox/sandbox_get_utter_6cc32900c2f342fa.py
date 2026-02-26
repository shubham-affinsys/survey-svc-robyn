def run():
    global slot_liablity_letter_charge
    global slot_clr_payment_mode
    global slot_clr_acc_abort
    global slot_clr_payment_mode
    global slot_clr_payment_mode
    global slot_clr_payment_mode
    slot_liablity_letter_charge = customize_amount(max([float(i) for i in get_charges_by_schemeid(['948'])]))
    
    
    slot_clr_payment_mode = []
    if slot_clr_acc_abort == "no_accounts_found":
        slot_clr_payment_mode.append({"type":"payload","payload":"cash","title":"Cash"})
    
    else:
        slot_clr_payment_mode.append({"type":"payload","payload":"account","title":"Account"})
    
    slot_clr_payment_mode.append({"type":"payload","payload":"cancel","title":"Cancel"})
