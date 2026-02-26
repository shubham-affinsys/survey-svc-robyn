def run():
    global slot_picsum_data
    global slot_success_text
    global slot_picsum_clr_conf_rows
    global slot_expiry_date
    global slot_expiry_date
    global slot_picsum_product_type
    global slot_card_num_picsum
    
    slot_picsum_data = {}
    print(f"REFERECEN NUMBER ====> {req_id}")
    
    formatted_date = f"{slot_expiry_date[:2]}/{slot_expiry_date[2:]}"
    
    slot_success_text = "Your card replacement has been successfully processed. You will receive your new card within 48 hours"
    # slot_picsum_data = {
    #               "success_message":,
    #               "reference_no": req_id
    #                 }
    slot_picsum_clr_conf_rows = [
        {"name":"Reference Number","value":f"{req_id}","bold":"True"},
        {"name": "Card Name:", "value": f"{slot_picsum_product_type}", "bold": "True"},
        {"name": "Card Number:", "value": f"{slot_card_num_picsum}", "bold": "True"},
        {"name": "Expiry Date:", "value": f"{formatted_date}", "bold": "True"},
    ]
