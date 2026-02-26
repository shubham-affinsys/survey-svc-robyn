def run():
    global slot_total_margin_money
    global slot_proceed_for_payment
    global slot_total_margin_money
    global slot_margin_money_picsum
    global slot_picsum_clr_conf_rows
    global slot_proceed_for_payment
    global slot_txn_log_to_producer
    global slot_processing_fee
    global slot_margin_money
    global slot_total_margin_money
    global slot_margin_money_picsum
    global slot_margin_money
    global slot_processing_fee
    # slot_user_offer_image_desc = "Margin Money Payable"
    # slot_margin_money_picsum = "27,000"
    # slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/auto finance.png"
    
    
    slot_total_margin_money = float(slot_processing_fee) + float(slot_margin_money)
    slot_proceed_for_payment = "yes"
    
    if slot_total_margin_money > 0:
        slot_margin_money_picsum = customize_amount(slot_total_margin_money)
        slot_picsum_clr_conf_rows = [
            {"name": "Down payment Payable:", "value": f"AED {customize_amount(slot_margin_money)}", "bold": "True"},
            {"name": "Fee:", "value": f"AED {customize_amount(slot_processing_fee)}", "bold": "True"},
            {"name": "Total Amount to be Paid:", "value": f"AED {slot_margin_money_picsum}", "bold": "True"},
        ]
    
    else:
        slot_proceed_for_payment = "no"
        slot_txn_log_to_producer = log_stage("Final Response","Syestem Aborted", "Down payment & Fee payable is Zero")
