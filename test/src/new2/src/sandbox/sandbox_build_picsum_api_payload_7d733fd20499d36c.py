def run():
    global slot_picsum_clr_conf_rows
    global slot_display_reason_for_loan
    global slot_display_preffered_method
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_display_reason_for_loan
    global slot_reason_for_loan
    global slot_reason_for_loan
    global slot_afes_prefered_payment
    global slot_display_reason_for_loan
    global slot_display_preffered_method
    global slot_create_case_id
    global slot_loan_details
    global slot_reason_for_settlement
    slot_picsum_clr_conf_rows = []
    
    slot_display_reason_for_loan = slot_reason_for_loan.replace("_"," ").title()
    if not slot_reason_for_loan == "other":
        slot_display_reason_for_loan += "<br>" + slot_reason_for_settlement.title().replace("_"," ")
    
    slot_display_preffered_method = slot_afes_prefered_payment.replace("_"," ").title()
    
    slot_picsum_clr_conf_rows=[{"name":"Settlement Type:","value":"Auto Finance","bold":"True"},
            {"name":"Reason For the Settlement:","value":f"{slot_display_reason_for_loan}","bold":"True"},
            {"name":"Payment Method: ","value":f"{slot_display_preffered_method}","bold":"True"},
            {"name":"Reference Number: ","value":f"{slot_create_case_id}","bold":"True"},
            {"name":"Finance Number: ","value":str(slot_loan_details["acc_num"]),"bold":"True"},
            {"name":"Processing Period:","value":"Up to 3 working days","bold":"True"}
    ]
    
    slot_success_text = "Request will be issued within 3 working days, else someone from our team will contact you with the updates."
    
