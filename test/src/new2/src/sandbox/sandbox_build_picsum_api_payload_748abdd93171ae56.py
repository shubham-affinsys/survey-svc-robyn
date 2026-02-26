def run():
    global slot_create_case_id
    global slot_reference_number
    global slot_email
    global slot_email_before_otp
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_success_text
    global slot_iban_selection
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_picsum_clr_conf_rows
    global slot_iban_letter_acc_mapping
    global slot_create_case_id
    global slot_iban_letter_acc_mapping
    global slot_iban_selection
    global slot_email
    global slot_iban_letter_acc_mapping
    global slot_iban_selection
    def mask_acc(acc_num):
        return (
            acc_num[:3]
            + "-"
            + acc_num[3:6]
            + "-"
            + acc_num[6:8]
            + "X" * 5
            + "-"
            + acc_num[-2:]
        )
    
    slot_create_case_id = slot_reference_number
    slot_email = slot_email_before_otp
    
    slot_picsum_clr_conf_rows=[]
    slot_picsum_clr_conf_rows += [{"name":"Reference Number:","value":f"{slot_create_case_id}","bold":"True"},]
    slot_picsum_clr_conf_rows += [
        {"name": "Service type:", "value": "Account Confirmation Letter", "bold": "True"},
    ]
    
    if slot_iban_selection != "select_all":
        account_type = (
            "Current"
            if slot_iban_letter_acc_mapping[slot_iban_selection].get("acc_type") == "CA"
            else "Savings"
        )
        slot_picsum_clr_conf_rows += [
            {"name": "Account Type:", "value": f"{account_type}", "bold": "True"},
        ]
        acc_num = slot_iban_letter_acc_mapping[slot_iban_selection].get("acc_num")
        slot_picsum_clr_conf_rows += [
            {"name": "Account Number:", "value": f"{mask_acc(acc_num)}", "bold": "True"},
        ]
    
    else:
        types = set()
        accounts = []
        for k, v in slot_iban_letter_acc_mapping.items():
            types.add("Current" if v.get("acc_type") == "CA" else "Savings")
            accounts.append(mask_acc(v.get("acc_num")))
    
        slot_picsum_clr_conf_rows += [
            {"name": "Account Type:", "value": f"{'/'.join(sorted(types))}", "bold": "True"},
        ]
        slot_picsum_clr_conf_rows += [
            {"name": "Account Number:", "value": f"{'<br>'.join(accounts)}", "bold": "True"},
        ]
    
    
    slot_picsum_clr_conf_rows += [{"name":"Email ID:","value":f"{mask_email_sr(slot_email)}","bold":"True"}]
    
    
    slot_success_text = "Requested letter has been sent to your registered Email ID"
    
    
