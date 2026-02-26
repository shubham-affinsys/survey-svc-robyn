def run():
    global slot_abort
    global slot_picsum_data
    global slot_card_name
    global slot_card_ending
    global slot_payment_amount_choice_temp
    global slot_cash_adv_confirm_response
    global slot_abort
    global slot_card_name
    global slot_card_ending
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_picsum_data
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_payment_amount_choice
    global slot_card_name
    global slot_payment_amount_choice_temp
    global channel_id
    global slot_picsum_product_type
    global slot_payment_amount_choice
    global slot_card_ending
    global slot_product_logo
    global slot_card_num
    import json
    from datetime import datetime
    import base64
    #req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    response_cash_adv_confirm=xml_to_dict(slot_cash_adv_confirm_response)
    #print(json.dumps(response_dict_ipo_confirm, indent=4))
    slot_abort = "no"
    slot_picsum_data = {}
    slot_card_name = ""
    slot_card_ending = ""
    slot_payment_amount_choice_temp = ""
    if get_value_of(response_cash_adv_confirm,"ReturnCodeDetails").get("StatusCode") == "0":
        slot_abort = "no"
        slot_card_name = slot_picsum_product_type[:12] + "..."
        slot_card_ending =  base64.b64decode(slot_card_num).decode('utf-8')[-4:]
    
        slot_payment_amount_choice_temp = "-"+str(slot_payment_amount_choice)
        slot_payment_amount_choice_temp = customize_amount(slot_payment_amount_choice)
        slot_picsum_data = {
                  "success_message":"Your Cash on Cards has been processed for this card",
                  "logo": f"{MINIO_URL_INTERNAL}/files/picsum_assets/{slot_product_logo}.png",
                  "logo_title": slot_card_name,
                  "logo_subtitle": "Ending with XX-" + slot_card_ending,
                  "currency":"AED",
                  "amount": slot_payment_amount_choice_temp,
                  #"amount": customize_amount(slot_payment_amount_choice),
                  "reference_no":req_id
                    }
    
            
        # elif get_value_of(response_dict_ipo_confirm,"return").get("status") == "0001":
    else:
        slot_abort = "yes"
        slot_msg = "Unable to process your request. Please try after some time."
        #slot_msg = get_value_of(response_cash_adv_confirm,"StatusDesc")
        slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Transaction detail Found")
    
    
            
        
    print("slot_abort final api",slot_abort)    
