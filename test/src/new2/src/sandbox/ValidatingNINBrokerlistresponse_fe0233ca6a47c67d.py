def run():
    global slot_abort
    global slot_msg
    global slot_broker_list
    global slot_broker_dict
    global slot_user_broker_list
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_nin_broker_list_res
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_interactive_list_title
    global slot_broker_acc
    global slot_broker_id
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global slot_broker_dict
    global slot_broker_list
    global channel_id
    global slot_user_broker_list
    global slot_broker_list
    global slot_broker_dict
    global slot_broker_dict
    global slot_user_broker_list
    global slot_user_broker_list
    import json
    response_dict_broker_list=xml_to_dict(slot_nin_broker_list_res)
    #print(json.dumps(response_dict_broker_list, indent=4))
    slot_abort = "no"
    slot_msg = ""
    slot_broker_list = []
    slot_broker_dict = {}
    slot_user_broker_list = []
    slot_interactive_list_title = "Brokerage Firm"
    interactive_list_subtitle = ""
    try:
        if get_value_of(response_dict_broker_list,"return").get("brokerDetails"):
            if type(get_value_of(response_dict_broker_list,"brokerDetails"))!= list:
                temp=[]
                temp.append(get_value_of(response_dict_broker_list,"brokerDetails"))
            else:
                temp=get_value_of(response_dict_broker_list,"brokerDetails")
            slot_abort = "no"    
            for x in temp:
                slot_broker_dict[x["brokerName"]] = {
                        "broker_name": x.get("brokerName"),    
                        "broker_acc_num": x.get("brokerAccount"),
                        "broker_id": x.get("brokerCode")
                    }
                slot_user_broker_list.append(x.get("brokerName"))
                broker_name = x.get("brokerName")
                slot_interactive_list_title = "Brokerage Firm"
                slot_broker_list.append({
                    "title": broker_name if len(broker_name)<20 else (broker_name[:18]+".."),
                    "description":"",
                    "payload": x.get("brokerName"),
                    "type": "payload"})
            
            if len(slot_broker_list) == 1:
                slot_broker_acc = slot_broker_dict[slot_user_broker_list[0]]["broker_acc_num"]
                slot_broker_id = slot_broker_dict[slot_user_broker_list[0]]["broker_id"]
     
    
                
        elif get_value_of(response_dict_broker_list,"return").get("status") == "0001":
            slot_abort = "yes"
            slot_msg = get_value_of(response_dict_broker_list,"description")
            #slot_txn_log_to_producer = log_stage("Fetch Transaction Data","System Aborted")
            slot_txn_log_to_producer = log_stage("Final Response","System Aborted","NIN Broker List API Failed")
            #slot_final_status="System Aborted"
            
    except:
        slot_abort = "yes"
        slot_msg = "NIN Could not be Validated"
        slot_txn_log_to_producer = log_stage("Final Response","User Aborted",None)
        #slot_final_status="User Aborted"
        
    #print("brokerage list",slot_broker_list)
    
