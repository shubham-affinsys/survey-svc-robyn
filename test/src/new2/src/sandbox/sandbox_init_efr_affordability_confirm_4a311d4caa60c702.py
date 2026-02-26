def run():
    global slot_1425_EventID
    global slot_1425_ServiceID
    global slot_1425_TransactionType
    global slot_1425_productcode
    global slot_1425_producttype
    global slot_1425_Remarks
    global slot_facematch_done
    global slot_affordability_done
    global slot_contract_done
    global slot_UAEResidentSince
    global slot_rmn_contry_code
    global channel_id
    # slot_facematch_done = None
    # slot_affordability_done = None
    # slot_contract_done = None
    
    slot_1425_EventID = "100035"
    slot_1425_ServiceID = "1428"
    slot_1425_TransactionType = "PersonalFinanceOfferForTopUpTransaction"
    
     
    
    slot_1425_productcode = "PREAPPROVED"
    slot_1425_producttype = "PF-TOPUP"
    slot_1425_Remarks = "Pre Approved PF Topup"
    
    
    slot_facematch_done = ""
    slot_affordability_done = ""
    slot_contract_done = ""
    
    from datetime import datetime, timedelta
    slot_UAEResidentSince = (datetime.now() - timedelta(days=367)).strftime("%Y%m%d")
    
    slot_rmn_contry_code = channel_id
    
    
    # 1234
        
        
        
