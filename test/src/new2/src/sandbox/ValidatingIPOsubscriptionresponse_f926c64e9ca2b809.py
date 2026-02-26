def run():
    global slot_abort
    global slot_ipo_code
    global slot_ipo_active
    global slot_msg
    global slot_book_price
    global slot_min_amt
    global slot_max_amt
    global slot_amt_multiple
    global slot_ipo_req_type
    global slot_ipo_category
    global slot_ipo_tranche
    global slot_ipo_name
    global slot_allotment_date
    global slot_lead_bank_code
    global slot_receiving_bank_code
    global slot_subscription_charges
    global slot_ipo_data_dict
    global slot_ipo_selection_needed
    global slot_ipo_subs_response
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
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
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_current_date
    global slot_end_date
    global slot_start_date
    global slot_ipo_data_dict
    global slot_ipo_active
    global slot_txn_log_to_producer
    global slot_ipo_active
    global slot_abort
    global slot_ipo_active
    global slot_ipo_active
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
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
    global channel_id
    global slot_ipo_selection_needed
    global slot_current_date
    global slot_end_date
    global slot_current_date
    global slot_start_date
    global channel_id
    global slot_current_date
    global slot_end_date
    global slot_current_date
    global slot_start_date
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    global slot_ipo_data_dict
    import json
    from datetime import datetime
    
    response_dict_ipo_details = xml_to_dict(slot_ipo_subs_response)
    print(json.dumps(response_dict_ipo_details, indent=4))
    slot_abort = "yes"
    slot_ipo_code = ""
    slot_ipo_active = "no"
    slot_msg = ""
    slot_book_price = ""
    slot_min_amt = ""
    slot_max_amt = ""
    slot_amt_multiple = ""
    slot_ipo_req_type = ""
    slot_ipo_category = ""
    slot_ipo_tranche = ""
    slot_ipo_name = ""
    slot_allotment_date = ""
    slot_lead_bank_code = ""
    slot_receiving_bank_code = ""
    slot_subscription_charges = ""
    slot_ipo_data_dict = {}
    slot_ipo_selection_needed = "no"
    
    try:
        list_of_ipo = get_value_of(response_dict_ipo_details, "ListOfIPO")
        if list_of_ipo:
            if isinstance(list_of_ipo,list):
    
                for ipo in list_of_ipo:
                    slot_current_date = datetime.today().strftime("%Y-%m-%d")
                    slot_end_date = datetime.strptime((ipo["EndDate"]),'%d-%m-%Y').strftime("Y-%m-%d")
                    slot_start_date = datetime.strptime((ipo["StartDate"]), '%d-%m-%Y').strftime("%Y-%m-%d")
    
                    if slot_current_date <= slot_end_date and slot_current_date >= slot_start_date:
                        company_name = (ipo["CompanyName"]).lower()
                        slot_ipo_data_dict[company_name] = {}
                        slot_ipo_code = slot_ipo_data_dict[company_name]["slot_ipo_code"] = (ipo["ipoCode"])
                        slot_book_price = slot_ipo_data_dict[company_name]["slot_book_price"] = (ipo["BookPrice"])
                        slot_min_amt = slot_ipo_data_dict[company_name]["slot_min_amt"] = (ipo["MinAmount"])
                        slot_max_amt = slot_ipo_data_dict[company_name]["slot_max_amt"] = (ipo["MaxAmount"])
                        slot_amt_multiple = slot_ipo_data_dict[company_name]["slot_amt_multiple"] = (ipo["AmountMultiples"])
                        slot_start_date = slot_ipo_data_dict[company_name]["slot_start_date"] = datetime.strptime((ipo["StartDate"]), '%d-%m-%Y').strftime("%Y-%m-%d")
                        slot_end_date = slot_ipo_data_dict[company_name]["slot_end_date"] = datetime.strptime((ipo["EndDate"]),'%d-%m-%Y').strftime("Y-%m-%d")
                        slot_allotment_date = slot_ipo_data_dict[company_name]["slot_allotment_date"] = datetime.strptime((ipo["AllotmentDate"]), '%d-%m-%Y').strftime('%d %B %Y')
                        slot_current_date = slot_ipo_data_dict[company_name]["slot_current_date"] = datetime.today().strftime("%Y-%m-%d")
                        slot_ipo_category = slot_ipo_data_dict[company_name]["slot_ipo_category"] = (ipo["IPOCategory"])
                        slot_ipo_tranche = slot_ipo_data_dict[company_name]["slot_ipo_tranche"] = (ipo["IPOTranche"])
                        slot_ipo_req_type = slot_ipo_data_dict[company_name]["slot_ipo_req_type"] = (ipo["IPOReqType"])
                        slot_exchange_name = slot_ipo_data_dict[company_name]["slot_exchange_name"] = (ipo["ExchangeName"])
                        slot_ipo_name = slot_ipo_data_dict[company_name]["slot_ipo_name"] = (ipo["CompanyName"])
                        slot_lead_bank_code = slot_ipo_data_dict[company_name]["slot_lead_bank_code"] = (ipo["LeadBankCode"])
                        slot_receiving_bank_code = slot_ipo_data_dict[company_name]["slot_receiving_bank_code"] = (ipo["ReceivingBankCode"])
                        slot_subscription_charges = slot_ipo_data_dict[company_name]["slot_subscription_charges"] = (ipo["SubscriptionCharges"])
    
                if not slot_ipo_data_dict:
                    slot_ipo_active = "no"
                    slot_txn_log_to_producer = log_stage(
                        "Final Response",
                        "Goal Not Completed",
                        "Validation Failure: No Active IPO",
                    )
    
                else:
                    slot_ipo_active = "yes"
                    slot_abort = "no"
                    if len(slot_ipo_data_dict.keys()) > 1:
                        slot_ipo_selection_needed = "yes"
    
            else:
    
                slot_abort = "no"
                slot_ipo_code = get_value_of(response_dict_ipo_details,"ipoCode")
                slot_book_price = get_value_of(response_dict_ipo_details, "BookPrice")
                slot_min_amt = get_value_of(response_dict_ipo_details, "MinAmount")
                slot_max_amt = get_value_of(response_dict_ipo_details, "MaxAmount")
                slot_amt_multiple = get_value_of(response_dict_ipo_details, "AmountMultiples")
                slot_start_date = datetime.strptime(get_value_of(response_dict_ipo_details, "StartDate"), '%d-%m-%Y').strftime("%Y-%m-%d")
                slot_end_date = datetime.strptime(get_value_of(response_dict_ipo_details, "EndDate"),'%d-%m-%Y').strftime("Y-%m-%d")
                slot_allotment_date = datetime.strptime(get_value_of(response_dict_ipo_details, "AllotmentDate"), '%d-%m-%Y').strftime('%d %B %Y')
                slot_current_date = datetime.today().strftime("%Y-%m-%d")
                slot_ipo_category = get_value_of(response_dict_ipo_details, "IPOCategory")
                slot_ipo_tranche = get_value_of(response_dict_ipo_details, "IPOTranche")
                slot_ipo_req_type = get_value_of(response_dict_ipo_details, "IPOReqType")
                slot_exchange_name = get_value_of(response_dict_ipo_details,"ExchangeName")
                slot_ipo_name = get_value_of(response_dict_ipo_details, "CompanyName")
                slot_lead_bank_code = get_value_of(response_dict_ipo_details,"LeadBankCode")
                slot_receiving_bank_code = get_value_of(response_dict_ipo_details,"ReceivingBankCode")
                slot_subscription_charges = get_value_of(response_dict_ipo_details,"SubscriptionCharges")
    
                if slot_current_date <= slot_end_date and slot_current_date >= slot_start_date:
                    slot_ipo_active = "yes"
                else:
                    slot_ipo_active = "no"
                    slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Active IPO")
    
        elif get_value_of(response_dict_ipo_details, "errors").get("ErrorCode"):
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_ipo_details, "ErrorDescription")
            # slot_txn_log_to_producer = log_stage( "Fetch Transaction Data", "System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","IPO Subscription Details API Failed")
    
        else:
            slot_abort = "yes"
            slot_msg = "You don't have any active IPO"
            # slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Active IPO")
    
    except Exception as e:
        print(e)
        slot_abort = "yes"
        slot_msg = "Currently we are upgrading our systems to serve you better and it will available soon. We apologize for any inconvenience caused."
        slot_txn_log_to_producer = log_stage( "Final Response", "System Aborted","Invalid IPO List response")
    
    # print("ipo active", slot_ipo_active)
    # print("ipo name", slot_ipo_name)
    # print("ipo Allotment Date", slot_allotment_date)
    
