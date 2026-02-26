def run():
    global slot_abort
    global slot_picsum_data
    global slot_payment_amount_choice_temp
    global slot_card_name
    global slot_card_num_ending
    global slot_epp_confrim_service_response
    global slot_abort
    global slot_card_name
    global slot_card_num_ending
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_picsum_data
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_card_num_ending
    global slot_txn_amt
    global slot_payment_amount_choice_temp
    global slot_card_name
    global slot_payment_amount_choice_temp
    global slot_merchant_name
    global slot_txn_date
    global channel_id
    global slot_picsum_product_type
    global slot_txn_amt
    global slot_payment_amount_choice_temp
    global slot_card_num_ending
    global slot_card_num
    global slot_payment_amount_choice_temp
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global user_card_choice
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_user_card_dict
    import json
    import base64
    from datetime import datetime
    #req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    response_epp_confirm=xml_to_dict(slot_epp_confrim_service_response)
    print(json.dumps(response_epp_confirm, indent=4))
    
    slot_abort = "no"
    slot_picsum_data = {}
    slot_payment_amount_choice_temp = ""
    slot_card_name = ""
    slot_card_num_ending = ""
    if get_value_of(response_epp_confirm,"ReturnCodeDetails").get("StatusCode") == "000":
        slot_abort = "no"
        slot_card_name = slot_picsum_product_type[:12] + "..."
        #slot_card_ending =  base64.b64decode(slot_card_num).decode('utf-8')[-4:]
        slot_card_num_ending = base64.b64decode(slot_card_num).decode('utf-8')[-4:]
        print("slot_card_num_ending ==>",slot_card_num_ending)
        #slot_payment_amount_choice_temp = customize_amount(slot_txn_amt)
        slot_payment_amount_choice_temp = "-"+str(slot_txn_amt)
        slot_payment_amount_choice_temp = customize_amount(slot_txn_amt)
        slot_payment_amount_choice_temp = "-"+slot_payment_amount_choice_temp if not slot_payment_amount_choice_temp.startswith("-") else slot_payment_amount_choice_temp
        try:
            product_logo = slot_user_card_dict[user_card_choice]["product_type"].replace(" ","")
            if slot_user_card_dict[user_card_choice]["product_type"].replace(" ","") not in CARD_TYPES.split(","):
                product_logo = "DefaultImageCard"
        except (KeyError, NameError):
            product_logo = slot_user_card_dict[list(slot_user_card_dict.keys())[0]]["product_type"].replace(" ","")
            if slot_user_card_dict[list(slot_user_card_dict.keys())[0]]["product_type"].replace(" ","") not in CARD_TYPES.split(","):
                product_logo = "DefaultImageCard"
            
        slot_picsum_data = {
              "success_message":"Your Equal Payment Plan has been processed for this card",
              "logo": f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo}.png",
              "logo_title": slot_card_name,
              "logo_subtitle": "Ending with XX-" + slot_card_num_ending,
              "currency":"AED",
              "amount": slot_payment_amount_choice_temp,
              "merchant_name":slot_merchant_name,
              "transaction_date":slot_txn_date,
              "reference_no":req_id
                }
    
        
    # elif get_value_of(response_dict_ipo_confirm,"return").get("status") == "0001":
    else:
        slot_abort = "yes"
        slot_msg = get_value_of(response_epp_confirm,"StatusDesc")
        #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
        slot_txn_log_to_producer = log_stage("Final Response","System Aborted","IPO Confirm Subscription API Failed")
    
            
    
        
    print("slot_abort final api",slot_abort)    
