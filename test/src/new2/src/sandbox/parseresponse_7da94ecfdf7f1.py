def run():
    global slot_msg
    global slot_user_cif
    global slot_abort
    global slot_debug
    global slot_first_name
    global slot_last_name
    global slot_get_customer_info_response
    global slot_user_cif
    global slot_abort
    global slot_debug
    global slot_last_name
    global slot_first_name
    global slot_msg
    global slot_last_name
    global slot_first_name
    global slot_last_name
    global slot_first_name
    global slot_last_name
    response_dict=xml_to_dict(slot_get_customer_info_response)
    #print(json.dumps(response_dict, indent=4))
    
    slot_msg = ""
    slot_user_cif = ""
    slot_abort = "yes"
    slot_debug = ""
    slot_first_name = ""
    slot_last_name = ""
    
    try:
        PersonName = get_value_of(response_dict,"PersonName")
        if type(PersonName)!=list:
            name_dict = []
            name_dict.append(PersonName)
        else:
            name_dict = PersonName
        for i in name_dict:
            if i.get("InLanguage") == "ENGLISH":
                # slot_last_name = i.get("LastName","")
                # slot_first_name = i.get("FirstName",slot_last_name)
                slot_last_name = i.get("LastName","")
                slot_first_name = i.get("FirstName",slot_last_name)
                break
            else:
                slot_last_name = ""
                slot_first_name = ""
    except:
        slot_last_name = ""
        slot_first_name = ""
    
    if get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "S":
        slot_user_cif = get_value_of(response_dict,"CustomerId")
        slot_abort = "no"
        slot_debug= "set"
    
    elif get_value_of(response_dict,"CustomersDetails").get("TransactionFlag") and get_value_of(response_dict,"CustomersDetails")["TransactionFlag"] == "F":
        slot_msg = get_value_of(response_dict,"ErrorDescription")
    
    
    #print("SLOT USER CIF", slot_user_cif)
