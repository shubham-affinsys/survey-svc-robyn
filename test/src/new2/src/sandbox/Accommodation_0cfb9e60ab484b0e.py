def run():
    global slot_accommodation
    global slot_user_input
    global slot_lowest_salary
    global slot_salary
    global slot_accommodation
    global slot_avg_HousingRentExpenses
    global slot_min_HousingRentExpenses
    global slot_accommodation
    global slot_accommodation
    slot_accommodation=slot_user_input
    
    #sort salary
    #slot_SalaryAmount_list_temp=slot_SalaryAmount_list
    #slot_SalaryAmount_list_temp = sorted(slot_SalaryAmount_list_temp, key=lambda x: int(x))
    #lot_lowest_salary=slot_SalaryAmount_list_temp[0]
    slot_lowest_salary=slot_salary
    if slot_accommodation.lower() !="rent":
        slot_avg_HousingRentExpenses=0
        slot_min_HousingRentExpenses=0
        
        
    slot_accommodation = slot_accommodation.upper()
