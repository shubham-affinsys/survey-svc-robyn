def run():
    global slot_abort
    global slot_tenor_list
    global slot_msg
    global slot_user_tenor_dict
    global slot_user_tenor_list
    global slot_tenor_code
    global slot_tenor_desc
    global slot_one_acc
    global slot_branch_id
    global slot_tenor_list_temp
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_tenor_list
    global slot_tenor_fee_response
    global slot_abort
    global slot_msg
    global slot_tenor_list
    global slot_abort
    global slot_interactive_list_title
    global slot_abort
    global slot_tenor_code
    global slot_tenor_desc
    global slot_one_acc
    global slot_abort
    global slot_user_tenor_dict
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_user_tenor_list
    global slot_tenor_list
    global slot_user_tenor_dict
    global slot_user_tenor_dict
    global slot_user_tenor_list
    global slot_user_tenor_list
    import json
    response_tenor_fee = xml_to_dict(slot_tenor_fee_response)
    # print(json.dumps(response_dict_bal, indent=4))
    slot_abort = "yes"
    slot_tenor_list = []
    slot_msg = ""
    slot_user_tenor_dict = {}
    slot_user_tenor_list = []
    slot_tenor_code = ""
    slot_tenor_desc = ""
    slot_one_acc = None
    slot_branch_id = ""
    slot_tenor_list_temp = []
    slot_interactive_list_title = "Tenure"
    interactive_list_subtitle = ""
    if get_value_of(response_tenor_fee, "MessageResponseBody").get("TenorDetails"):
        # if get_value_of(response_tenor_fee,"TenorDetails"):
        slot_abort = "no"
        print("slot_abort====>", slot_abort)
        temp = get_value_of(response_tenor_fee, "Tenor") if type(get_value_of(response_tenor_fee, "Tenor")) == list else [get_value_of(response_tenor_fee, "Tenor")]
        for x in temp:
            print(x)
            tenor_desc = x.get("TenorDescription")
            tenor_desc = tenor_desc.title()
            slot_user_tenor_dict[tenor_desc] = {
    
                "tenor_code": x.get("TenorCode"),
                "tenor_desc": tenor_desc
            }
            slot_user_tenor_list.append(tenor_desc)
            # tenor_code = x.get("tenor_code")
            slot_interactive_list_title = "Tenure"
            slot_tenor_list.append({
                "title": tenor_desc,
                "payload": tenor_desc,
                "description":"",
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
        
    slot_tenor_list = sorted(slot_tenor_list, key=lambda d: int(d['title'].split(" ")[0]),reverse = True)
    
    print("slot_interactive_list_title")
    
