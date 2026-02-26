def run():
    global slot_FinnOneAPSID
    global slot_uaepgs_TxnReferenceNo
    global slot_uaepgs_MerchantID
    global slot_uaepgs_CreditAccountNo
    global slot_uaepgs_TxnDateTime
    global slot_uaepgs_TxnAmount
    global slot_total_margin_money
    global slot_uaepgs_BillReference
    global slot_uaepgs_AuthCode
    global slot_uaepgs_BankID
    global slot_uaepgs_MCC
    global slot_uaepgs_ProductID
    global slot_uaepgs_CustomerNo
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    global slot_uaepgs_configs_params
    from datetime import datetime
    
    slot_uaepgs_configs_params["pp_BillReference"] = slot_FinnOneAPSID
    slot_uaepgs_TxnReferenceNo = "DPA" + str(int(datetime.now().timestamp() * 1000))
    slot_uaepgs_MerchantID = slot_uaepgs_configs_params["pp_MerchantID"]
    slot_uaepgs_CreditAccountNo = slot_uaepgs_configs_params["WA_UAEPGSGL"]
    slot_uaepgs_TxnDateTime = datetime.today().strftime('%Y%m%d%H%M%S')
    slot_uaepgs_TxnAmount = slot_total_margin_money
    slot_uaepgs_BillReference = slot_uaepgs_configs_params["pp_BillReference"]
    slot_uaepgs_AuthCode = "AUTH"
    slot_uaepgs_BankID = "" # bank id of the selected bank
    slot_uaepgs_MCC = "MCC"
    slot_uaepgs_ProductID = slot_uaepgs_configs_params["WA_pp_ProductID"]
    slot_uaepgs_CustomerNo = "NTB"
