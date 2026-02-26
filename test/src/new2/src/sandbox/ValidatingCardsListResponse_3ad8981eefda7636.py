def run():
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_user_card_dict
    global slot_user_has_credit_card
    global slot_card_list_response
    global slot_abort
    global slot_msg
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_abort
    global slot_abort
    global slot_user_has_credit_card
    global slot_user_card_dict
    global slot_user_card_dict
    global slot_card_list
    import json
    import base64
    
    response_dict_card=xml_to_dict(slot_card_list_response)
    slot_abort = "yes"
    slot_card_list=[]
    slot_msg = ""
    slot_user_card_dict = {}
    slot_user_has_credit_card = "no"
    
    if get_value_of(response_dict_card,"FaultDetails").get("ErrorCode"):
        temp_msg = get_value_of(response_dict_card,"ErrorDescription")
        if "does not have" in temp_msg:
            slot_abort = "no"
            slot_msg = "Unable to process your request. Please try after some time."
            # slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Cards Found")
        else:
            slot_msg = "Unable to process your request as " + temp_msg
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Get Card List API Failed")
    
    elif get_value_of(response_dict_card,"DebitCreditDetails"):
        if type(get_value_of(response_dict_card,"DebitCreditDetails"))!= list:
            tempp=[]
            tempp.append(get_value_of(response_dict_card,"DebitCreditDetails"))
        else:
            tempp=get_value_of(response_dict_card,"DebitCreditDetails")    # print("temppp ==> ", tempp)
        for x in tempp:
            
            if x.get("CardInformation") == None:
                pass
            
            else:
                if x.get("CardInformation").get("CardType") == "C" and x.get("CardInformation").get("CardStatus") == "NORMAL CARD" and x.get("CardInformation").get("ActivationStatus") == "Active":
                    temp_type = x.get("ProductType")
    
                    outstanding_amount = ""
                    dues = "yes"
                    if x.get("Billingaccount"):
                        outstanding_amount = x.get("Billingaccount")
                        dues = "no" if float(x.get("Billingaccount")) == 0.0 else "yes"
                        dues = "no" if "-" in x.get("Billingaccount") else "yes"
                    else:
                        outstanding_amount = "0.0"
                        dues = "no"
    
                    slot_user_card_dict[str(base64.b64decode(x.get("CardInformation").get("CardNumber")))[2:-1]] = {
                        "card_num": str(base64.b64decode(x.get("CardInformation").get("CardNumber")))[2:-1],
                        "due_date": datetime.strptime(x.get("PaymentDueDate"), "%Y-%m-%d").strftime("%d/%m/%Y") if x.get("PaymentDueDate") else "-",
                        "outstanding_amt": outstanding_amount,
                        "minimum_amt": x.get("MinimumAmountDue"),
                        "base64": x.get("CardInformation").get("CardNumber"),
                        "dues": dues,
                        "card_type": temp_type
                    }
                    slot_card_list.append({
                    "title": temp_type[:12] + "...ending with *XX-" + str(base64.b64decode(x.get("CardInformation").get("CardNumber")))[2:-1][-4:]+"*",
                    "payload": str(base64.b64decode(x.get("CardInformation").get("CardNumber")))[2:-1],
                    "type": "payload"
                    })
                else:
                    pass
        
        
        if len(slot_user_card_dict) == 0:
            slot_abort = "no"
        
        else:
            slot_abort = "no"
            slot_user_has_credit_card = "yes"
            
    
