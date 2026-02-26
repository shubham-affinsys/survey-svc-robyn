def run():
    global slot_card_num_picsum
    global slot_picsum_card_replacement_conf_rows
    global slot_picsum_card_replacement_conf_rows
    global slot_expiry_date
    global slot_expiry_date
    global slot_picsum_product_type
    global slot_card_num_picsum
    global slot_card_num
    import base64
    
    formatted_date = f"{slot_expiry_date[:2]}/{slot_expiry_date[2:]}"
    
    slot_card_num_picsum = str(mask_card_numbers(base64.b64decode(slot_card_num).decode('utf-8')))
    slot_picsum_card_replacement_conf_rows = []
    slot_picsum_card_replacement_conf_rows += [
        {"name": "Card Name:", "value": f"{slot_picsum_product_type}", "bold": "True"},
        {"name": "Card Number:", "value": f"{slot_card_num_picsum}", "bold": "True"},
        {"name": "Expiry Date:", "value": f"{formatted_date}", "bold": "True"},
    ]
    
