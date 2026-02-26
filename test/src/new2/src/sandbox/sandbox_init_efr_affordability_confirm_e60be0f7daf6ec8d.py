def run():
    global slot_facematch_done
    global slot_affordability_done
    global slot_contract_done
    global slot_1425_EventID
    global slot_1425_ServiceID
    global slot_1425_TransactionType
    global slot_1425_Remarks
    global slot_1425_productcode
    global slot_1425_producttype
    global slot_UAEResidentSince
    global slot_rmn_contry_code
    global channel_id
    slot_facematch_done = None
    slot_affordability_done = None
    slot_contract_done = None
    
    slot_1425_EventID = "100035"
    slot_1425_ServiceID = "1516"
    slot_1425_TransactionType = "CreditCardForSalaryTransferTransaction"
    
    slot_1425_Remarks = "STL CC"
    
    
    slot_1425_productcode = "PREAPPROVED"
    slot_1425_producttype = "CARDSTL"
    
    
    from datetime import datetime, timedelta
    slot_UAEResidentSince = (datetime.now() - timedelta(days=1)).strftime("%Y%m%d")
    # slot_UAEResidentSince = ""
    
    slot_rmn_contry_code = channel_id
    
    # ENV_HARDCODE_UAE_MOBILE_NUMBER = "yes"
     
    # if ENV_HARDCODE_UAE_MOBILE_NUMBER.lower() == "yes":
    #     slot_rmn = "0507704377"
    #     slot_rmn_contry_code = "971507704377"
