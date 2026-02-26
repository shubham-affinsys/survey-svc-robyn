def run():
    global slot_messages_to_display
    global slot_disconnect
    global slot_length_new_messages
    global slot_handle_transcript_response
    global slot_prev_messages_index
    global slot_messages_to_display
    global slot_flag_new
    global slot_flag_new
    global slot_disconnect
    global slot_prev_messages_index
    global slot_prev_messages_index
    global slot_messages_to_display
    global slot_agent_name
    global slot_agent_name
    global slot_agent_name
    global slot_prev_messages_index
    global slot_messages_to_display
    global slot_agent_name
    response_dict = xml_to_dict(slot_handle_transcript_response)
    script_position = get_value_of(response_dict, "ScriptPosition")
    slot_messages_to_display = []
    slot_disconnect = "no"
    if script_position == '0' and slot_flag_new == "yes":
        slot_prev_messages_index = -1
    
    elif script_position != '0':
        #print("script position is not zero")
        slot_flag_new = "no"
        temp = get_value_of(response_dict, "EventDetails")
        message = temp if type(temp)==list else [temp]
        messages=[]
        for x in range(len(message)):
            if message[x].get("UserType") == "Agent" and slot_agent_name!="#variable used":
                if message[x].get("NickName"):
                    slot_agent_name = message[x].get("NickName")
                    slot_agent_name = " ".join([x.capitalize() for x in slot_agent_name.split(" ")])
        for x in range(len(message)):
            if message[x].get("UserType") != 'Client':
                if message[x]["MessageText"]!=None:
                    messages.append(message[x]["MessageText"])
                else:
                    continue 
    
        #print("messages list is", messages)
        if len(messages)-1>slot_prev_messages_index:
            for x in range(slot_prev_messages_index+1,len(messages)):
                slot_messages_to_display.append(messages[x])
                #print("Appended", messages[x])
            slot_prev_messages_index += len(slot_messages_to_display)
    
    else:
        slot_disconnect = "yes"
    
    slot_length_new_messages = len(slot_messages_to_display)
