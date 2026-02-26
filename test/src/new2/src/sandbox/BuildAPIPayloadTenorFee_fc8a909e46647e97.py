def run():
    global slot_abort
    global slot_tenor_list
    global slot_msg
    global slot_user_tenor_dict
    global slot_user_tenor_list
    global slot_tenor_code
    global slot_tenor_desc
    global slot_instalment_amt
    global slot_one_acc
    global slot_interactive_list_title
    global slot_abort
    global slot_tenor_string
    global slot_user_tenor_dict
    global slot_tenor_list
    import json
    
    slot_abort = "yes"
    slot_tenor_list = []
    slot_msg = ""
    slot_user_tenor_dict = {}
    slot_user_tenor_list = []
    slot_tenor_code = ""
    slot_tenor_desc = ""
    slot_instalment_amt = ""
    slot_one_acc = None
    # slot_interactive_list_title = "Select a Transaction"
    slot_interactive_list_title = "Tenure"
    # interactive_list_subtitle = ""
    
    tenure_data = slot_tenor_string.split("|")
    tenure_dict = {x.split(":")[0]:x.split(":")[-1] for x in tenure_data}
    tenure_list = sorted([int(x.split(":")[0]) for x in tenure_data], reverse=True)
    tenure_list = list(map(str, tenure_list))
        # tenure_button_dict = [f"{str(x)} MONTHS" for x in tenure_list]
    
        
        
    
    for tenure in tenure_list:
        slot_abort = "no"
        slot_user_tenor_dict[tenure.split(" ")[0]] ={
                "tenor_code": tenure.split(" ")[0],
                #"tenor_desc":  f"{tenure} MONTHS",
                "tenor_desc":  f"{tenure} Months",
                "instalment_amt": tenure_dict.get(tenure)
            }
        slot_tenor_list.append({
            #"title": f"{tenure} MONTHS",
            "title": f"{tenure} Months",
            "payload": tenure.split(" ")[0],
            "description":"",
            "type": "payload"
            })
    
    
    
    
    """for x in temp:
            print(x)
            tenor_desc = x.get("TenorDescription")
            slot_user_tenor_dict[tenor_desc] = {
    
                "tenor_code": x.get("TenorCode"),
                "tenor_desc": tenor_desc
            }
            slot_user_tenor_list.append(tenor_desc)
            # tenor_code = x.get("tenor_code")
            slot_tenor_list.append({
                "title": tenor_desc,
                "payload": tenor_desc,
                "type": "payload"
            })
    
        if len(slot_user_tenor_list) == 1:
            slot_abort = "one_tenor"
            slot_tenor_code = slot_user_tenor_dict[slot_user_tenor_list[0]]["tenor_code"]
            slot_tenor_desc = slot_user_tenor_dict[slot_user_tenor_list[0]]["tenor_desc"]
            slot_one_acc = "yes"
    
        if len(slot_user_tenor_list) == 0:
            slot_abort = "no_tenor"
    
    # elif get_value_of(response_tenor_fee,"FaultDetails").get("ErrorCode"):
    else:
        slot_msg = get_value_of(response_tenor_fee, "StatusDesc")
    """
