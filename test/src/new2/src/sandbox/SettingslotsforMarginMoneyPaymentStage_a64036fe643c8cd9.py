def run():
    global slot_af_offer_amount
    global slot_profit_rate
    global slot_profitrate_temp_picsum
    global slot_profit_rate
    global slot_financeAmount
    global slot_correlation_id
    global slot_user_cif
    global slot_FinnOneAPSID
    global slot_NationId
    global slot_review_fullName
    global slot_email
    global slot_rmn_contry_code
    global channel_id
    global slot_user_moi_nationality
    global slot_user_nationality
    global slot_user_moi_nationality
    global slot_employerName
    global slot_monthly_salary
    global slot_margin_money
    global slot_contract_account
    global slot_cost_price
    global slot_sale_price
    global slot_tenor_selection
    global slot_tenor_code
    global slot_tenor_selection
    global slot_processing_fee
    global slot_profit_amount
    global slot_installment_frequency
    global slot_first_installment_amount
    global slot_last_installment_amount
    global slot_first_installment_date
    global slot_last_installment_date
    global slot_dealer_name
    global slot_car_make
    global slot_car_model
    global slot_car_year
    global slot_bookingDate
    global slot_fetch_productCode
    global slot_fetch_F1ProductCode
    global slot_customer_scheme
    global slot_review_customerSegment
    global slot_place_of_birth
    global slot_agentEmailId
    global slot_dpPaymentMode
    global slot_feePaymentMode
    global slot_preferred_payment_mode
    global slot_uaepgs_Description
    global slot_log_payment_pending
    global slot_total_margin_money
    global slot_preferred_payment_mode
    global slot_uaepgs_BillReference
    global slot_FinnOneAPSID
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_NationId
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_installment_frequency
    global slot_installment_frequency
    global slot_fetch_app_response
    global slot_total_margin_money
    global slot_uaepgs_Description
    global slot_log_payment_pending
    global slot_preferred_payment_mode
    global slot_preferred_payment_mode
    global slot_txn_log_to_producer
    global slot_transaction_id
    global slot_email
    global slot_margin_money
    global slot_processing_fee
    global slot_preferred_payment_mode
    global slot_dpPaymentMode
    global slot_uaepgs_Description
    global slot_log_payment_pending
    global slot_uaepgs_Description
    global slot_log_payment_pending
    global slot_preferred_payment_mode
    global channel_id
    global slot_margin_money
    global slot_preferred_payment_mode
    global slot_feePaymentMode
    global slot_uaepgs_Description
    global slot_log_payment_pending
    global slot_uaepgs_Description
    global slot_transaction_id
    global slot_processing_fee
    global slot_log_payment_pending
    global slot_margin_money
    global slot_processing_fee
    global slot_transaction_id
    global slot_transaction_id
    global slot_transaction_id
    financeInformation = get_element_from_dict(slot_fetch_app_response, "financeInformation")
    financeAmount = get_element_from_dict(financeInformation, "financeAmount")
    slot_af_offer_amount = customize_amount(financeAmount)
    slot_profit_rate = get_element_from_dict(get_element_from_dict(financeInformation, "profits"), "profitRate")
    slot_profitrate_temp_picsum = slot_profit_rate
    slot_financeAmount = financeAmount
    individual = get_element_from_dict(slot_fetch_app_response, "individual")
    
    
    
    slot_correlation_id = slot_transaction_id[:8] + '-' + slot_transaction_id[8:12] + '-' + slot_transaction_id[12:16] + '-' + slot_transaction_id[16:20] + '-' + slot_transaction_id[20:]
    
    
    
    temp_cust_info = get_element_from_dict(slot_fetch_app_response, "customerInformation")
    
    slot_user_cif = get_element_from_dict(temp_cust_info, "customerId")
    slot_FinnOneAPSID = get_element_from_dict(financeInformation, "financeApplicationId")
    
    slot_NationId = ""
    identityInformation = get_element_from_dict(slot_fetch_app_response, "identityInformation")
    if identityInformation["identityType"] == "NATIONALID":
        slot_NationId = identityInformation["identityNumber"]
    
    slot_review_fullName = get_element_from_dict(slot_fetch_app_response, "fullName")
    
    contactInformation = get_element_from_dict(slot_fetch_app_response, "contactInformation")
    
    slot_email = ""
    for item in contactInformation:
        if item["contactType"] == "EMAIL":
            slot_email = item["primaryContactValue"]
    
    slot_rmn_contry_code = channel_id
    
    
    # user_moi_nationality = get_element_from_dict(temp_cust_info, "moiNationalityCode")
    # slot_user_nationality = get_country_details_from_dict("id", user_moi_nationality, "code")
    slot_user_moi_nationality = get_element_from_dict(temp_cust_info, "moiNationalityCode")
    slot_user_nationality = slot_user_moi_nationality
    slot_employerName = get_element_from_dict(temp_cust_info, "placeOfWork")
    slot_monthly_salary = get_element_from_dict(temp_cust_info, "income")
    slot_margin_money = get_element_from_dict(temp_cust_info, "marginMoney")
    slot_contract_account = get_element_from_dict(slot_fetch_app_response, "accountNumber")
    
    
    asset_information = get_element_from_dict(slot_fetch_app_response, "assetInformation")
    slot_cost_price = get_element_from_dict(asset_information, "costPrice")
    slot_sale_price = get_element_from_dict(asset_information, "salePrice")
    slot_tenor_selection = get_element_from_dict(financeInformation, "tenorInMonths")
    slot_tenor_code = slot_tenor_selection
    slot_processing_fee = get_element_from_dict(financeInformation, "processingFee")
    
    installment_information = get_element_from_dict(slot_fetch_app_response, "installment")
    slot_profit_amount = get_element_from_dict(installment_information, "profitAmount")
    installment_freq = get_element_from_dict(installment_information, "installmentFreq")
    slot_installment_frequency = ""
    
    temp_freq_dict = {
        "M": "MONTHLY",
        "B": "BULLET",
        "Q": "QUARTERLY",
        "H": "HALF YEARLY",
        "A": "ANNUALLY",
        "S": "SEMI MONTHLY"
    }
    
    if installment_freq.upper() in temp_freq_dict:
        slot_installment_frequency = temp_freq_dict[installment_freq.upper()]
    else:
        slot_installment_frequency = "MONTHLY"
    
    slot_first_installment_amount = get_element_from_dict(installment_information, "firstInstallmentAmount")
    slot_last_installment_amount = get_element_from_dict(installment_information, "finalEMIAmount")
    slot_first_installment_date = get_element_from_dict(installment_information, "StartDate")
    slot_last_installment_date = get_element_from_dict(installment_information, "maturityDate")
    
    slot_dealer_name = get_element_from_dict(asset_information, "DealerName")
    slot_car_make = get_element_from_dict(asset_information, "CarMake")
    slot_car_model = get_element_from_dict(asset_information, "CarModel")
    slot_car_year = get_element_from_dict(asset_information, "CarYear")
    
    
    bookingDate = str(get_current_uae_date()[1]).split()[0]
    slot_bookingDate = datetime.strptime(str(bookingDate), "%Y-%m-%d").strftime("%Y%m%d")
    
    slot_fetch_productCode = get_element_from_dict(financeInformation, "productCode")
    slot_fetch_F1ProductCode = get_element_from_dict(financeInformation, "F1ProductCode")
    slot_customer_scheme = get_element_from_dict(financeInformation, "schemeType")
    slot_review_customerSegment = get_element_from_dict(slot_fetch_app_response, "customerSegment")
    slot_place_of_birth = "" # setting empty as fetch is not returning value
    # slot_user_moi_nationality = get_element_from_dict(slot_fetch_app_response, "moiNationalityCode")
    # slot_user_nationality = ""
    # if slot_user_moi_nationality:
    #     slot_user_nationality = get_country_details_from_dict("id", slot_user_moi_nationality, "code")
    
    slot_agentEmailId = "crm3@dib.ae"
    
    slot_dpPaymentMode = get_element_from_dict(financeInformation, "dpPaymentMode") # CS - Cash, AC - Account
    slot_feePaymentMode = get_element_from_dict(financeInformation, "feePaymentMode")
    
    slot_preferred_payment_mode = ""
    slot_uaepgs_Description = ""
    slot_log_payment_pending = ""
    
    slot_total_margin_money = float(slot_margin_money) + float(slot_processing_fee) 
    
    if slot_total_margin_money > 0:
    
        if float(slot_margin_money) > 0:
            slot_preferred_payment_mode = slot_dpPaymentMode
            slot_uaepgs_Description = "DIB Auto Fin. Downpayment"
            slot_log_payment_pending = "Down Payment"
    
        elif float(slot_processing_fee) > 0:
            slot_preferred_payment_mode = slot_feePaymentMode
            slot_uaepgs_Description = "DIB Auto Fin. Processing Fee"
            slot_log_payment_pending = "Processing Fee"
        
        slot_uaepgs_Description = "DIB Auto Fin. Downpayment and Processing Fee" if float(slot_margin_money) > 0 and float(slot_processing_fee) > 0 else slot_uaepgs_Description
        slot_log_payment_pending = "Down Payment and Processing Fee" if slot_uaepgs_Description == "DIB Auto Fin. Downpayment and Processing Fee" else slot_log_payment_pending
    
    else:
        slot_preferred_payment_mode = "abort"
    
    slot_preferred_payment_mode = slot_preferred_payment_mode.lower()
    slot_uaepgs_BillReference = slot_FinnOneAPSID
    
    if slot_preferred_payment_mode in ["cs", "ac"]:
        slot_txn_log_to_producer = log_stage(channel_id,"Final Response","System Aborted", f"Application In Progress - {slot_log_payment_pending} To Be Paid")
