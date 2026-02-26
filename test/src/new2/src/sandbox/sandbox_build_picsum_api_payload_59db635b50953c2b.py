def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_pickup_type
    global slot_pickup_type_API
    global slot_pickup_type_picsum
    global slot_pickup_type_API
    global slot_issued_to
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_issued_to
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_issued_to
    global slot_pickup_type_picsum
    global slot_clr_acc_abort
    global slot_clr_account
    global slot_pickup_type
    global slot_org_type
    global slot_pickup_type_picsum
    global slot_pickup_type_picsum
    global slot_org_type
    global slot_create_case_id
    global slot_pickup_type_picsum
    global slot_pickup_type
    global slot_user_selected_acc_num_liab
    global slot_selected_bank
    global slot_email
    global slot_reason_letter
    global slot_ll_solution_hub
    slot_picsum_clr_conf_rows = []
    
    
    # Pickup type
    
    if slot_pickup_type == "self_pick_up":
        if slot_issued_to == "financial_institutions":
            slot_pickup_type_picsum = "Self Pick Up - Solution<br>Hub"
    
        else:
            if slot_org_type == "others":
                slot_pickup_type_picsum = "Self Pick Up - Solution<br>Hub"
            else:
                slot_pickup_type_picsum = "Self Pick Up - Branch"
    
        slot_pickup_type_API = "Self Pick Up"
    else:
        slot_pickup_type_picsum = slot_pickup_type.replace("_", " ").title()
        slot_pickup_type_API = "Email"
    
    ##############
    
    address_to = ""
    if slot_issued_to == "financial_institutions":
        # address_to = "financial_institutions".replace("_", " ").title()
        address_to = ' '.join([i if i.isupper() else i.title() for i in slot_selected_bank.split('_')])
    else:
        address_to = slot_org_type.title()
    
    slot_picsum_clr_conf_rows += [
        {"name": "Reference Number:", "value": f"{slot_create_case_id}", "bold": "True"},
        {"name": "Address To:", "value": f"{address_to}", "bold": "True"},
    ]
    
    
    slot_picsum_clr_conf_rows += [
        {
            "name": "Reason For the Letter:",
            "value": f"{slot_reason_letter.replace('_',' ').title().replace('~',' ')}",
            "bold": "True",
        },
    ]
    if slot_clr_acc_abort != "no_accounts_found" and slot_clr_account != "cash" :
        slot_picsum_clr_conf_rows += [
            {
                "name": "Charge Deducting From:",
                "value": f"{slot_user_selected_acc_num_liab}",
                "bold": "True",
            },
        ]
    else:
        slot_picsum_clr_conf_rows += [
            {
                "name": "Charge Deducting From:",
                "value": f"Cash",
                "bold": "True",
            },
        ]
    
    
    slot_picsum_clr_conf_rows += [
        {"name": "Delivery Mode:", "value": f"{slot_pickup_type_picsum}", "bold": "True"},
    ]
    
    if slot_issued_to == "financial_institutions":
        slot_picsum_clr_conf_rows += [
            {
                "name": "Solution Hub Location:",
                "value": f"{' '.join([i if i.isupper() else i.title() for i in slot_ll_solution_hub.split('_')])}",
                "bold": "True",
            },
        ]
    
    if not slot_pickup_type == "self_pick_up":
        slot_picsum_clr_conf_rows += [
            {"name": "Email Id:", "value": f"{mask_email_sr(slot_email)}", "bold": "True"},
        ]
    
    
    slot_picsum_clr_conf_rows += [
        {"name": "Processing Period:", "value": "Up to 7 working days", "bold": "True"},
    ]
    
    slot_success_text = "Request will be issued within 7 working days, else someone from our team will contact you with the updates."
    
