def run():
    global slot_rabbit_account_block
    global slot_get_customer_info_response
    global slot_rabbit_account_block
    global slot_txn_log_to_producer
    global channel_id
    import re
    slot_rabbit_account_block="no"
    
    temp = re.sub(r"<\w*?:", "<", slot_get_customer_info_response)
    temp = re.sub(r"</\w*?:", "</", temp)
    
    #finding all accounts linked to the cif
    
    temp = temp.replace("</AccountIdentifier>","</AccountIdentifier>\n")
    for x in re.findall(r'<AccountIdentifier>(.*)</AccountIdentifier>',temp):
        if x.startswith('092'):
            slot_rabbit_account_block="yes"
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","0302 Invalid Response" + f" :  {slot_sia_initiation_channel}")
