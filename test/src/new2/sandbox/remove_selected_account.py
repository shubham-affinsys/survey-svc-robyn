def run():
    global slot_accounts_list_payload
    global slot_debit_account
    global slot_accounts_list_payload
    for account in slot_accounts_list_payload:
    
        if account["payload"] == slot_debit_account:
    
            slot_accounts_list_payload.remove(account)
            print(f"deleted {account}")
