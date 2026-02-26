def run():
    global slot_picsum_data
    global slot_picsum_data
    global slot_picsum_data
    global slot_a_dict
    global slot_a_dict
    global slot_approved_reference_num
    global slot_requestID
    global slot_picsum_data
    global slot_a_dict
    global slot_a_dict
    global slot_a_dict
    global slot_a_dict
    from datetime import datetime
    import json
    
    logo_links = {
        "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
        "home": MINIO_URL_INTERNAL + "/files/picsum_assets/home_finance.png",
        "auto": MINIO_URL_INTERNAL + "/files/picsum_assets/auto%20finance.png"
    }
    
    # creating picsum payload for approved finances
    slot_picsum_data = {}
    if len(slot_a_dict) == 1:
        # print("user has one loan...")
        loan_number = slot_a_dict[list(slot_a_dict.keys())[0]]
        # print(f'loan number: {loan_number} of type {type(loan_number)}')
        if loan_number['product_type'] == "Personal Finance":
            logo = logo_links["personal"]
        elif loan_number["product_type"] == "Auto Finance":
            logo = logo_links["auto"]
        else:
            logo = logo_links["home"]
    
        slot_picsum_data = {
            "success_message":"Your request for this EMI deferment is approved.",
            "logo": logo,
            "logo_title": loan_number['product_type'],
            "logo_subtitle": "No: " + loan_number["acc_num"],
            "currency":"AED",
            "amount": customize_amount(loan_number["amount"]),
            "amount_decimal": ".00",
            "amount_subtitle":"Installment amount",
            "reference_no": slot_approved_reference_num,
            "processing_charges": {
                "fee_title": "Deferment Processing Charges",
                "processing_currency": "AED",
                "processing_balance": f'{float(len(slot_a_dict) * 105):,.2f}'
                }
            }
    else:
        rows = []
    
        for k,v in slot_a_dict.items():
            temp_logo = ""
            if v['product_type'] == "Home Finance":
                temp_logo = logo_links["home"]
            elif v['product_type'] == "Personal Finance":
                temp_logo = logo_links["personal"]
            else:
                temp_logo = logo_links["auto"]
    
            temp_amount = v["amount"] if v['amount'] else "0"
    
            rows.append({
                "logo": temp_logo,
                "logo_title": v['product_type'],
                "logo_subtitle": "No: " + v["acc_num"],
                "currency":"AED",
                "amount": customize_amount(v["amount"]),
                "amount_decimal": ".00",
                "amount_subtitle":"Installment amount"
                })
    
        slot_picsum_data = {
            "success_message":"Your request for this EMI deferment is approved.",
            "rows": rows,
            "reference_no": slot_requestID,
            "processing_charges": {
                "fee_title": "Deferment Processing Charges",
                "processing_currency": "AED",
                "processing_balance": f'{float(len(slot_a_dict) * 105):,.2f}'
                }
            }
    
    
        logger.debug("\n\n\nApproved finances picsum ==> ", slot_picsum_data)
