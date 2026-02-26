def run():
    global slot_logo
    global slot_advance_expiry_date
    global slot_advance_ccy
    global slot_advance_required
    global slot_payment_amount_choice_temp
    global slot_max_eligible_amount_temp
    global slot_success_message
    global slot_payment_amount_choice_temp
    from datetime import datetime
    
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/salary_adv.png"
    
    _, b = get_current_uae_date()
    
    slot_advance_expiry_date = datetime.fromisoformat(str(b)).strftime("%d/%m/%Y")
    slot_advance_ccy = "AED"
    slot_advance_required = slot_payment_amount_choice_temp
    slot_max_eligible_amount_temp = customize_amount(slot_payment_amount_choice_temp)
    slot_success_message = "Your FlexiSalary application is complete. You will receive a message from National Bonds shortly, with no further action needed."
