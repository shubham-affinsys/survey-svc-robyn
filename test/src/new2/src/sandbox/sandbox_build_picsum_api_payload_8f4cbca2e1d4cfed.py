def run():
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_customer_type_core
    global slot_picsum_clr_conf_rows
    global slot_lead_ref_id
    global slot_company_name
    global slot_email
    global slot_monthly_income
    global slot_lead_product_type
    global slot_mobile_number
    global slot_first_name
    global slot_last_name
    slot_picsum_clr_conf_rows = []
    
    
    
    
    slot_picsum_clr_conf_rows += [
        {"name": "Reference Number:", "value": f"{slot_lead_ref_id}", "bold": "True"},
        {"name": "First Name:", "value": f"{slot_first_name.title()}", "bold": "True"},
        {"name": "Last Name:", "value": f"{slot_last_name.title()}", "bold": "True"},
        {"name": "Company Name:", "value": f"{slot_company_name}", "bold": "True"},]
    
    if slot_customer_type_core == "ntb":
        slot_picsum_clr_conf_rows += [
            {"name": "Mobile Number:", "value": f"{slot_mobile_number}", "bold": "True"},
        ]
    
    
    slot_picsum_clr_conf_rows += [{"name": "Email Address:", "value": f"{slot_email}", "bold": "True"},
        {"name": "Monthly Income:", "value": f"{slot_monthly_income}", "bold": "True"},
        {"name": "Product Type:", "value": f"{slot_lead_product_type}", "bold": "True"},
    ]
    
    
    slot_success_text = "Your enquiry has been successfully submitted. Our team will get in touch with you shortly."
    
