def run():
    global slot_abort
    global slot_msg
    global slot_row
    global slot_row
    global slot_card_list_response
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_row
    global slot_row
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_row
    global channel_id
    import json
    import base64
    response_dict_card=xml_to_dict(slot_card_list_response)
    #print(json.dumps(response_dict_card, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_row = []
    if get_element_from_dict(response_dict_card,"DebitCreditDetails"):
        slot_abort = "no"
        #print("debugging for credit card",slot_abort)
        if type(get_value_of(response_dict_card,"DebitCreditDetails"))!= list:
            temp=[]
            temp.append(get_value_of(response_dict_card,"DebitCreditDetails"))
        else:
            temp=get_value_of(response_dict_card,"DebitCreditDetails")
        
        for x in temp:
            product_type = x.get("ProductType") #x.get("CardInformation").get("ProductType","Prime Signature Credit Card")
            product_logo = x.get("ProductType").replace(" ","")
            if product_type.replace(" ","") not in CARD_TYPES.split(","):
                product_logo = "DefaultImageCard"
            # remove after debugging
            # product_logo = "DefaultImageCard"
            
            if x.get("CardInformation").get("CardStatus") != "BLOCKED CARD" and x.get("CardInformation").get("CardCategory") == "Credit Card" and x.get("CardInformation").get("ActivationStatus") == "Active":
                temps = x.get("AvailableCreditLimit")
                slot_row.append({
                # "logo":f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo.replace(' ','%20')}.png" if product_logo!="Default Image Card" else f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo}.png",
                "logo":f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo}.png",
                "logo_title":product_type if len(product_type)<23 else product_type[:20]+"...",
                "logo_subtitle1": "Ending with XX-" + base64.b64decode(x.get("CardInformation").get("CardNumber")).decode('utf-8')[-4:],
                "logo_subtitle2": "Available bal. " +f'{float(temps):,.2f}' if temps is not None else "",
                "currency":"AED",
                "balance":  f'{float(x.get("OutstandingBalance")):,.2f}',
                "balance_type": "Outstanding Balance"
                })        
    elif get_value_of(response_dict_card,"FaultDetails").get("ErrorCode"):
        if get_element_from_dict(response_dict_card,"MessageResponseBody").get("ReturnValue") != "-1":
            slot_msg = get_value_of(response_dict_card,"ErrorMessage")
            slot_txn_log_to_producer = log_stage("System Aborted","Get Card List API Invalid Response")
        
        elif get_element_from_dict(response_dict_card,"MessageResponseBody").get("ReturnValue") == "-1":
            slot_abort="yes"
            slot_msg="Sorry you do not have any active cards."
            slot_txn_log_to_producer = log_stage("System Aborted","Get Card List API Invalid Response")
    
    if len(slot_row)==0:
        slot_abort="yes"
        slot_msg="Sorry you do not have any active cards."
        #slot_logging_to_producer = log_stage("Fetch Transaction Data","No Card Found")
        #slot_final_status="User Aborted"
        # slot_txn_log_to_producer = log_stage("Final Response","User Aborted")
    
        
    #slot_row = json.dumps(slot_row)    
    #print("card row",slot_row)
