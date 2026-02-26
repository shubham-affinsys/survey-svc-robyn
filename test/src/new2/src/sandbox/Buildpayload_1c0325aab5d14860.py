def run():
    global slot_row
    global slot_user_offer_image_desc
    global slot_logo
    global slot_max_eligible_amount
    global slot_terms_and_conditions
    global slot_row
    global slot_row
    global slot_row
    global slot_terms_and_conditions
    global slot_row
    global slot_row
    global slot_row
    global slot_row
    global slot_row
    global slot_row
    slot_row = {}
        
    slot_row["client"] = "dib"
    slot_row["txn_template"] = "offers_gifts"
    slot_row["data"] = {}
    
    slot_row["data"]["title"] = slot_user_offer_image_desc
    slot_row["data"]["currency"] = "AED"
    slot_row["data"]["logo"] = slot_logo
    slot_row["data"]["amount"] = slot_max_eligible_amount
    slot_row["data"]["t&c"] = slot_terms_and_conditions
    
    
    
    print("slot_terms_and_conditions ===> 2",slot_terms_and_conditions)
    
    print("slot_row ==>",slot_row)
