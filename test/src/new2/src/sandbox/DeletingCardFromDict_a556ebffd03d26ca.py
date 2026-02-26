def run():
    global slot_card_num
    global slot_picsum_product_type
    global user_card_choice
    global slot_card_num
    global slot_due_date
    global slot_user_card_dict
    temp=slot_user_card_dict.popitem()
    #print("temp", temp)
    
    slot_card_num = temp[1]["card_num"]
    slot_picsum_product_type = temp[1]["product_type"]
    
    user_card_choice = slot_card_num
    slot_due_date = temp[1]["due_date"]
    #print(f"Card Number ---> {slot_card_num}")
