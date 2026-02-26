def run():
    global slot_9203_pp_TxnType
    global slot_9203_pp_Version
    global slot_9203_pp_DeliveryStatus
    global slot_9203_pp_MerchantId
    global slot_9203_pp_Password
    global slot_9203_pp_TxnRefNo
    global slot_9203_pp_TxnDateTime
    global slot_9203_pp_SecureHash
    global slot_9203_ServiceCode
    global slot_9203_XRef
    global slot_9203_UpBranch
    global slot_9203_ApplicationId
    global slot_FinnOneAPSID
    global slot_9203_FeeAmount
    global slot_processing_fee
    global slot_9203_DepAcctIdFrom_AccountId
    global slot_9203_DepAcctIdFrom_AccountCurrency
    global slot_9203_DepAcctIdFrom_BranchId
    global slot_9203_DepAcctIdTo_AccountId
    global slot_9203_DepAcctIdTo_AccountCurrency
    global slot_9203_DepAcctIdTo_BranchId
    global slot_9203_CurrencyAmount_Amount
    global slot_margin_money
    global slot_9203_CurrencyAmount_CurrencyRate
    global slot_9203_ACCTXNMIS_RELREF
    global slot_9203_ACCTXNMIS_RELATEDACC
    global slot_9203_BaseEnvironment_OriginatorName
    global slot_9203_BaseEnvironment_BankId
    global slot_9203_BaseEnvironment_NetworkRefId
    global slot_9203_RefId
    global slot_total_margin_money
    global slot_9203_Category
    global slot_9203_DueDate
    global slot_9203_InitialDate
    global slot_9203_ValueDate
    global slot_9203_TransactionCode
    global slot_9203_InStringCode
    global slot_9203_TransactionDesc
    global slot_9203_AdditionalText
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uae_pgs_callback_details
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uae_pgs_callback_details
    global slot_uaepgs_configs_params
    from datetime import datetime

    # slot_uaepgs_configs_params
    # slot_uae_pgs_callback_details

    slot_9203_pp_TxnType = slot_uaepgs_configs_params["pp_TxnType"]
    slot_9203_pp_Version = slot_uaepgs_configs_params["pp_Version"]
    slot_9203_pp_DeliveryStatus = "CFM"

    slot_9203_pp_MerchantId = slot_uaepgs_configs_params["pp_MerchantID"]
    slot_9203_pp_Password = slot_uaepgs_configs_params["pp_Password"]
    slot_9203_pp_TxnRefNo = slot_uae_pgs_callback_details["pp_TxnRefNo"]
    slot_9203_pp_TxnDateTime = slot_uae_pgs_callback_details["pp_TxnDateTime"]
    slot_9203_pp_SecureHash = ""
    slot_9203_ServiceCode = "DPASYSTEM"
    slot_9203_XRef = slot_uae_pgs_callback_details["pp_TxnRefNo"]
    slot_9203_UpBranch = slot_uaepgs_configs_params["UploadBranch"]
    slot_9203_ApplicationId = slot_FinnOneAPSID
    slot_9203_FeeAmount = slot_processing_fee
    slot_9203_DepAcctIdFrom_AccountId = slot_uaepgs_configs_params["WA_UAEPGSGL"]
    slot_9203_DepAcctIdFrom_AccountCurrency = "AED"
    slot_9203_DepAcctIdFrom_BranchId = slot_uaepgs_configs_params["WA_UAEPGSGLBranch"]


    slot_9203_DepAcctIdTo_AccountId = ""
    slot_9203_DepAcctIdTo_AccountCurrency = ""
    slot_9203_DepAcctIdTo_BranchId = ""



    slot_9203_CurrencyAmount_Amount = slot_margin_money
    slot_9203_CurrencyAmount_CurrencyRate = "1"

    slot_9203_ACCTXNMIS_RELREF = ""
    slot_9203_ACCTXNMIS_RELATEDACC = ""


    slot_9203_BaseEnvironment_OriginatorName = ""
    slot_9203_BaseEnvironment_BankId = slot_uae_pgs_callback_details["pp_BankID"]
    slot_9203_BaseEnvironment_NetworkRefId = slot_uaepgs_configs_params["WA_UAEPGSGL"]

    slot_9203_RefId = slot_total_margin_money
    slot_9203_Category = "D"
    slot_9203_DueDate = ""
    slot_9203_InitialDate = ""
    slot_9203_ValueDate = ""
    slot_9203_TransactionCode = ""
    slot_9203_InStringCode = ""
    slot_9203_TransactionDesc = ""
    slot_9203_AdditionalText = ""
