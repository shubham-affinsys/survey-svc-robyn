def run():
    global slot_secure_key
    global slot_user_id
    global slot_flag_new
    global slot_prev_messages_index
    global slot_inactive_counter
    global slot_agent_name
    global slot_handle_connection_response
    response_dict = xml_to_dict(slot_handle_connection_response)
    slot_secure_key= get_value_of(response_dict,"SecureKey")
    slot_user_id=get_value_of(response_dict,"UserID")
    slot_flag_new = "yes"
    slot_prev_messages_index = -1
    slot_inactive_counter=0
    slot_agent_name=None
