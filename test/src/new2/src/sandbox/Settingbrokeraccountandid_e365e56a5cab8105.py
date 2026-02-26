def run():
    global slot_invalid_choice
    global slot_invalid_choice
    global slot_broker_acc
    global slot_broker_id
    global slot_broker_acc
    global slot_broker_id
    global slot_brokerage_firm
    global slot_broker_list
    global slot_broker_dict
    global slot_brokerage_firm
    global slot_broker_dict
    global slot_brokerage_firm
    slot_invalid_choice = "yes"
    
    if slot_brokerage_firm.lower() in [i["payload"].lower() for i in slot_broker_list]:
        slot_invalid_choice = "no"
        slot_broker_acc = slot_broker_dict[slot_brokerage_firm]["broker_acc_num"]
        slot_broker_id = slot_broker_dict[slot_brokerage_firm]["broker_id"]
        
        print("broker acc",slot_broker_acc)
        print("broker id",slot_broker_id)
