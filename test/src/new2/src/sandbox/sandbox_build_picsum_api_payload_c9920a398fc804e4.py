def run():
    global slot_pickup_type_picsum
    global slot_reason_letter_picsum
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_clr_acc_abort
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_pickup_type
    global slot_ll_customer_type
    global slot_pickup_type
    global slot_reason_letter
    global slot_create_case_id
    global slot_pickup_type_picsum
    global slot_user_selected_acc_num_liab
    global slot_org_type
    global slot_email
    global slot_reason_letter_picsum
    PICKUP_TYPE_MAPPING = {
        "non_stl_self_pick_up":"Self Pick Up - Branch",
        "stl_self_pick_up":"Self Pick Up - Solution<br>Hub",
        "non_stl_email":"Email",
        "stl_email":"Email"
    }
    
    slot_pickup_type_picsum = (
        PICKUP_TYPE_MAPPING.get("_".join([slot_ll_customer_type,slot_pickup_type]))
    )
    slot_reason_letter_picsum = slot_reason_letter.replace("_"," ").title()
    slot_picsum_clr_conf_rows =[]
    
    slot_picsum_clr_conf_rows += [
            {"name":"Reference Number:","value":f"{slot_create_case_id}","bold":"True"},
            {"name":"Address To:","value":f"{slot_org_type.title()}","bold":"True"},]
    
    slot_picsum_clr_conf_rows += [{"name":"Reason For The Request:","value":f"{slot_reason_letter_picsum.replace('_',' ').title()}","bold":"True"}, ]
        
    if slot_clr_acc_abort != "no_accounts_found":
            slot_picsum_clr_conf_rows += [{"name":"Charge Deducting From:","value":f"{slot_user_selected_acc_num_liab}","bold":"True"},]
    else:
            slot_picsum_clr_conf_rows += [{"name":"Charge Deducting From:","value":"Cash","bold":"True"},]
    
    slot_picsum_clr_conf_rows += [
            {"name":"Delivery Mode:","value":f"{slot_pickup_type_picsum}","bold":"True"}, ]
    
    
    if not slot_pickup_type == "self_pick_up":
            slot_picsum_clr_conf_rows += [{"name":"Email Id:","value":f"{mask_email_sr(slot_email)}","bold":"True"},]
            
    slot_picsum_clr_conf_rows += [{"name":"Processing period:","value":"Up to 7 working days","bold":"True"}
    ]
    
    
    slot_success_text = "Request will be issued within 7 working days, else someone from our team will contact you with the updates."
    
