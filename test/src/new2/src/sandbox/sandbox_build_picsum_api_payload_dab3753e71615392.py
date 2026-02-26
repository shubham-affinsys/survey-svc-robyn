def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_FullName
    global slot_email
    global slot_loan_number
    global slot_loan_details
    slot_picsum_clr_conf_rows = []
    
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
    ]
    
