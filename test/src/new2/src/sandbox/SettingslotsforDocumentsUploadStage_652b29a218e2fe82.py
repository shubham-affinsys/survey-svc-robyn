def run():
    global slot_af_offer_amount
    global slot_profit_rate
    global slot_profitrate_temp_picsum
    global slot_profit_rate
    global slot_profitrate_temp_picsum_pa
    global slot_tenor_selection
    global slot_tenor_code
    global slot_tenor_selection
    global slot_FirstInstallmentAmount_temp
    global slot_financeAmount
    global slot_place_of_birth
    global slot_user_cif
    global slot_NationId
    global slot_FinnOneAPSID
    global slot_facematch_review
    global slot_correlation_id
    global slot_facematch_review
    global slot_customerType
    global slot_review_customerSegment
    global slot_branchId
    global slot_review_fullName
    global slot_rmn_contry_code
    global channel_id
    global slot_email
    global slot_user_moi_nationality
    global slot_user_nationality
    global slot_user_moi_nationality
    global slot_accountType
    global slot_iban
    global slot_bookingDate
    global slot_fetch_productCode
    global slot_fetch_F1ProductCode
    global slot_customer_scheme
    global slot_salesCode
    global slot_promoCode
    global slot_loanPurpose
    global slot_agentEmailId
    global slot_employerCode
    global slot_employerName
    global slot_af_review_status
    global slot_fetch_app_response
    global slot_user_cif
    global slot_fetch_app_response
    global slot_NationId
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_fetch_app_response
    global slot_iban
    global slot_acc_iban_number
    global slot_accountType
    global slot_profit_rate
    global slot_customer_type_core
    global slot_transaction_id
    global slot_email
    global slot_customer_type_core
    global slot_ll_customer_type
    global slot_fetch_app_response
    global slot_profit_rate
    global slot_tenor_selection
    global slot_fetch_app_response
    global slot_transaction_id
    global slot_acc_type
    global slot_transaction_id
    global slot_transaction_id
    global slot_transaction_id
    financeInformation = get_element_from_dict(slot_fetch_app_response, "financeInformation")
    financeAmount = get_element_from_dict(financeInformation, "financeAmount")
    slot_af_offer_amount = customize_amount(financeAmount)
    slot_profit_rate = get_element_from_dict(get_element_from_dict(financeInformation, "profits"), "profitRate")
    slot_profitrate_temp_picsum = slot_profit_rate
    slot_profitrate_temp_picsum_pa = str(slot_profit_rate) + "% pa"
    slot_tenor_selection = get_element_from_dict(financeInformation, "tenorInMonths")
    slot_tenor_code = slot_tenor_selection
    slot_FirstInstallmentAmount_temp = customize_amount(calculate_emi(float(financeAmount), float(slot_profit_rate), int(slot_tenor_selection)))
    slot_financeAmount = financeAmount
    slot_place_of_birth = "" # passing empty as Fetch is not returning
    
    slot_user_cif = slot_user_cif if slot_customer_type_core == "etb" else "NTB"
    identityInformation = get_element_from_dict(slot_fetch_app_response, "identityInformation")
    
    slot_NationId = ""
    if identityInformation["identityType"] == "NATIONALID":
        slot_NationId = identityInformation["identityNumber"]
    
    slot_FinnOneAPSID = get_element_from_dict(financeInformation, "financeApplicationId")
    slot_facematch_review = get_element_from_dict(slot_fetch_app_response, "")
    
    
    individual = get_element_from_dict(slot_fetch_app_response, "individual")
    
    slot_correlation_id = slot_transaction_id[:8] + '-' + slot_transaction_id[8:12] + '-' + slot_transaction_id[12:16] + '-' + slot_transaction_id[16:20] + '-' + slot_transaction_id[20:]
    contactInformation = get_element_from_dict(slot_fetch_app_response, "contactInformation")
    
    
    slot_facematch_review = ""
    slot_customerType = "I"
    slot_review_customerSegment = get_element_from_dict(slot_fetch_app_response, "customerSegment")
    slot_branchId = "1"
    slot_review_fullName = get_element_from_dict(slot_fetch_app_response, "fullName")
    slot_rmn_contry_code = channel_id
    # slot_rmn wihtout country code
    slot_email = ""
    for item in contactInformation:
        if item["contactType"] == "EMAIL":
            slot_email = item["primaryContactValue"]
    
    
    slot_user_moi_nationality = get_element_from_dict(slot_fetch_app_response, "moiNationalityCode")
    # slot_user_nationality = get_country_details_from_dict("id", slot_user_moi_nationality, "code")
    slot_user_nationality = slot_user_moi_nationality
    # if slot_user_moi_nationality:
    #     slot_user_nationality = get_country_details_from_dict("id", slot_user_moi_nationality, "code")
    
    
    slot_accountType = ""
    slot_iban = ""
    
    
    if slot_customer_type_core == "etb" and slot_ll_customer_type == "stl":
        slot_iban = slot_acc_iban_number
        slot_accountType = "SAVING" if slot_acc_type[:2] == "SA" else "CURRENT"
    
    bookingDate = str(get_current_uae_date()[1]).split()[0]
    slot_bookingDate = datetime.strptime(str(bookingDate), "%Y-%m-%d").strftime("%Y%m%d")
    
    slot_fetch_productCode = get_element_from_dict(financeInformation, "productCode")
    slot_fetch_F1ProductCode = get_element_from_dict(financeInformation, "F1ProductCode")
    slot_customer_scheme = get_element_from_dict(financeInformation, "schemeType")
    
    slot_salesCode = ""
    slot_promoCode = ""
    
    slot_loanPurpose = "Auto Loan"
    slot_agentEmailId = "crm3@dib.ae"
    slot_employerCode = ""
    slot_employerName = get_element_from_dict(get_element_from_dict(slot_fetch_app_response, "employments"), "placeOfWork")
    
    slot_af_review_status = "referral" if get_element_from_dict(slot_fetch_app_response, "templateId") == "REFERRAL" else "autopass"
