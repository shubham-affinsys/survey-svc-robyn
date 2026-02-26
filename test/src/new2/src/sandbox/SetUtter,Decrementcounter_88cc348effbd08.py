def run():
    global slot_length_new_messages
    global slot_agent_message
    global slot_inactive_counter
    global slot_messages_to_display
    global slot_messages_to_display
    slot_length_new_messages -= 1
    slot_agent_message = slot_messages_to_display[0]
    slot_messages_to_display.pop(0)
    slot_inactive_counter=0
