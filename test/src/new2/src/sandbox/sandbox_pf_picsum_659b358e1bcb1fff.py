def run():
    global slot_payment_amount_choice_temp_t
    global slot_FirstInstallmentAmount_temp
    global slot_profitrate_temp
    global slot_profitrate_temp_picsum
    global slot_profitrate_temp
    global slot_FirstInstallmentStartDate_temp
    global slot_FirstInstallmentStartDate_temp
    global slot_payment_amount_choice_temp
    global slot_FirstInstallmentAmount
    global slot_profit_rate
    from datetime import datetime
    
    # slot_emi_date = datetime.strptime(slot_SalaryDate,'%Y%m%d').strftime('%d/%m/%Y')
    
    slot_payment_amount_choice_temp_t = customize_amount(slot_payment_amount_choice_temp)
    slot_FirstInstallmentAmount_temp = customize_amount(slot_FirstInstallmentAmount)
    slot_profitrate_temp = slot_profit_rate + "% pa"
    slot_profitrate_temp_picsum = slot_profitrate_temp
    slot_FirstInstallmentStartDate_temp=slot_FirstInstallmentStartDate_temp
    
