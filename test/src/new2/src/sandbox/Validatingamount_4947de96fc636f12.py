def run():
    global slot_reinput
    global slot_min_eligible_amount
    global slot_amount
    global slot_amount_temp
    global slot_max_eligible_amount_temp
    global slot_amount_temp
    global slot_payment_amount_choice
    global slot_amount
    global slot_reinput
    global slot_amount
    global slot_amount
    global slot_amount
    global slot_1438_salary
    global slot_amount
    global slot_max_eligible_amount
    global slot_amount
    global slot_1438_salary
    slot_reinput = "no"
    
    def get_fee(salary):
        salary = float(salary)
        if salary <= 2999:
            return 80
    
        if 3000 <= salary <= 4999:
            return 150
    
        return 200
    
    slot_min_eligible_amount = str(3*get_fee(slot_1438_salary))
    
    if validate_only_integers(slot_amount) and int(slot_amount)%10 in [0, 0.0] and (3*get_fee(slot_1438_salary)<=int(slot_amount)<=int(slot_max_eligible_amount)):
        slot_amount = get_amount(slot_amount)
        slot_amount_temp = customize_amount(slot_amount)
        slot_max_eligible_amount_temp = slot_amount_temp
        slot_payment_amount_choice = slot_amount
    
    else:
        slot_reinput = "yes"
