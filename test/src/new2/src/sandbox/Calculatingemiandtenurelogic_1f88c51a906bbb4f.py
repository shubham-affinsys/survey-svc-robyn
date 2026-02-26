def run():
    global slot_logo
    global slot_user_tenor_list
    global slot_tenor_list
    global slot_tenor_dict
    global slot_row_tenor
    global slot_acc_num_t
    global slot_user_tenor_list
    global slot_acc_num_t
    global slot_employer_mod
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_tenor_dict
    global slot_profit_rate_picsum
    global slot_tenor_list
    global slot_row_tenor
    global slot_profit_rate
    global slot_tenor_dict
    global slot_profit_rate
    global slot_acc_num_t
    global slot_profit_rate
    global slot_acc_num_t
    global slot_tenor_dict
    global slot_profit_rate
    global slot_acc_num_t
    global slot_tenor_list
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_row_tenor
    global slot_MonthlySalary
    global slot_MonthlySalary
    global slot_tenor_dict
    global slot_user_tenor_list
    global slot_user_tenor_list
    global response_profitrate_details
    import math
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/personal finance.png"
    
    
    def calculate_emi(rounded_outstanding_amt,profit_rate,tenor):
        profit_rate = profit_rate/12/100
        emi = pow((1+profit_rate),tenor)
        emi = rounded_outstanding_amt*emi
        divemi = pow((1+profit_rate),tenor) -1
        divemi = divemi/profit_rate
        emi = emi/divemi
        return emi
    
    slot_user_tenor_list =[]
    slot_tenor_list=[]
    slot_tenor_dict={}
    slot_row_tenor=[]
    factors=[10,15,20]
    slot_acc_num_t=get_value_of(response_profitrate_details,"OfferDetails").get("Personal").get("PreApproved").get("AccountNo")
    print("slot_acc_num_t tenor sel==>",slot_acc_num_t)
    if slot_employer_mod == "yes":
        slot_user_tenor_list = ["36","48","60"]
        for x in slot_user_tenor_list:
            tenor=x
            print("slot_profit_rate==>",slot_profit_rate)
            slot_tenor_dict[tenor] = {
                        "tenor_code": x,
                        "profit_rate": slot_profit_rate,
                        "max_amt": float(slot_MonthlySalary)*factors[slot_user_tenor_list.index(x)],
                        "acc_num": slot_acc_num_t
            }
    else:
        slot_user_tenor_list=["24","36","48"]
        for x in slot_user_tenor_list:
            tenor=x
            print("slot_profit_rate==>",slot_profit_rate)
            print("slot_acc_num_t tenor sel==>",slot_acc_num_t)
            slot_tenor_dict[tenor] = {
                        "tenor_code": x,
                        "profit_rate": slot_profit_rate,
                        "max_amt": float(slot_MonthlySalary)*factors[slot_user_tenor_list.index(x)],
                        "acc_num": slot_acc_num_t
            }
            
    
    
    
    print("slot_tenor_dict ==>",slot_tenor_dict)
    for i in slot_user_tenor_list:
        slot_tenor_list.append({
            "title": i +" " +"Months",
            "payload": i,
            "type": "payload"
        })
        tenor = slot_tenor_dict[i]["tenor_code"]
        profit_rate = slot_tenor_dict[i]["profit_rate"]
        slot_profit_rate_picsum = profit_rate + "% pa"
        outstanding_amt = slot_tenor_dict[i]["max_amt"]
        rounded_outstanding_amt = round(float(slot_tenor_dict[i]["max_amt"]),-3)
        instalment_amt = calculate_emi(rounded_outstanding_amt,float(profit_rate),float(tenor))
        slot_row_tenor.append(
                {
    
                        "months":tenor,
                        "currency":"AED",
                        "installment_amount": customize_amount(f'{float(instalment_amt):.2f}' ),
                        "finance_amount": customize_amount(outstanding_amt)
                }
                )
    
    print("slot_tenor_list ==>",slot_tenor_list)
    print("slot_row_tenor ==>",slot_row_tenor)
    
