def run():
    global slot_abort
    global slot_msg
    global slot_row
    global slot_acc_num
    global slot_acc_summary_response
    global slot_row
    global slot_acc_statement_title
    global slot_abort
    global slot_row
    global slot_acc_type
    global slot_acc_num
    global slot_msg
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global slot_msg
    global slot_abort
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_acc_num
    global slot_row
    global slot_acc_num
    global slot_acc_num
    import json
    from datetime import datetime
    response_dict_stmt=xml_to_dict(slot_acc_summary_response)
    #print(json.dumps(response_dict_stmt, indent=4))
    slot_abort = "yes"
    slot_msg = ""
    slot_row = []
    try:
        if get_value_of(response_dict_stmt,"MessageResponseBody").get("AccountTransactionSummary"):
            slot_abort = "no"
            stmt_entries = get_value_of(response_dict_stmt,"AccountStatements") if type(get_value_of(response_dict_stmt,"AccountStatements")) is list else [get_value_of(response_dict_stmt,"AccountStatements")]
            # for x in get_value_of(response_dict_stmt,"AccountStatements"):
            for x in stmt_entries:
                acc_num = x.get("AccountIdentifier")
                cd_symbol = ""
                if x.get("DrCrIndicator") == "D":
                    cd_symbol = "-"
                else:
                    cd_symbol = "+"
                temp = x.get("TransactionDescription")
                slot_row.append({
                    "transaction_mode": temp if len(temp)<20 else (temp[:18]+"..."),
                    "transaction_date": datetime.strptime(x.get("TransactionDate"), '%Y%m%d').strftime('%d/%m/%Y'),
                    "currency": x.get("Currency"),
                    "amount": cd_symbol + f'{float(x.get("TransactionAmount")):,.2f}'
                })
        
        elif get_value_of(response_dict_stmt,"FaultDetails").get("ErrorCode"):
            slot_msg = get_value_of(response_dict_stmt,"ErrorDescription")
        #slot_row = json.dumps(slot_row)  
        #print("statement test",slot_row)
        #print("abort msg",slot_abort)
        slot_acc_statement_title = slot_acc_type + " Account"
        #print("slot_acc_statement_title", slot_acc_statement_title)
    except:
        if get_value_of(response_dict_stmt,"FaultDetails").get("ErrorCode"):
            #slot_msg = get_value_of(response_dict_stmt,"ErrorDescription")
            slot_msg = "You do not have any transaction"
            slot_abort = "yes"
            #slot_logging_to_producer = log_stage("Fetch Transaction Data","No Transaction Found")
            #slot_final_status="User Aborted"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Transaction Found")
        else:
            slot_msg = "You don't have any account in DIB to show the last 5 transaction"
            slot_abort = "yes"
            #slot_logging_to_producer = log_stage("Fetch Transaction Data","No Transaction Found")
            #slot_final_status="User Aborted"
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: No Transaction Found")
    #slot_row = json.dumps(slot_row)       
    slot_acc_num = slot_acc_num[:3] + "-" + slot_acc_num[3:6]+"-"+slot_acc_num[6:8]+"XXXXX-"+ slot_acc_num[-2:]      
