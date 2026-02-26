def run():
    global slot_etb_docs_msg2
    global slot_customer_etb_type
    global slot_ll_customer_type
    global slot_customer_type_core
    global slot_etb_docs_msg2
    global slot_iban
    global slot_acc_iban_number
    global slot_accountType
    global slot_customer_etb_type
    global slot_etb_docs_msg2
    global slot_etb_docs_msg2
    global slot_customer_type_core
    global slot_ll_customer_type
    global slot_acc_type
    slot_etb_docs_msg2 = ""
    
    slot_customer_etb_type = slot_ll_customer_type
    
    if slot_customer_type_core == "ntb":
        slot_etb_docs_msg2 = "*. Emirates ID*\n*. Passport*\n*. Salary Account IBAN Number*\n*. Dealer quotation for the car*"
    
    else:
        if slot_customer_etb_type in ["non_stl", "no_casa"]:
            slot_etb_docs_msg2 = "*. Salary Account IBAN Number*\n*. Dealer quotation for the car*"
        else:
            slot_etb_docs_msg2 = "*. Dealer quotation for the car*"
    
    
    # print(f"slot_etb_docs_msg2 from sandbox --> {slot_etb_docs_msg2}")
    # print("slot_customer_type_core --> ", slot_customer_type_core)
    # print("slot_ll_customer_type --> ", slot_ll_customer_type)
    
    
    if slot_customer_type_core == "etb" and slot_ll_customer_type == "stl":
        slot_iban = slot_acc_iban_number
        slot_accountType = "SAVING" if slot_acc_type[:2] == "SA" else "CURRENT"
