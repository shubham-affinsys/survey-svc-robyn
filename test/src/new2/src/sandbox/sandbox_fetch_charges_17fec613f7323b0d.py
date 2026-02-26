def run():
    global slot_user_possible_scheme_codes
    global slot_user_possible_scheme_codes
    global slot_user_possible_charges
    global slot_liablity_letter_charge
    global slot_clr_payment_mode
    global slot_user_has_credit_card
    global slot_user_has_personal_finance
    global slot_user_has_auto_finance
    global slot_user_possible_scheme_codes
    global slot_user_possible_scheme_codes
    global slot_user_possible_charges
    global slot_clr_acc_abort
    global slot_issued_to
    global slot_clr_payment_mode
    global slot_user_possible_scheme_codes
    global slot_user_possible_scheme_codes
    global slot_user_possible_scheme_codes
    global slot_clr_payment_mode
    global slot_clr_payment_mode
    global slot_user_possible_charges
    global slot_clr_payment_mode
    slot_user_possible_scheme_codes = []
    
    if slot_user_has_credit_card == "yes":
        slot_user_possible_scheme_codes.append(
            get_env_or_default("SR_CC_SCHEME_CODE", "900")
        )
    
    if slot_user_has_personal_finance == "yes":
        slot_user_possible_scheme_codes.append(
            get_env_or_default("SR_PF_SCHEME_CODE", "700")
        )
    
    if slot_user_has_auto_finance == "yes":
        slot_user_possible_scheme_codes.append(
            get_env_or_default("SR_AF_SCHEME_CODE", "707")
        )
    
    slot_user_possible_scheme_codes = slot_user_possible_scheme_codes or [
        get_env_or_default("SR_AF_SCHEME_CODE", "707"),
        get_env_or_default("SR_PF_SCHEME_CODE", "700"),
        get_env_or_default("SR_CC_SCHEME_CODE", "900"),
    ]
    slot_user_possible_charges = get_charges_by_schemeid(slot_user_possible_scheme_codes)
    
    print(slot_user_possible_charges)
    
    slot_liablity_letter_charge = customize_amount(max([float(i) for i in slot_user_possible_charges]))
    
    
    
    
    
    slot_clr_payment_mode = []
    
    if slot_clr_acc_abort != "no_accounts_found":
        slot_clr_payment_mode.append({"type":"payload","payload":"account","title":"Account"})
        if slot_issued_to == "financial_institutions":
            slot_clr_payment_mode.append({"type":"payload","payload":"cash","title":"Cash"})
    
    else:
        slot_clr_payment_mode.append({"type":"payload","payload":"cash","title":"Cash"})
    
    
    slot_clr_payment_mode.append({"type":"payload","payload":"cancel","title":"Cancel"})
    
    
    
    
