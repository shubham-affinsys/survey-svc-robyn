def run():
    global slot_is_success
    global slot_chat_connected
    global slot_is_success
    slot_is_success = "no"
    slot_chat_connected = "no"
    
    # res_data = remove_namespace(slot_handle_disconnection_response)
    # try:
    #     res_description = get_element_from_dict(res_data, "ResponseDescription")
    #     res_reason = get_element_from_dict(res_data, "Reason")
    #     print(f"res_description ===> {res_description}")
    #     print(f"res_reason ===> {res_reason}")
    #     if res_description.upper() == "DISCONNECTED" and "chat was finished" in res_reason.lower():
    #         slot_is_success = "yes"
    #     else:
    #         pass
    # except Exception as e:
    #     pass
    
    print(f"slot_is_success ===> {slot_is_success}")
