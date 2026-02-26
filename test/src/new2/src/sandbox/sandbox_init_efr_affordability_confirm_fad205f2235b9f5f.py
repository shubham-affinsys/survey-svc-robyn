def run():
    global slot_facematch_done
    global slot_affordability_done
    global slot_contract_done
    global slot_1425_EventID
    global slot_1425_ServiceID
    global slot_1425_TransactionType
    global slot_UAEResidentSince
    global slot_rmn_contry_code
    global channel_id
    slot_facematch_done = None
    slot_affordability_done = None
    slot_contract_done = None
    
    slot_1425_EventID = "100035"
    slot_1425_ServiceID = "1444"
    slot_1425_TransactionType = "PersonalFinanceForSTLTransaction"
    
    from datetime import datetime, timedelta
    slot_UAEResidentSince = (datetime.now() - timedelta(days=1)).strftime("%Y%m%d")
    
    slot_rmn_contry_code = channel_id
    
    # 1234
