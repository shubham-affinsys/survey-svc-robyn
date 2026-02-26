def run():
    global slot_employer_mod
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount_temp
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    global slot_employer_id
    global slot_employer_mod
    global slot_max_eligible_amount
    global slot_max_eligible_amount
    slot_employer_mod = "no"
    
    slot_max_eligible_amount = float(slot_max_eligible_amount.replace(",",""))
    slot_max_eligible_amount = slot_max_eligible_amount - (slot_max_eligible_amount%10)
    slot_max_eligible_amount = str(slot_max_eligible_amount)
    slot_max_eligible_amount_temp = customize_amount(slot_max_eligible_amount)
    
    
    # slot_max_eligible_amount_temp = slot_max_eligible_amount
    
    if slot_employer_id in ["1357", "45708"]:
        slot_employer_mod = "yes"
