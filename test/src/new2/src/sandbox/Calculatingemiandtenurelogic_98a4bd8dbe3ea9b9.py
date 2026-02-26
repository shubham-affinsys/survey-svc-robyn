def run():
    global slot_logo
    global slot_total_outstanding_amt
    global slot_total_outstanding_amt
    global slot_user_tenor_list
    global slot_profit_rate_picsum_temp
    global slot_user_tenor_list
    global slot_min_amount_limit
    global slot_net_amt_per_tenor
    global slot_user_tenor_list
    global slot_profit_rate_picsum
    global slot_profit_rate_picsum_temp
    global slot_total_outstanding_amt
    global slot_net_amt_per_tenor
    global slot_net_amt_per_tenor
    global slot_profit_rate_picsum
    global slot_total_outstanding_amt
    global slot_total_outstanding_amt
    global slot_OutstandingBalanceAmount_List
    global slot_tenor_list
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_row_tenor
    global slot_user_tenor_list
    global slot_tenor_dict
    global slot_tenor_dict
    global slot_tenor_dict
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
    
    
    slot_total_outstanding_amt = ""
    slot_total_outstanding_amt = sum(float(num) for num in slot_OutstandingBalanceAmount_List)
    
    for i in slot_user_tenor_list:
        slot_net_amt_per_tenor = float(slot_tenor_dict[i]["max_amt"]) - slot_total_outstanding_amt
        print("slot_net_amt_per_tenor",slot_net_amt_per_tenor)
        if slot_net_amt_per_tenor < 5000.0:
            slot_user_tenor_list.pop(0)
        else:
            pass
    
    print("slot_user_tenor_list ==>",slot_user_tenor_list)
    slot_profit_rate_picsum_temp = ""
    for i in slot_user_tenor_list:
            slot_tenor_list.append({
                    "title": i +" " +"Months",
                    "payload": i,
                    "type": "payload"
                })
            tenor = slot_tenor_dict[i]["tenor_code"]
            profit_rate = slot_tenor_dict[i]["profit_rate"]
            slot_profit_rate_picsum = profit_rate + "% pa"
            slot_profit_rate_picsum_temp="Profit rate :"+slot_profit_rate_picsum
            outstanding_amt = slot_tenor_dict[i]["max_amt"]
            rounded_outstanding_amt = round(float(slot_tenor_dict[i]["max_amt"]),-3)
            instalment_amt = calculate_emi(rounded_outstanding_amt,float(profit_rate),float(tenor))
            net_amount = float(slot_tenor_dict[i]["max_amt"]) - slot_total_outstanding_amt
            slot_row_tenor.append(
                {
                        # "logo": slot_logo,
                        # "logo_title": tenor + " Months",
                        # "logo_subtitle1":"Installment Amount",
                        # "logo_subtitle2": customize_amount(f'{float(instalment_amt):.2f}' ),
                        # "finance_amount": customize_amount(outstanding_amt),
                        # "currency":"AED",
                        # "net_amount": customize_amount(net_amount)
                        "months":tenor,
                        "logo_title":"Installment Amound. (AED)",
                        "logo_subtitle":customize_amount(f'{float(instalment_amt):.2f}' ),
                        "finance_amount":customize_amount(outstanding_amt),
                        "currency":"AED",
                        "net_amount":customize_amount(net_amount)
                        
                }
                )
    slot_min_amount_limit = float(slot_total_outstanding_amt) + 5000.0
