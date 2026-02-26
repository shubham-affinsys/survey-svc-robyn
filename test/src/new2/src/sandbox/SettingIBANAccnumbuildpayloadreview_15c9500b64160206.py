def run():
    global slot_iban_num
    global slot_logo
    global slot_row_liability
    global slot_loans_to_be_closed
    global slot_row_liability
    global slot_user_acc_dict
    global slot_acc_num
    global slot_loans_to_be_closed
    global slot_row_liability
    #slot_iban_num = "AE330240001520000583401"
    slot_iban_num = slot_user_acc_dict[slot_acc_num]["iban_acc_num"]
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_declined_new.png"
    
    reqstr1 = ""
    slot_row_liability=[]
    print("slot_loans_to_be_closed ==>",len(slot_loans_to_be_closed))
    
    for loan in slot_loans_to_be_closed:
        reqstr1+= f"""
        <pfp:LiabilityConsolidation>
            <pfp:ContractNo>{loan["ContractNo"]}</pfp:ContractNo>
            <pfp:Product>{loan["Product"]}</pfp:Product>
            <pfp:Tenor>{loan["Tenor"]}</pfp:Tenor>
            <pfp:NoOfEmiDue>{loan["NoOfEmiDue"]}</pfp:NoOfEmiDue>
            <pfp:EmiAmount>{loan["EmiAmount"]}</pfp:EmiAmount>
            <pfp:PrincipalOutStanding>{loan["PrincipalOutStanding"]}</pfp:PrincipalOutStanding>
            <pfp:FutureProfit>{loan["FutureProfit"]}</pfp:FutureProfit>
            <pfp:OutstandingBalanceAmount>{loan["OutstandingBalanceAmount"]}</pfp:OutstandingBalanceAmount>
        </pfp:LiabilityConsolidation>
            """
        slot_row_liability.append({
            "contract_no":loan["ContractNo"],
            "product_type":loan["Product"],
            "outstanding_amount":"AED"+" "+customize_amount(loan["OutstandingBalanceAmount"])
        })
            
    print("reqstr1 ==>",reqstr1)
    print("slot_row_liability ==>",slot_row_liability)
