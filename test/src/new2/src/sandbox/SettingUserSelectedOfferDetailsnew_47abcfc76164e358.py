def run():
    global slot_is_picsum_required
    global slot_user_final_offer
    global slot_user_selected_offer
    global slot_user_offers_dict
    global slot_user_selected_offer
    global slot_user_final_offer
    global slot_pac_TransactionType
    global slot_user_final_offer
    global slot_is_picsum_required
    global slot_user_selected_offer
    global slot_user_final_offer
    global slot_nbo_TransactionType
    global slot_user_final_offer
    global slot_nbo_TransactionType
    global slot_user_final_offer
    global slot_user_offer_desc
    global slot_user_offer_image_desc
    global slot_max_eligible_amount
    global slot_terms_and_conditions
    global slot_user_final_offer
    global slot_user_offer_desc
    global slot_user_offer_image_desc
    global slot_max_eligible_amount
    global slot_terms_and_conditions
    global slot_total_offers_available
    global slot_total_offers_available
    global slot_user_selected_offer
    global slot_user_selected_offer
    user_chosen_offer_details = slot_user_offers_dict[str(slot_total_offers_available.index(slot_user_selected_offer.upper()))]
    # print("user_chosen_offer_details ===> ", user_chosen_offer_details)
    slot_is_picsum_required = "yes"
    slot_user_final_offer = ""
    
    #if slot_total_offers_available[int(slot_user_selected_offer)-1] == "PAC":
    if slot_user_selected_offer in ["pac", "PAC"]:
        # print("user chosen pre approved card offer...")
        slot_user_final_offer = "PAC"
        slot_pac_TransactionType = "InstantCardIssuance"
    #elif slot_total_offers_available[int(slot_user_selected_offer)-1] == "EPP":
    elif slot_user_selected_offer == "easy payment plan":
        # print("user chosen equal payment plan")
        slot_user_final_offer = "EPP"
        slot_nbo_TransactionType = "EPP-NBO"
    else:
        # print("user chosen cash on card offer..")
        slot_user_final_offer = "COC"
        slot_nbo_TransactionType = "COC-NBO"
    slot_user_selected_offer = str(slot_total_offers_available.index(slot_user_selected_offer.upper())+1)
    # print("setting details for --> ", slot_user_final_offer)
    if slot_user_final_offer in ["COC", "PAC"]:
        # print("setting details for picsum image...")
        if slot_user_final_offer == "COC":
            # print("user selected cash on card...")
            amount = user_chosen_offer_details["EligibleAmount"]
            slot_user_offer_desc = user_chosen_offer_details["CampaignName"]
            slot_user_offer_image_desc = user_chosen_offer_details["CampaignName"]
            slot_max_eligible_amount = customize_amount(amount) if amount else "0"
            slot_terms_and_conditions = "subject to Credit Bureau check and banks T&C"
        elif slot_user_final_offer == "PAC":
            # print("user selected pre approved card..")
            amount = user_chosen_offer_details["RField4"]
            slot_user_offer_desc = "Pre-Approved Credit Card Offer"
            slot_user_offer_image_desc = "Pre-Approved Credit Card Offer"
            slot_max_eligible_amount = customize_amount(amount) if amount else "0"
            slot_terms_and_conditions = "subject to Credit Bureau check and banks T&C"
    else:
        # print("for epp there is no picsum image.. show utter directly..")
        slot_is_picsum_required = "no"
        
    # print("slot_is_picsum_required ==> ", slot_is_picsum_required)
