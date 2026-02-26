def run():
    global slot_card_btn_list
    global slot_abort
    global slot_card_list
    global slot_msg
    global slot_card_found
    global slot_card_list_response
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_abort
    global slot_card_found
    global channel_id
    global slot_abort
    global slot_card_list
    global slot_abort
    global slot_user_has_credit_card
    global slot_card_list
    global slot_card_btn_list
    global slot_card_btn_list
    global slot_card_list
    import json
    import base64
    
    slot_card_btn_list = []
    response_dict_card = xml_to_dict(slot_card_list_response)
    slot_abort = "yes"
    slot_card_list = []
    slot_msg = "Unable to process your request. Please try after some time."
    
    if get_value_of(response_dict_card, "FaultDetails").get("ErrorCode"):
        slot_msg = "Unable to process your request. Please try after some time."
        slot_abort = "yes"
        slot_txn_log_to_producer = log_stage( "Final Response", "System Aborted", "Get Card List API Failed"
        )
    
    elif get_value_of(response_dict_card, "DebitCreditDetails"):
        if type(get_value_of(response_dict_card, "DebitCreditDetails")) != list:
            tempp = []
            tempp.append(get_value_of(response_dict_card, "DebitCreditDetails"))
        else:
            tempp = get_value_of(
                response_dict_card, "DebitCreditDetails"
            )  # print("temppp ==> ", tempp)
        for x in tempp:
    
            if x.get("CardInformation") == None:
                pass
    
            else:
                if (
                    x.get("CardInformation").get("CardType") == "C"
                    and x.get("CardInformation").get("CardStatus") == "NORMAL CARD"
                    and x.get("CardInformation").get("ActivationStatus") == "Active"
                ):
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
    
                    slot_card_list.append(
                        {
                            "id": str(
                                base64.b64decode(x.get("CardInformation").get("CardNumber"))
                            ),
                            "description": "Ending with XX-"
                            + str(
                                base64.b64decode(x.get("CardInformation").get("CardNumber"))
                            )[-4:],
                            "product_type": (
                                temp_type
                                if len(temp_type) <= 24
                                else temp_type[:21] + "..."
                            ),
                        }
                    )
                else:
                    pass
    
        if len(slot_card_list) == 0:
            slot_abort = "yes"
    
        else:
            slot_card_btn_list.append(
                {
                    "title": "Select All",
                    "payload": "select_all",
                    "description": "",
                    "type": "payload",
                }
            )
            for card_dict in slot_card_list:
                slot_card_btn_list.append(
                    {
                        "title": card_dict.get("product_type"),
                        "description": card_dict.get("description"),
                        "payload": card_dict.get("id"),
                        "type": "payload",
                    }
                )
            slot_abort = "no"
            slot_user_has_credit_card = "yes"
    
    
    slot_card_found = "no"
    if slot_abort == "no":
        slot_card_found = "yes"
    
