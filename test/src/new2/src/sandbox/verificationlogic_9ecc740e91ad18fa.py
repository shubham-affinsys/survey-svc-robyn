def run():
    global slot_abort
    global slot_blocked_card_found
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
    global slot_card_list_response
    global slot_final_status
    global slot_abort
    import re
    slot_abort="yes"
    slot_blocked_card_found = "no"
    # Removing namespaces
    slot_card_list_response = re.sub(r"<\w*?:", "<", slot_card_list_response)
    slot_card_list_response = re.sub(r"</\w*?:", "</", slot_card_list_response)
    
    # finding all cards last 6 digits linked to the cif
    slot_card_list_response = slot_card_list_response.replace("/CardNumber>","/CardNumber>\n")
    cards_list_number = re.findall(r'<CardNumber>(.*)</CardNumber>',slot_card_list_response)
    cards_list_status = re.findall(r'<CardStatus>(.*)</CardStatus>',slot_card_list_response)
    cards_list_cat = re.findall(r'<CardCategory>(.*)</CardCategory>',slot_card_list_response)
    cards_list_active = re.findall(r'<ActivationStatus>(.*)</ActivationStatus>',slot_card_list_response)
    cards_list_cardType = re.findall(r"<CardType>(.*)</CardType>", slot_card_list_response)
    
    print("cards_list_CardType--->",cards_list_cardType)
    
    if len(cards_list_number)!=0:
        for x in range(len(cards_list_number)):
            slot_final_status = "Success"
            if (
                cards_list_status[x] == "NORMAL CARD"
                and cards_list_cat[x] == "Credit Card"
                and cards_list_active[x] == "Active"
            ):
                slot_abort = "no"
    
    #         elif cards_list_cardType[x] == "C" and cards_list_status[x] == "BLOCKED CARD":
    #             slot_blocked_card_found = "yes"
    
    # if slot_abort != "no":
    #     if slot_blocked_card_found == "yes":
    #         slot_abort = "blocked_card"
    
