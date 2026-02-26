def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_picsum_rows
    global slot_picsum_clr_conf_rows
    global slot_create_case_id
    slot_picsum_clr_conf_rows = []
    
    slot_picsum_clr_conf_rows += [
        {"name": "Reference Number:", "value": f"{slot_create_case_id}", "bold": "True"},
    ]
    
    
    for k, v in slot_picsum_rows.items():
        slot_picsum_clr_conf_rows.append({"name": k, "value": v, "bold": "True"})
    
    
    
    
    slot_success_text = "Your request has been successfully submitted. A team member will contact you with updates."
