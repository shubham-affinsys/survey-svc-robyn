def run():
    global slot_financeInformation
    global slot_image_title
    global slot_deferment_charges
    global slot_deferment_charges
    global slot_image_title
    global slot_rows
    global slot_message
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_financeInformation
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_selected_finances
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_user_acc_dict
    for k in list(slot_user_acc_dict): slot_user_acc_dict.pop(k) if k not in slot_selected_finances else None
    
    slot_financeInformation = [
        info for info in slot_financeInformation 
        if info.get('contractReferenceNumber') in slot_user_acc_dict
    ]
    
    logger.debug("Updated finances : ", slot_user_acc_dict)
    
    from datetime import datetime
    logo_links = {
        "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
        "home": MINIO_URL_INTERNAL + "/files/picsum_assets/home_finance.png",
        "auto": MINIO_URL_INTERNAL + "/files/picsum_assets/auto%20finance.png"
    }
    
    slot_image_title = ""
    
    import json
    slot_deferment_charges = 0
    
    rows=[]
    message = ""
    logo=""
    if len(slot_user_acc_dict) == 1:
        # print("user has one loan...")
        loan_number = slot_user_acc_dict[list(slot_user_acc_dict.keys())[0]]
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
        rows = [
            {
                "logo": logo,
                "logo_title": loan_number['product_type'],
                "logo_subtitle1": "No: " + loan_number["acc_num"],
                "logo_subtitle2": "Due Date: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " ",
                # "logo_subtitle3": "Start Date: " + datetime.strptime(loan_number["start_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "currency": loan_number['ccy'],
                "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
                "balance_type": "Installment Amount"
            }
        ]
        # print(rows)
        message = "Due date for your " + loan_number['product_type'] + " account " + loan_number["acc_num"] + " is " + loan_number['date'] + " and due amount is " + loan_number['ccy'] + " " + loan_number["amount"]
    else:
        rows = []
    
        for k,v in slot_user_acc_dict.items():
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
                # "logo_subtitle3": "Start Date: " + datetime.strptime(v["start_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "currency": v['ccy'],
                "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
                "balance_type": "Installment Amount"
                })
            message += "Due date for your " + v['product_type'] + " account " + v["acc_num"] + " is " + v['date'] + " and due amount is " + v['ccy'] + " " + v["amount"] + "\n\n"
    
    slot_deferment_charges = customize_amount(len(slot_user_acc_dict) * 105)
    
    slot_image_title = "Summary"
    slot_rows = rows
    slot_message = message
