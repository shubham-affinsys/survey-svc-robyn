def run():
    global slot_reinput
    global slot_ll_solution_hub
    global slot_reinput
    global slot_ll_solution_hub_list
    slot_reinput = "yes"
    
    if slot_ll_solution_hub in [i.get("payload") for i in slot_ll_solution_hub_list]:
        slot_reinput = "no"
