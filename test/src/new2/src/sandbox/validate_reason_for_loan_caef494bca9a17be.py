def run():
    global slot_reinput
    global slot_reason_for_loan
    global slot_reinput
    global slot_pfes_reason_for_loan_list
    slot_reinput = "yes"
    if slot_reason_for_loan in [i.get("payload") for i in slot_pfes_reason_for_loan_list]:
        slot_reinput = "no"
