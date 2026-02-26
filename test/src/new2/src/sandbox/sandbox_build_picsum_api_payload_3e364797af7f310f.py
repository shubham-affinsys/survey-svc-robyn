def run():
    global slot_pickup_type_picsum
    global slot_masked_acc_num
    global slot_picsum_rows
    global slot_acc_num
    global slot_acc_num
    global slot_masked_acc_num
    global slot_SukukStartSerialNumber
    global slot_SukukEndSerialNumber
    global slot_SukukNumber
    global slot_MaturityDate
    global slot_acc_num
    global slot_AssetValue
    global slot_TotalPro
    global slot_deferred_sale_price
    slot_pickup_type_picsum = "Offer"
    
    slot_masked_acc_num = slot_acc_num[0:4] + " " + slot_acc_num[4:6] + " **** ** " + slot_acc_num[-3:]
    # slot_temp_picsum_date = slot_Schedule_StartDate[-2:] + "/" +  slot_Schedule_StartDate[4:6] + "/" + slot_Schedule_StartDate[0:4]
    
    slot_picsum_rows = [
        {"name": "Account Number:", "value": f"{slot_masked_acc_num}", "bold": "True"},
        {"name": "NBC Sukuk Start Number:", "value": f"{slot_SukukStartSerialNumber}", "bold": "True"},
        {"name": "NBC Sukuk End Number:", "value": f"{slot_SukukEndSerialNumber}", "bold": "True"},
        {"name": "Total Number of Sukuk:", "value": f"{slot_SukukNumber}", "bold": "True"},
        {"name": "Total Purchase Price:", "value": f"AED {customize_amount(slot_AssetValue)}", "bold": "True"},
        {"name": "Profit Amount:", "value": f"AED {customize_amount(slot_TotalPro)}", "bold": "True"},
        {"name": "Total Deferred Sale Price:", "value": f"AED {customize_amount(slot_deferred_sale_price)}", "bold": "True"},
        {"name": "Repayment:", "value": f"{slot_MaturityDate}", "bold": "True"},
    ]
    
    
