def run():
    global slot_create_case_id
    global slot_reference_number
    global slot_email
    global slot_email_before_otp
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_create_case_id
    global slot_FullName
    global slot_email
    global slot_loan_number
    global slot_loan_details
    
    slot_create_case_id = slot_reference_number
    slot_email = slot_email_before_otp
    
    slot_picsum_clr_conf_rows=[]
    
    slot_picsum_clr_conf_rows += [{"name":"Reference Number:","value":f"{slot_create_case_id}","bold":"True"},]
    
    slot_picsum_clr_conf_rows += [
        {"name": "Service type:", "value": "Auto Finance Trade Letter", "bold": "True"},
        {"name": "Finance Type:", "value": "Auto Finance", "bold": "True"},
        {"name": "Customer Name:", "value": f"{slot_FullName}", "bold": "True"},
        {"name": "Murabaha Number:", "value": f"{slot_loan_number.upper()}", "bold": "True"},
        {"name": "Outstanding Amount:", "value": f"AED {customize_amount(slot_loan_details['amount'])}", "bold": "True"},
        {"name": "Car Details:", "value": "Auto Finance Trade Letter", "bold": "True"},
        {"name": "Chassis number:", "value": "Auto Finance Trade Letter", "bold": "True"},
        {"name": "IBAN for Payment:", "value": "Auto Finance Trade Letter", "bold": "True"},
        {"name": "Email ID :", "value": f"{slot_email}", "bold": "True"},
         {"name":"Processing Period:","value":"Up to 3 working days","bold":"True"}
        ]
    
    slot_success_text = "Requested letter has been sent to your registered Email ID"
    
    
