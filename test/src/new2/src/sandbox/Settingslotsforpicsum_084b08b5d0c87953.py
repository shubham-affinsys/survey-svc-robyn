def run():
    global slot_logo
    global slot_max_eligible_amount_temp
    global slot_payment_amount_choice_temp
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/white_tick.png"
    slot_max_eligible_amount_temp = customize_amount(slot_payment_amount_choice_temp)
