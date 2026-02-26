def run():
    global slot_rows
    global slot_message
    global slot_loan_type
    global slot_user_acc_dict
    global slot_user_acc_dict
    global slot_loan_details
    global slot_user_acc_dict
    global slot_loan_type
    global slot_user_acc_dict
    from datetime import datetime
    logo_links = {
        "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
        "home": MINIO_URL_INTERNAL + "/files/picsum_assets/home_finance.png",
        "auto": MINIO_URL_INTERNAL + "/files/picsum_assets/auto%20finance.png"
    }
    import json
    # print(f"User selected loan type =========> {slot_user_loan_type}")
    # print(f"User Loans ====> {slot_user_acc_dict}")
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
        slot_loan_details["logo"] = logo
        temp_date=loan_number['date'][:4] + loan_number['date'][4:6].lower() + loan_number['date'][6:] if loan_number['date'] else " "
        temp_amount=loan_number["amount"] if loan_number["amount"] else "0"
        #cd_symbol = "-"
        rows = [
            {
                "logo": logo,
                "logo_title": loan_number['product_type'],
                "logo_subtitle1": "Due on: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " "   ,
                "logo_subtitle2": "Outstanding Amt: " + loan_number['ccy'] + " " + f'{float(loan_number["outstanding_amount"]):,.2f}',
                # "logo_subtitle3": "Start Date: " + datetime.strptime(loan_number["start_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "logo_subtitle4": "Maturity Date: " + datetime.strptime(loan_number["maturity_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "logo_subtitle5": "No: " + loan_number["acc_num"],
                "currency": loan_number['ccy'],
                "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
                "balance_type": "Installment amount"
            }
        ]
        # print(rows)
        message = "Due date for your " + loan_number['product_type'] + " account " + loan_number["acc_num"] + " is " + loan_number['date'] + " and due amount is " + loan_number['ccy'] + " " + loan_number["amount"]
    else:
        rows = []
        # print("multiple loans...")
        user_selected_choice = slot_loan_type
        # print(f"User wants to view ===> {slot_loan_type.title()}")
    
        for k,v in slot_user_acc_dict.items():
            if v["product_type"] == slot_loan_type.title():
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
                "logo_subtitle1": "Due on: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " ",
                "logo_subtitle2": "Outstanding Amt: " + v['ccy'] + " " + f'{float(v["outstanding_amount"]):,.2f}',
                # "logo_subtitle3": "Start Date: " + datetime.strptime(v["start_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "logo_subtitle4": "Maturity Date: " + datetime.strptime(v["maturity_date"], '%Y%m%d').strftime('%d/%m/%Y'),
                "logo_subtitle5":  "No: " + v["acc_num"],
                "currency": v['ccy'],
                "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
                "balance_type": "Installment amount"
            })
                message += "Due date for your " + v['product_type'] + " account " + v["acc_num"] + " is " + v['date'] + " and due amount is " + v['ccy'] + " " + v["amount"] + "\n\n"
            else:
                # print("skipping.... ", v["product_type"])
                pass
        
    # slot_rows = json.dumps(rows)
    slot_rows = rows
    slot_message = message
    # print(f"final rows for picsum..... {slot_rows}")
    # print(f"final message ====> {slot_message}")
    # user_loan_choice = user_loan_choice.upper()
    # slot_loan_due_ccy = slot_user_acc_dict[user_loan_choice]["ccy"]
    # slot_loan_due_amount = slot_user_acc_dict[user_loan_choice]["amount"]
    # slot_loan_due_date = slot_user_acc_dict[user_loan_choice]["date"]
    # slot_loan_number = slot_user_acc_dict[user_loan_choice]["acc_num"]
    # slot_user_loan_type = slot_user_acc_dict[user_loan_choice]["product_type"]
    # # print(f"Loan ==== > {slot_loan_number}, currenct ===> {slot_loan_due_ccy}, Amount =====> {slot_loan_due_amount}, loan_type =====> {slot_user_loan_type}")
    
    
