def run():
    global slot_abort
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    global slot_abort
    global slot_get_customer_info_response
    global slot_get_customer_info_response
    import re
    slot_abort="no"
    
    #Removing namespaces
    slot_get_customer_info_response = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    slot_get_customer_info_response = re.sub(r"</\w*?:", "</", slot_get_customer_info_response)
    
    #finding all accounts linked to the cif
    slot_get_customer_info_response = slot_get_customer_info_response.replace("</AccountIdentifier>","</AccountIdentifier>\n")
    if len(re.findall(r'<AccountIdentifier>(.*)</AccountIdentifier>',slot_get_customer_info_response))!=0:
        slot_abort ="yes"
