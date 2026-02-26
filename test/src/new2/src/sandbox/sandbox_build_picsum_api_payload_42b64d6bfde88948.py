def run():
    global slot_display_reason_for_loan
    global slot_display_preffered_method
    global slot_picsum_clr_conf_rows
    global slot_display_reason_for_loan
    global slot_reason_for_loan
    global slot_reason_for_loan
    global slot_preffered_method
    global slot_display_reason_for_loan
    global slot_display_preffered_method
    global slot_loan_details
    global slot_reason_for_settlement
    slot_display_reason_for_loan = slot_reason_for_loan.replace("_"," ").title()
    if not slot_reason_for_loan == "other":
        slot_display_reason_for_loan += "<br>"+ slot_reason_for_settlement.replace("_"," ").title()
        
    slot_display_preffered_method = slot_preffered_method.replace("_"," ").title()
    
    slot_picsum_clr_conf_rows=[{"name":"Settlement Type:","value":"Personal Finance","bold":"True"},
            {"name":"Reason For the Settlement:","value":f"{slot_display_reason_for_loan}","bold":"True"},
            {"name":"Payment Method: ","value":f"{slot_display_preffered_method}","bold":"True"},
            {"name":"Finance Number: ","value":str(slot_loan_details["acc_num"]),"bold":"True"},
            {"name":"Processing Period:","value":"Up to 3 working days","bold":"True"}
    ]
    
    
