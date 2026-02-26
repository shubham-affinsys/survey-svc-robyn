def run():
    global slot_reinput
    global slot_selected_loan
    global slot_reinput
    global slot_personal_finance_accounts
    slot_reinput = "yes"
    if slot_selected_loan in [i.get("payload") for i in slot_personal_finance_accounts]:
        slot_reinput = "no"
