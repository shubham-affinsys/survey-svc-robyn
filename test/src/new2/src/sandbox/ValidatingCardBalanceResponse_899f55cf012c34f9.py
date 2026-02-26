def run():
    global slot_abort
    global slot_msg
    global slot_row
    global slot_user_card_dict
    global slot_card_list_t
    global slot_row
    global slot_card_list_response
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_msg
    global slot_row
    global channel_id
    global slot_abort
    global slot_card_list_t
    global slot_row
    global slot_row
    global slot_card_list_t
    global slot_user_card_dict
    global slot_row
    global slot_card_list_t
    import json
    import base64
    response_dict_card=xml_to_dict(slot_card_list_response)
    #print(json.dumps(response_dict_card, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_row = []
    slot_user_card_dict = {}
    slot_card_list_t =[]
    if get_value_of(response_dict_card, "MessageResponseBody").get("ResponseDetails").get("ReturnValue") == "-1":    
        slot_msg = "You don't have any DIB Credit Card."
        #slot_msg = get_value_of(response_dict_card,"ErrorMessage")
        slot_txn_log_to_producer = log_stage("System Aborted","Get Card List API Invalid Response")
    
    
    elif get_value_of(response_dict_card,"DebitCreditDetails"):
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
            
            #if x.get("CardInformation").get("CardStatus") != "BLOCKED CARD" and x.get("CardInformation").get("CardCategory") == "Credit Card" and x.get("CardInformation").get("ActivationStatus") == "Active":
            if x.get("CardInformation").get("CardType") == "C" and x.get("CardInformation").get("CardStatus") == "NORMAL CARD" and x.get("CardInformation").get("ActivationStatus") == "Active":    
                temps = x.get("AvailableCashLimit")
                if float(temps)>=1000:   
                    card_num_upper = x.get("CardInformation").get("CardNumber")
                    card_num = card_num_upper.lower()
                    slot_user_card_dict[card_num] = {
                        "card_num": card_num_upper,
                        "product_type": x.get("ProductType"), #x.get("CardInformation").get("ProductType","Card"),
                        "due_date": x.get("PaymentDueDate"),
                        "available_cashlimit": x.get("AvailableCashLimit"),
                        "minimum_amt": x.get("MinimumAmountDue"),
                        "product_logo":product_logo
                        }
                    
                    #slot_row.append({
                    #"currency":"AED",
                    #"amount": f'{float(temps):,.2f}' if temps is not None else "",
                    #"card_name":product_type if len(product_type)<23 else product_type[:20]+"...",
                    #"card_ending": "Ending with XX-" + base64.b64decode(x.get("CardInformation").get("CardNumber")).decode('utf-8')[-4:]
                    #})
                    slot_row.append({
                    "logo":f"{MINIO_URL_INTERNAL}/files/picsum_assets/{product_logo}.png",
                    "logo_title":product_type if len(product_type)<23 else product_type[:20]+"...",
                    "logo_subtitle1":"Ending with XX-" + base64.b64decode(x.get("CardInformation").get("CardNumber")).decode('utf-8')[-4:],
                    "currency":"AED",
                    "balance": f'{float(temps):,.2f}' if temps is not None else ""
                    })
                    
                elif float(temps)<0 or float(temps)<1000:
                    slot_card_list_t.append( x.get("CardInformation").get("CardNumber"))
                    
    
    
    if len(slot_card_list_t)>=1 and len(slot_row)==0:
        slot_abort="negative_amt"
        slot_msg= "Unfortunately there are no cash on your credit card. Please try again later."  
    
    if len(slot_row)==0 and len(slot_card_list_t)==0:
        slot_abort="yes"
        slot_msg = "You don't have any DIB Credit Card."
    
    
    
        
    #slot_row = json.dumps(slot_row)    
    #print("card row",slot_row)
