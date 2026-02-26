def run():
    global slot_txn_amt_temp
    global slot_monthly_charges_temp
    global slot_instalment_amt_temp
    global slot_instalment_amt_temp
    global slot_instalment_amt_temp
    global slot_monthly_charges_temp
    global slot_txn_amt_temp
    global slot_instalment_amt_temp
    global slot_instalment_amt_temp_tt
    global slot_txn_amt_temp
    global slot_txn_amt_temp_tt
    global slot_monthly_charges_temp
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_instalment_amt_temp
    global slot_instalment_amt_temp
    global slot_txn_amt_temp
    global slot_txn_amt_temp
    global slot_monthly_charges_temp
    global slot_monthly_charges_temp
    global slot_instalment_amt_temp
    global slot_txn_amt_temp
    global slot_tenor_code
    global slot_monthly_charges
    global slot_txn_amt
    global slot_instalment_amt_temp
    global slot_txn_amt
    slot_txn_amt_temp = ""
    slot_monthly_charges_temp = ""
    slot_instalment_amt_temp = ""
    slot_instalment_amt_temp = float(str(slot_txn_amt).replace(",",""))/float(slot_tenor_code)
    slot_instalment_amt_temp = ""+str(slot_instalment_amt_temp)[:5]
    
    slot_monthly_charges_temp = "-"+str(slot_monthly_charges)
    slot_txn_amt_temp = ""+str(slot_txn_amt)
    slot_instalment_amt_temp = customize_amount(slot_instalment_amt_temp)
    slot_instalment_amt_temp_tt="AED"+" "+slot_instalment_amt_temp
    slot_txn_amt_temp = customize_amount(slot_txn_amt_temp)
    slot_txn_amt_temp_tt="AED"+" "+slot_txn_amt_temp
    slot_monthly_charges_temp = customize_amount(slot_monthly_charges_temp)
    
    
    print("slot_monthly_charges_temp ====>",slot_monthly_charges_temp)
    print("slot_instalment_amt_temp ====>",slot_instalment_amt_temp)
    print("slot_txn_amt_temp ====>",slot_txn_amt_temp)
    slot_interactive_list_title = "Main Menu"
    interactive_list_subtitle = "All Banking Services"
    
