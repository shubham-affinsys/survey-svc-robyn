def run():
    global slot_acc_num_masked
    global slot_abort
    global slot_monthly_charges
    global slot_monthly_installment_amt
    global slot_payment_amount_choice_temp
    global slot_monthly_installment_amt_temp
    global slot_monthly_charges_temp
    global slot_create_cash_adv_response
    global slot_abort
    global slot_monthly_installment_amt
    global slot_monthly_charges
    global slot_monthly_charges
    global slot_acc_num_masked
    global slot_monthly_installment_amt_temp
    global slot_monthly_installment_amt_temp
    global slot_monthly_installment_amt_temp_tt
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp_tt
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global slot_monthly_charges
    global slot_monthly_charges_temp
    global slot_monthly_charges
    global slot_monthly_charges_temp
    global slot_monthly_installment_amt
    global slot_monthly_installment_amt_temp
    global slot_monthly_installment_amt_temp
    global slot_payment_amount_choice
    global slot_payment_amount_choice_temp
    global slot_payment_amount_choice_temp
    global channel_id
    global channel_id
    global slot_monthly_charges
    global slot_acc_num
    global slot_monthly_charges
    global slot_acc_num
    global slot_acc_num
    global slot_acc_num
    import json
    response_create_cash_adv=xml_to_dict(slot_create_cash_adv_response)
    print(json.dumps(response_create_cash_adv, indent=4))
    slot_acc_num_masked = ""
    slot_abort = "no"
    slot_monthly_charges = ""
    slot_monthly_installment_amt = ""
    slot_payment_amount_choice_temp = ""
    slot_monthly_installment_amt_temp = ""
    slot_monthly_charges_temp = ""
    try:
        if get_value_of(response_create_cash_adv,"ReturnCodeDetails").get("StatusCode") == "GTW00000000":
            slot_abort = "no"
            slot_monthly_installment_amt = get_value_of(response_create_cash_adv,"TenorFeeResponseDetails").get("MonthlyInstallAmt")
            slot_monthly_charges =get_value_of(response_create_cash_adv,"TenorFeeResponseDetails").get("MonthlyRecurringFee")
            if slot_monthly_charges:
                slot_monthly_charges = str(slot_monthly_charges)
                slot_monthly_charges_temp = "AED " + customize_amount(slot_monthly_charges)
            else:
                slot_monthly_charges = "0.00"
                slot_monthly_charges_temp = "AED 0.00"
            slot_acc_num_masked = slot_acc_num[:3] + "-" + slot_acc_num[3:6]+"-"+slot_acc_num[6:8]+"XXXXX-"+ slot_acc_num[-2:]
            slot_monthly_installment_amt_temp = ""+slot_monthly_installment_amt
            slot_monthly_installment_amt_temp = customize_amount(slot_monthly_installment_amt_temp)
            slot_monthly_installment_amt_temp_tt="AED"+" "+slot_monthly_installment_amt_temp
            slot_payment_amount_choice_temp = ""+ slot_payment_amount_choice
            slot_payment_amount_choice_temp = customize_amount(slot_payment_amount_choice_temp)
            slot_payment_amount_choice_temp_tt="AED"+" "+slot_payment_amount_choice_temp
           
            
        # elif get_value_of(response_create_cash_adv,"return").get("status") == "0001":
        else:
            slot_abort = "yes"
            slot_msg = "Unable to process your request. Please try after some time."
            #slot_msg = get_value_of(response_create_cash_adv,"StatusDesc")
            slot_txn_log_to_producer = log_stage("Final Response","Goal Not Completed","Validation Failure: Transaction Not Completed")
            #slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Create Cash Advance API Failed")
    
            
    except:
        slot_abort = "yes"
        slot_msg = "Currently we are upgrading our systems to serve you better and it will available soon. We apologize for any inconvenience caused."
        slot_txn_log_to_producer = log_stage("Final Response","User Aborted",None)
        
