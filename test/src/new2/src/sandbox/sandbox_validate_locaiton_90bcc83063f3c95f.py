def run():
    global slot_reinput
    global slot_reinput
    global slot_company_selected
    global slot_ipo_code
    global slot_book_price
    global slot_min_amt
    global slot_max_amt
    global slot_amt_multiple
    global slot_start_date
    global slot_end_date
    global slot_allotment_date
    global slot_current_date
    global slot_ipo_category
    global slot_ipo_tranche
    global slot_ipo_req_type
    global slot_exchange_name
    global slot_ipo_name
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_subscription_charges
    global slot_company_selected
    global slot_company_buttons
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    global slot_ipo_data_dict
    global slot_company_selected
    slot_reinput = "yes"
    
    if slot_company_selected.lower() in [x.get("payload").lower() for x in slot_company_buttons]:
        slot_reinput = "no"
        slot_company_selected = slot_company_selected.lower()
        slot_ipo_code = slot_ipo_data_dict[slot_company_selected]["slot_ipo_code"]
        slot_book_price = slot_ipo_data_dict[slot_company_selected]["slot_book_price"]
        slot_min_amt = slot_ipo_data_dict[slot_company_selected]["slot_min_amt"]
        slot_max_amt = slot_ipo_data_dict[slot_company_selected]["slot_max_amt"]
        slot_amt_multiple = slot_ipo_data_dict[slot_company_selected]["slot_amt_multiple"]
        slot_start_date = slot_ipo_data_dict[slot_company_selected]["slot_start_date"]
        slot_end_date = slot_ipo_data_dict[slot_company_selected]["slot_end_date"]
        slot_allotment_date = slot_ipo_data_dict[slot_company_selected]["slot_allotment_date"]
        slot_current_date = slot_ipo_data_dict[slot_company_selected]["slot_current_date"]
        slot_ipo_category = slot_ipo_data_dict[slot_company_selected]["slot_ipo_category"]
        slot_ipo_tranche = slot_ipo_data_dict[slot_company_selected]["slot_ipo_tranche"]
        slot_ipo_req_type = slot_ipo_data_dict[slot_company_selected]["slot_ipo_req_type"]
        slot_exchange_name = slot_ipo_data_dict[slot_company_selected]["slot_exchange_name"]
        slot_ipo_name = slot_ipo_data_dict[slot_company_selected]["slot_ipo_name"]
        slot_lead_bank_code = slot_ipo_data_dict[slot_company_selected]["slot_lead_bank_code"]
        slot_receiving_bank_code = slot_ipo_data_dict[slot_company_selected]["slot_receiving_bank_code"]
        slot_subscription_charges = slot_ipo_data_dict[slot_company_selected]["slot_subscription_charges"]
    
