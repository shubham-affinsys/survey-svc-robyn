def run():
    global slot_cheque_date
    global slot_cheque_amount
    global slot_RepeatInstallmentAmount
    global slot_cheque1_base64
    global slot_cheque1_base64
    global slot_cheque2_base64
    global slot_cheque2_base64
    global slot_cheque3_base64
    global slot_cheque3_base64
    global slot_AssetValue_t
    global slot_TotalPro_t
    global slot_amt
    global slot_amt
    global slot_amt
    global slot_cheque4_base64
    global slot_cheque4_base64
    global slot_cheque_date
    global slot_cheque_amount
    global slot_FinnOneAPSID
    global slot_acc_num
    global slot_BranchName
    global slot_FullName
    global slot_cheque1_base64
    global slot_cheque_date
    global slot_cheque_amount
    global slot_FinnOneAPSID
    global slot_acc_num
    global slot_BranchName
    global slot_FullName
    global slot_cheque2_base64
    global slot_cheque_date
    global slot_cheque_amount
    global slot_FinnOneAPSID
    global slot_acc_num
    global slot_BranchName
    global slot_FullName
    global slot_cheque3_base64
    global slot_AssetValue
    global slot_TotalPro
    global slot_AssetValue_t
    global slot_TotalPro_t
    global slot_amt
    global slot_amt
    global slot_cheque_date
    global slot_amt
    global slot_FinnOneAPSID
    global slot_acc_num
    global slot_BranchName
    global slot_FullName
    global slot_cheque4_base64
    global slot_cheque2_base64
    global slot_cheque3_base64
    global slot_cheque4_base64
    from com.company import ChequeImage
    picsum = ChequeImage()
    
    import math
    from datetime import datetime
    
    slot_cheque_date = datetime.today().strftime("%d-%B-%Y")
    slot_cheque_amount = slot_RepeatInstallmentAmount
    
    slot_cheque1_base64 = picsum.genImage(
        slot_cheque_date,
        slot_cheque_amount,
        "",
        slot_FinnOneAPSID,
        slot_acc_num,
        slot_BranchName,
        slot_FullName,
        "/sandbox/files/picsum_assets/dib-cheque-template.png",
        )
    slot_cheque1_base64 = str(slot_cheque1_base64)
    
    slot_cheque2_base64 = picsum.genImage(
        slot_cheque_date,
        slot_cheque_amount,
        "",
        slot_FinnOneAPSID,
        slot_acc_num,
        slot_BranchName,
        slot_FullName,
        "/sandbox/files/picsum_assets/dib-cheque-template.png",
        )
    slot_cheque2_base64 = str(slot_cheque2_base64)
    
    print(f'cheque2: {slot_cheque2_base64[:100]}')
    
    
    slot_cheque3_base64 = picsum.genImage(
        slot_cheque_date,
        slot_cheque_amount,
        "",
        slot_FinnOneAPSID,
        slot_acc_num,
        slot_BranchName,
        slot_FullName,
        "/sandbox/files/picsum_assets/dib-cheque-template.png",
        )
    slot_cheque3_base64 = str(slot_cheque3_base64)    
    
    print(f'cheque3: {slot_cheque3_base64[:100]}')
    
    #slot_payment_amount_choice_temp = str(slot_payment_amount_choice_temp)
    #slot_cheque_amount = slot_payment_amount_choice_temp + slot_profitrate
    slot_AssetValue_t = float(slot_AssetValue)
    slot_TotalPro_t = float(slot_TotalPro)
    slot_amt = slot_AssetValue_t + slot_TotalPro_t
    slot_amt = math.trunc(slot_amt)
    slot_amt = str(slot_amt)
    
    slot_cheque4_base64 = picsum.genImage(
        slot_cheque_date,
        slot_amt,
        "",
        slot_FinnOneAPSID,
        slot_acc_num,
        slot_BranchName,
        slot_FullName,
        "/sandbox/files/picsum_assets/dib-cheque-template.png",
        )
    
    slot_cheque4_base64 = str(slot_cheque4_base64)
    print(f'cheque4: {slot_cheque4_base64[:100]}')
    
    
