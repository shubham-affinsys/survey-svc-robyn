def run():
    global slot_iban_num
    global slot_logo
    global slot_row_liability
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_row_liability
    global slot_user_acc_dict
    global slot_acc_num
    global slot_LiabilityConsolidation_dict
    global slot_LiabilityConsolidation_dict
    global slot_row_liability
    #slot_iban_num = "AE330240001520000583401"
    slot_iban_num = slot_user_acc_dict[slot_acc_num]["iban_acc_num"]
    slot_logo = MINIO_URL_INTERNAL+"/files/picsum_assets/aecb_declined_new.png"
    
    type_LiabilityConsolidation_dict = type(slot_LiabilityConsolidation_dict)
    if isinstance(slot_LiabilityConsolidation_dict, dict):
        slot_LiabilityConsolidation_dict = [slot_LiabilityConsolidation_dict]
    
    if 'Product' in slot_LiabilityConsolidation_dict:
        slot_LiabilityConsolidation_dict['Product']='SUKUK'
    else:
        for d in slot_LiabilityConsolidation_dict:
            d['Product']='SUKUK'
    
    
    reqstr1 = ""
    reqstr2 = ""
    slot_row_liability=[]
    print("slot_LiabilityConsolidation_dict ==>",slot_LiabilityConsolidation_dict)
    
    for loan in slot_LiabilityConsolidation_dict:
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
        reqstr2+=f"""
        <LiabilityConsolidation>
            <ContractNo>{loan["ContractNo"]}</ContractNo>
            <Product>{loan["Product"]}</Product>
            <Tenor>{loan["Tenor"]}</Tenor>
            <PrincipalOutStanding>{loan["PrincipalOutStanding"]}</PrincipalOutStanding>
            <OutstandingBalanceAmount>{loan["OutstandingBalanceAmount"]}</OutstandingBalanceAmount>
        </LiabilityConsolidation>
            """
        slot_row_liability.append({
            "contract_no":loan["ContractNo"],
            "product_type":loan["Product"],
            "outstanding_amount":"AED"+" "+customize_amount(loan["OutstandingBalanceAmount"])
        })
            
    print("reqstr1 ==>",reqstr1)
    print("slot_row_liability ==>",slot_row_liability)
    
