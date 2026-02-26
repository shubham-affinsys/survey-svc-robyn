def run():
    global slot_forms_continue
    global slot_first_name
    global slot_last_name
    global slot_company_name
    global slot_email
    global slot_monthly_income
    global slot_salary
    global slot_forms_continue
    global slot_forms_wait
    slot_forms_continue = "no"
    
    import json
    
    try:
        data = json.loads(slot_forms_wait)
        data = json.loads(data)
        slot_first_name = data.get("first_name")
        slot_last_name = data.get("last_name")
        slot_company_name = data.get("company_name")
        slot_email = data.get("email")
        slot_monthly_income = slot_salary
        slot_forms_continue = "yes"
    except Exception as e:
        print(e)
    
