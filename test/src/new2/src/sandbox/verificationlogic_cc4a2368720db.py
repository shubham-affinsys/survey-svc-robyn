def run():
    global slot_abort
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_card_list_response
    global slot_final_status
    global slot_abort
    import re
    slot_abort="yes"
    
    #Removing namespaces
    slot_card_list_response = re.sub(r"<\w*?:", "<", slot_card_list_response)
    slot_card_list_response = re.sub(r"</\w*?:", "</", slot_card_list_response)
    
    #finding all cards last 6 digits linked to the cif
    slot_card_list_response = slot_card_list_response.replace("/CardNumber>","/CardNumber>\n")
    cards_list_number = re.findall(r'<CardNumber>(.*)</CardNumber>',slot_card_list_response)
    cards_list_status = re.findall(r'<CardStatus>(.*)</CardStatus>',slot_card_list_response)
    cards_list_cat = re.findall(r'<CardCategory>(.*)</CardCategory>',slot_card_list_response)
    cards_list_active = re.findall(r'<ActivationStatus>(.*)</ActivationStatus>',slot_card_list_response)
    
    if len(cards_list_number)!=0:
        for x in range(len(cards_list_number)):
            slot_final_status = "Success"
            if cards_list_status[x]=="NORMAL CARD":
                if cards_list_cat[x]=="Credit Card":
                    if cards_list_active[x]=="Active":
                        slot_abort="no"
                        break
