def run():
    global slot_reinput
    global slot_user_selected_offer
    global slot_reinput
    # print("User choice ===> ", slot_user_selected_offer)
    # print("Offers dict ===> ", slot_user_offers_dict)
    slot_reinput = "yes"
    if slot_user_selected_offer in ["pac", "cash card","easy payment plan", "PAC","pf","ccstl"]:
        # print("user entered valid input.. proceed to set the offer..")
        slot_reinput = "no"
    else:
        # print("invalid input... ask again..")
        pass
    
    
    
