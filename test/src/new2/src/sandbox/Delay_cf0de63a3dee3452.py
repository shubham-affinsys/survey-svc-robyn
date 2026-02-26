def run():
    global slot_logo
    global slot_payment_amount_choice_temp_t
    global slot_FirstInstallmentAmount_temp
    global slot_tenor_code_months
    global slot_murabaha_closing_amt
    global slot_net_finance_amount
    global slot_murabaha_closing_amt_temp
    global slot_murabaha_closing_amt
    global slot_net_finance_amount_t
    global slot_net_finance_amount
    global slot_profit_rate_picsum
    global slot_FirstInstallmentStartDate_temp
    global slot_FirstInstallmentStartDate_temp
    global slot_payment_amount_choice_temp
    global slot_tenor_code
    global slot_murabaha_closing_amt_temp
    global slot_net_finance_amount_t
    global slot_profit_rate
    global slot_FirstInstallmentAmount
    global slot_OutstandingBalanceAmount_List
    global slot_payment_amount_choice_temp_t
    global slot_murabaha_closing_amt_temp
    global IMAGE_TIME_DELAY
    import time
    time.sleep(int(IMAGE_TIME_DELAY))
    slot_logo = MINIO_URL_INTERNAL + '/files/picsum_assets/personal finance.png'
    slot_payment_amount_choice_temp_t = customize_amount(slot_payment_amount_choice_temp)
    slot_FirstInstallmentAmount_temp = 'AED ' + customize_amount(slot_FirstInstallmentAmount)
    slot_tenor_code_months = slot_tenor_code + ' Months'
    slot_murabaha_closing_amt = ''
    slot_net_finance_amount = ''
    slot_murabaha_closing_amt_temp = customize_amount(sum((float(i) for i in slot_OutstandingBalanceAmount_List)))
    slot_murabaha_closing_amt = 'AED ' + slot_murabaha_closing_amt_temp
    slot_net_finance_amount_t = customize_amount(float(slot_payment_amount_choice_temp_t.replace(',', '')) - float(slot_murabaha_closing_amt_temp.replace(',', '')))
    slot_net_finance_amount = 'AED ' + slot_net_finance_amount_t
    slot_profit_rate_picsum = slot_profit_rate + '% pa'
    slot_FirstInstallmentStartDate_temp = slot_FirstInstallmentStartDate_temp