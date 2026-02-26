def run():
    global slot_picsum_data
    global slot_picsum_data
    global slot_s_dict
    global slot_s_dict
    global slot_picsum_data
    global slot_picsum_data
    global slot_s_dict
    global slot_s_dict
    global slot_s_dict
    global slot_s_dict
    from datetime import datetime
    import json
    
    logo_links = {
        "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
        "home": MINIO_URL_INTERNAL + "/files/picsum_assets/home_finance.png",
        "auto": MINIO_URL_INTERNAL + "/files/picsum_assets/auto%20finance.png"
    }
    
    # creating picsum payload for submitted finances
    rows=[]
    logo=""
    slot_picsum_data = {}
    
    if len(slot_s_dict) == 1:
        # print("user has one loan...")
        loan_number = slot_s_dict[list(slot_s_dict.keys())[0]]
        # print(f'loan number: {loan_number} of type {type(loan_number)}')
        if loan_number['product_type'] == "Personal Finance":
            logo = logo_links["personal"]
        elif loan_number["product_type"] == "Auto Finance":
            logo = logo_links["auto"]
        else:
            logo = logo_links["home"]
    
        temp_date=loan_number['date'][:4] + loan_number['date'][4:6].lower() + loan_number['date'][6:] if loan_number['date'] else " "
        temp_amount=loan_number["amount"] if loan_number["amount"] else "0"
        #cd_symbol = "-"
        slot_picsum_data = {
            "title": "Submitted for approval",
            "logo": logo,
            "logo_title": loan_number['product_type'],
            "logo_subtitle1": "No: " + loan_number["acc_num"],
            "logo_subtitle2": "Due Date: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " ",
            "logo_subtitle3": "App ID: " + loan_number["reference_num"],
            "currency": loan_number['ccy'],
            "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
            "balance_type": "Installment Amount",
            "processing_charges": {
                "processing_currency": "AED",
                "processing_balance": customize_amount(len(slot_s_dict) * 105)
                  }
            }
    
    else:
        rows = []
    
        for k,v in slot_s_dict.items():
            temp_logo = ""
            if v['product_type'] == "Home Finance":
                temp_logo = logo_links["home"]
            elif v['product_type'] == "Personal Finance":
                temp_logo = logo_links["personal"]
            else:
                temp_logo = logo_links["auto"]
            temp_date=v['date'][:4] + v['date'][4:6].lower() + v['date'][6:] if v['date'] else " "
            temp_amount = v["amount"] if v['amount'] else "0"
            #cd_symbol = "-"
            rows.append({
                "logo": temp_logo,
                "logo_title": v['product_type'],
                "logo_subtitle1": "No: " + v["acc_num"],
                "logo_subtitle2": "Due Date: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " ",
                "logo_subtitle3": "App Id: " + v["reference_num"],
                "currency": v['ccy'],
                "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
                "balance_type": "Installment Amount"
                })
    
            slot_picsum_data = {
                "title": "Submitted for approval",
                "rows": rows,
                "processing_charges": {
                    "processing_currency": "AED",
                    "processing_balance": customize_amount(len(slot_s_dict) * 105)
                }
    
            }
    
        logger.debug("\n\n\nsubmitted finances picsum ==> ", slot_picsum_data)
