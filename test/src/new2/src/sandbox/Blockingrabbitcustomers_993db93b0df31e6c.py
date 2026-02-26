def run():
    global slot_rabbit_account_block
    global slot_get_customer_info_response
    global slot_rabbit_account_block
    import re
    slot_rabbit_account_block="no"
    
    temp = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    temp = re.sub(r"</\w*?:", "</", temp)
    
    #finding all accounts linked to the cif
    
    temp = temp.replace("</AccountIdentifier>","</AccountIdentifier>\n")
    for x in re.findall(r'<AccountIdentifier>(.*)</AccountIdentifier>',temp):
        if x.startswith('092'):
            slot_rabbit_account_block="yes"
