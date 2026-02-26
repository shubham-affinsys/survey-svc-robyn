def run():
    global slot_reinput
    global slot_reason_for_settlement
    global slot_reinput
    global slot_reason_for_settlement_btn_list
    slot_reinput = "yes"
    if slot_reason_for_settlement in [i.get("payload") for i in slot_reason_for_settlement_btn_list]:
        slot_reinput = "no"
