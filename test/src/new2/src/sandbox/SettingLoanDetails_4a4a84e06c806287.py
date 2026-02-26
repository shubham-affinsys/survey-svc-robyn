def run():
    global slot_rows
    global slot_message
    global slot_user_acc_dict
    from datetime import datetime
    logo_links = {
        "personal": MINIO_URL_INTERNAL + "/files/picsum_assets/personal%20finance.png",
    }
    import json
    # print(f"User selected loan type =========> {slot_user_loan_type}")
    # print(f"User Loans ====> {slot_user_acc_dict}")
    rows=[]
    message = ""
    logo=""
    
    rows = []
    # print("multiple loans...")
    # print(f"User wants to view ===> {slot_loan_type.title()}")
    
    for i,(k,v) in enumerate(sorted(slot_user_acc_dict.items(),key=lambda x:x[0])):
        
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
        "logo_title": v['product_type']+" "+str(i+1),
        "logo_subtitle1": "No: " + v["acc_num"],
        "logo_subtitle2": "Due on: " + datetime.strptime(temp_date, '%d-%b-%Y').strftime('%d/%m/%Y') if temp_date!= " " else " ",
        # "logo_subtitle3": "Start Date: " + datetime.strptime(v["start_date"], '%Y%m%d').strftime('%d/%m/%Y'),
        "logo_subtitle4": "Maturity Date: " + datetime.strptime(v["maturity_date"], '%Y%m%d').strftime('%d/%m/%Y'),
        "logo_subtitle5": "Outstanding Amt: " + v['ccy'] + " " + f'{float(v["outstanding_amount"]):,.2f}',
        "currency": v['ccy'],
        "balance": f'{float(temp_amount):,.2f}' if temp_amount!= " " else " ",
        "balance_type": "Installment Amount"
        })
        message += "Due date for your " + v['product_type'] + " account " + v["acc_num"] + " is " + v['date'] + " and due amount is " + v['ccy'] + " " + v["amount"] + "\n\n"
    
    # slot_rows = json.dumps(rows)
    slot_rows = rows
    slot_message = message
