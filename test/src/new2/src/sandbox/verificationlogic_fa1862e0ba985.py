def run():
    global slot_abort
    global slot_verifiction_pass
    global slot_entered_valid_details
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_card_list_response
    global slot_user_inputs
    global slot_user_inputs
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_user_cif
    global slot_acc_bal_response
    global slot_acc_bal_response
    global slot_card_list_response
    global slot_entered_valid_details
    global slot_abort
    global slot_user_input_no
    import base64
    import re
    slot_abort="yes"
    slot_verifiction_pass = "yes"
    slot_entered_valid_details = "no"
    details_list = []
    
    #Removing namespaces
    slot_get_customer_info_response = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    slot_get_customer_info_response = re.sub(r"</\w*?:", "</", slot_get_customer_info_response)
    slot_card_list_response = re.sub(r"<\w*?:", "<", slot_card_list_response)
    slot_card_list_response = re.sub(r"</\w*?:", "</", slot_card_list_response)
    slot_acc_bal_response = re.sub(r"<\w*?:", "<", slot_acc_bal_response)
    slot_acc_bal_response = re.sub(r"</\w*?:", "</", slot_acc_bal_response)
    
    #finding all accounts linked to the cif
    
    slot_acc_bal_response = slot_acc_bal_response.replace("</AccountIdentifier>","</AccountIdentifier>\n")
    slot_acc_bal_response = slot_acc_bal_response.replace("</RecordStatement>","</RecordStatement>\n")
    acc_nums= re.findall(r'<AccountIdentifier>(.*)</AccountIdentifier>',slot_acc_bal_response)
    acc_status = re.findall(r'<RecordStatement>(.*)</RecordStatement>',slot_acc_bal_response)
    acc_class = re.findall(r'<AccountClass>(.*)</AccountClass>',slot_acc_bal_response)
    
    for x in range(len(acc_nums)):
        if acc_status[x] == "O" and (acc_class[x].startswith('SA')or acc_class[x].startswith('CA')):
            details_list.append(acc_nums[x])
    
    #finding all cards last 6 digits linked to the cif
    
    slot_card_list_response = slot_card_list_response.replace("/CardNumber>","/CardNumber>\n")
    
    card_num = re.findall(r'<CardNumber>(.*)</CardNumber>',slot_card_list_response)
    card_status = re.findall(r'<CardStatus>(.*)</CardStatus>', slot_card_list_response)
    card_type = re.findall(r'<CardType>(.*)</CardType>', slot_card_list_response)
    card_activation_status = re.findall(r'<ActivationStatus>(.*)</ActivationStatus>', slot_card_list_response)
    for x in range(len(card_num)):
        if card_status[x] == "NORMAL CARD" and card_activation_status[x] == "Active":
            if card_type[x] == "C" or card_type[x] == "D":
                details_list.append(str(base64.b64decode(card_num[x]).decode('utf-8'))[-6:])
                #print(card_num[x])
    
    
    details_list.append(slot_user_cif)
    
    slot_user_inputs = [str(s) for s in slot_user_input_no.split() if s.isdigit()]
    for i in slot_user_inputs:
        if i in details_list:
            slot_entered_valid_details = "yes"
            slot_abort = "no"
    
    #print("details_list", details_list)
