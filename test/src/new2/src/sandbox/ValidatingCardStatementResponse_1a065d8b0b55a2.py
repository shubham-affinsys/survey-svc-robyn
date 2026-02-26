def run():
    global slot_abort
    global slot_msg
    global slot_row
    global slot_row
    global slot_card_num
    global slot_card_statement_res
    global slot_card_statement_res
    global slot_msg
    global slot_msg
    global slot_abort
    global slot_picsum_title_card
    global slot_abort
    global slot_cards_len
    global slot_row
    global slot_card_statement_res
    global slot_abort
    global slot_picsum_product_type
    global slot_user_card_dict
    global slot_msg
    global slot_picsum_product_type
    global slot_picsum_product_type
    global slot_card_num
    global slot_msg
    global slot_row
    global slot_card_num
    import json
    import base64
    response_dict_card_stmt=xml_to_dict(slot_card_statement_res)
    #print(json.dumps(slot_card_statement_res, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_row = []
    count = 0
    #print("validating the card statement response... ", slot_card_statement_res)
    res = remove_namespace(slot_card_statement_res)
    if "ErrorMessage" in res["Envelope"]["Body"]["RetrieveResponse"]["MessageResponseBody"]["ResponseDetails"]:
        #print("failed....")
        slot_msg = res["Envelope"]["Body"]["RetrieveResponse"]["MessageResponseBody"]["ResponseDetails"]["ErrorMessage"]
        gut=[x for x in slot_msg.split(" ")][3]
        #print("unmasked", base64.b64decode(slot_card_num).decode("utf-8"))
        slot_msg = slot_msg.replace(gut,str(mask_card_numbers(base64.b64decode(slot_card_num).decode("utf-8"))))
        #print("masked", str(base64.b64decode(slot_card_num).decode("utf-8")))
        #print("slot_msg", gut)
        #print("error message",slot_msg)
        slot_abort="yes"
        
        #get_value_of(response_dict_card_stmt,"
    else:
        if "DebitCreditDetails" in slot_card_statement_res:
            slot_abort = "no"
            #print("debugging for credit card",slot_abort)
            if type(get_value_of(response_dict_card_stmt,"DebitCreditDetails"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_card_stmt,"DebitCreditDetails"))
            else:
                temp=get_value_of(response_dict_card_stmt,"DebitCreditDetails")        
            for x in temp:
                if count<=4:
                    count+=1
                    cd_flag = ""
                    if x.get("TransactionType") == "D":
                        cd_flag = "-"
                    else:
                        cd_flag = "+"
                    temps = x.get("StatusDescription","Not Defined")
                    slot_row.append({
                        "transaction_mode": temps if len(temps)<20 else (temps[:18]+"..."),
                        "transaction_date": datetime.strptime(x.get("TransactionDate","1000-10-10"), '%Y-%m-%d').strftime('%d/%m/%Y'),
                        "currency": x.get("TransactionCurrency", "Not Defined"),
                        "amount": cd_flag + f'{float(x.get("PaymentAmount","01.01")):,.2f}'
                   })
                    
                else:
                    break
        slot_picsum_title_card = slot_picsum_product_type if len(slot_picsum_product_type)<21 else slot_picsum_product_type[:21]+"..."
        
        
    if slot_abort == "yes":
        slot_cards_len = len(slot_user_card_dict)
        #print("Remaining cards ====> ", slot_cards_len)
    #slot_row = json.dumps(slot_row)    
    #print("slot row",slot_row)
    #print("response_dict_card",response_dict_card_stmt)
    slot_card_num = str(mask_card_numbers(base64.b64decode(slot_card_num).decode('utf-8')))
