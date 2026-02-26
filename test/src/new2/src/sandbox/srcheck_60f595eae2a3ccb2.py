def run():
    global slot_trigger_sr_from_pdi_three
    global slot_trigger_sr_from_pdi_three
    global original_message
    slot_trigger_sr_from_pdi_three = "no"
    if original_message.lower() in  ["letter","letters"]:
        slot_trigger_sr_from_pdi_three = "yes"
