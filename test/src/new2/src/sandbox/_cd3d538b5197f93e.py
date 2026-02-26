def run():
    global slot_current_date_inst
    global slot_profitrate_temp
    global slot_payment_amount_choice_temp_t
    global slot_FirstInstallmentAmount_temp
    global slot_profitrate
    global slot_payment_amount_choice_temp
    global slot_FirstInstallmentAmount
    # slot_link_sliced = slot_affordability_link[29:]
    
    from datetime import datetime
    slot_current_date_inst = datetime.now().strftime("%d/%m/%Y")
    slot_profitrate_temp = slot_profitrate + "% pa"
    
    slot_payment_amount_choice_temp_t = customize_amount(slot_payment_amount_choice_temp)
    slot_FirstInstallmentAmount_temp = customize_amount(slot_FirstInstallmentAmount)
    
