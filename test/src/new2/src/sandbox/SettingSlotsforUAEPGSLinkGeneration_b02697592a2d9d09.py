def run():
    global slot_uaepgs_web_url
    global slot_uaepgs_AAAAAA
    global slot_uaepgs_Amount
    global slot_total_margin_money
    global slot_uaepgs_BankID
    global slot_uaepgs_CustomerCardNo
    global slot_uaepgs_Language
    global slot_uaepgs_MerchantID
    global slot_uaepgs_Password
    global slot_uaepgs_ProductID
    global slot_uaepgs_ReturnURL
    global slot_uaepgs_SubMerchantID
    global slot_uaepgs_SettlementExpiry
    global slot_uaepgs_TxnCurrency
    global slot_uaepgs_TxnDateTime
    global slot_uaepgs_TxnExpiryDateTime
    global slot_uaepgs_TxnRefNo
    global slot_uaepgs_TxnReferenceNo
    global slot_uaepgs_TxnType
    global slot_uaepgs_Version
    global slot_uaepgs_ppmbf_1
    global slot_uaepgs_ppmbf_2
    global slot_uaepgs_ppmbf_3
    global slot_uaepgs_ppmbf_4
    global slot_uaepgs_ppmbf_5
    global slot_uaepgs_ppmpf_1
    global slot_uaepgs_ppmpf_2
    global slot_uaepgs_ppmpf_3
    global slot_uaepgs_ppmpf_4
    global slot_uaepgs_ppmpf_5
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    slot_uaepgs_web_url = slot_uaepgs_configs_params["RedirectionURL"]
    slot_uaepgs_AAAAAA = slot_uaepgs_configs_params["AAAAAA"]
    slot_uaepgs_Amount = slot_total_margin_money
    slot_uaepgs_BankID = "" # Bank id is empty as bank selection happens in the web apge
    # slot_uaepgs_BillReference = slot_uaepgs_configs_params["pp_BillReference"]
    # slot_uaepgs_Description = slot_uaepgs_configs_params["pp_Description"]
    slot_uaepgs_CustomerCardNo = ""
    slot_uaepgs_Language = "EN"
    slot_uaepgs_MerchantID = slot_uaepgs_configs_params["pp_MerchantID"]
    slot_uaepgs_Password = slot_uaepgs_configs_params["pp_Password"]
    slot_uaepgs_ProductID = slot_uaepgs_configs_params["WA_pp_ProductID"]
    slot_uaepgs_ReturnURL = slot_uaepgs_configs_params["pp_ReturnURL"]
    slot_uaepgs_SubMerchantID = slot_uaepgs_configs_params["pp_SubMerchantID"]
    slot_uaepgs_SettlementExpiry = "" # 
    slot_uaepgs_TxnCurrency = slot_uaepgs_configs_params["pp_TxnCurrency"]
    _, current_date = get_current_uae_date()
    slot_uaepgs_TxnDateTime = str(current_date).replace("-", "").replace(" ", "").replace(":", "").split(".")[0]
    slot_uaepgs_TxnExpiryDateTime = slot_uaepgs_configs_params["pp_TxnExpiryDateTime"]
    slot_uaepgs_TxnRefNo = slot_uaepgs_TxnReferenceNo
    slot_uaepgs_TxnType = slot_uaepgs_configs_params["pp_TxnType"]
    slot_uaepgs_Version = slot_uaepgs_configs_params["pp_Version"]
    slot_uaepgs_ppmbf_1 = slot_uaepgs_configs_params["ppmbf_1"]
    slot_uaepgs_ppmbf_2 = slot_uaepgs_configs_params["ppmbf_2"]
    slot_uaepgs_ppmbf_3 = slot_uaepgs_configs_params["ppmbf_3"]
    slot_uaepgs_ppmbf_4 = slot_uaepgs_configs_params["ppmbf_4"]
    slot_uaepgs_ppmbf_5 = slot_uaepgs_configs_params["ppmbf_5"]
    slot_uaepgs_ppmpf_1 = slot_uaepgs_configs_params["ppmpf_1"]
    slot_uaepgs_ppmpf_2 = slot_uaepgs_configs_params["ppmpf_2"]
    slot_uaepgs_ppmpf_3 = slot_uaepgs_configs_params["ppmpf_3"]
    slot_uaepgs_ppmpf_4 = slot_uaepgs_configs_params["ppmpf_4"]
    slot_uaepgs_ppmpf_5 = slot_uaepgs_configs_params["ppmpf_5"]
