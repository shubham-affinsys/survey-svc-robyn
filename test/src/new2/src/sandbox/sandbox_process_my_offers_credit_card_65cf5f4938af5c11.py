def run():
    global slot_bypass_get_enr
    global slot_epp_data
    global slot_epp_master_button_list
    global slot_abort
    global slot_get_enr_response
    global slot_epp_data
    global slot_msg
    global slot_txn_log_to_producer
    global slot_get_enr_response
    global slot_epp_data
    global slot_epp_master_button_list
    global slot_abort
    global slot_msg
    global slot_txn_log_to_producer
    global channel_id
    global channel_id
    global slot_epp_master_button_list
    global slot_epp_data
    global slot_epp_master_button_list
    global slot_epp_master_button_list
    if slot_bypass_get_enr:
        slot_get_enr_response = """<GetEarlySettlementResponse xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:inp1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/GetEarlySettlement" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/GetEarlySettlement">
            <inp1:MessageResponseHeader>
            <ns0:ServiceId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">6318</ns0:ServiceId>
            <ns0:ServiceRequestorId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">WWW</ns0:ServiceRequestorId>
            <ns0:ServiceProviderId xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">IBM</ns0:ServiceProviderId>
            <ns0:TimeStamp xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20240326</ns0:TimeStamp>
            <ns0:RequestLifeCycleStage xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns0:RequestLifeCycleStage>
            <ns0:MessageStatus xmlns:ns0="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns0:MessageStatus>
            </inp1:MessageResponseHeader>
            <inp1:MessageResponseBody>
            <inp1:StatusCode>0</inp1:StatusCode>
            <inp1:StatusDescription>SUCCESS</inp1:StatusDescription>
            <inp1:IsOTPRequired>N</inp1:IsOTPRequired>
            <inp1:IsSecurityQARequired>N</inp1:IsSecurityQARequired>
            <inp1:Transactions>
                <inp1:Transaction>
                  <inp1:ReferenceNumber>71111110040407321330998</inp1:ReferenceNumber>
                  <inp1:SequenceNumber>0</inp1:SequenceNumber>
                  <inp1:PrincipalAmount>1200</inp1:PrincipalAmount>
                  <inp1:NoOfInstallment>6</inp1:NoOfInstallment>
                  <inp1:InstallmentDue>4</inp1:InstallmentDue>
                  <inp1:TransType>35</inp1:TransType>
                  <inp1:OutstandingAmount>800</inp1:OutstandingAmount>
                  <inp1:ProfitRate>0</inp1:ProfitRate>
                  <inp1:Charges/>
                  <inp1:TransactionTypeDesc>EASY CASH ADVANCE DEBIT</inp1:TransactionTypeDesc>
                </inp1:Transaction>
                <inp1:Transaction>
                  <inp1:ReferenceNumber>71111110040407321330999</inp1:ReferenceNumber>
                  <inp1:SequenceNumber>0</inp1:SequenceNumber>
                  <inp1:PrincipalAmount>1200</inp1:PrincipalAmount>
                  <inp1:NoOfInstallment>6</inp1:NoOfInstallment>
                  <inp1:InstallmentDue>4</inp1:InstallmentDue>
                  <inp1:TransType>01</inp1:TransType>
                  <inp1:OutstandingAmount>800</inp1:OutstandingAmount>
                  <inp1:ProfitRate>0</inp1:ProfitRate>
                  <inp1:Charges/>
                  <inp1:TransactionTypeDesc>EASY CASH ADVANCE DEBIT</inp1:TransactionTypeDesc>
                </inp1:Transaction>
                <inp1:Transaction>
                  <inp1:ReferenceNumber>71111110040407321330997</inp1:ReferenceNumber>
                  <inp1:SequenceNumber>0</inp1:SequenceNumber>
                  <inp1:PrincipalAmount>1200</inp1:PrincipalAmount>
                  <inp1:NoOfInstallment>6</inp1:NoOfInstallment>
                  <inp1:InstallmentDue>4</inp1:InstallmentDue>
                  <inp1:TransType>FB</inp1:TransType>
                  <inp1:OutstandingAmount>800</inp1:OutstandingAmount>
                  <inp1:ProfitRate>0</inp1:ProfitRate>
                  <inp1:Charges/>
                  <inp1:TransactionTypeDesc>EASY CASH ADVANCE DEBIT</inp1:TransactionTypeDesc>
                </inp1:Transaction>
                <inp1:Transaction>
                  <inp1:ReferenceNumber>71111110040407321330996</inp1:ReferenceNumber>
                  <inp1:SequenceNumber>0</inp1:SequenceNumber>
                  <inp1:PrincipalAmount>1200</inp1:PrincipalAmount>
                  <inp1:NoOfInstallment>6</inp1:NoOfInstallment>
                  <inp1:InstallmentDue>4</inp1:InstallmentDue>
                  <inp1:TransType>95</inp1:TransType>
                  <inp1:OutstandingAmount>800</inp1:OutstandingAmount>
                  <inp1:ProfitRate>0</inp1:ProfitRate>
                  <inp1:Charges>100</inp1:Charges>
                  <inp1:TransactionTypeDesc>EASY CASH ADVANCE DEBIT</inp1:TransactionTypeDesc>
                </inp1:Transaction>
            </inp1:Transactions>
            </inp1:MessageResponseBody>
          </GetEarlySettlementResponse>"""
    
    
    slot_epp_data = {}
    slot_epp_master_button_list = []
    slot_abort = "yes"
    
    
    get_enr_response = replace_nulls(xml_to_dict(slot_get_enr_response))
    
    
    if status_code := str(get_value_of(get_enr_response, "StatusCode")) == "0":
        transactions = get_value_of(get_enr_response, "Transaction") or []
    
        if not isinstance(transactions,list):
            transactions = [transactions]
    
        for transaction in transactions:
            if (transType := transaction.get("TransType")) in TRANSACTION_TYPE_MAPPING:
                ref_num = str(transaction.get("ReferenceNumber"))
                transaction["Charges"] = customize_amount(transaction.get("Charges","0")) if transaction.get("Charges","0") else "0"
                slot_epp_data[ref_num] = transaction
                slot_epp_master_button_list.append(
                    
                        il_row(
                            title=TRANSACTION_TYPE_MAPPING.get(transType),
                            payload=ref_num,
                            description=(
                                " ".join(
                                    [
                                        "Transaction Amount:",
                                        "AED",
                                        customize_amount(
                                            transaction.get("PrincipalAmount")
                                        ),
                                    ]
                                )
                                + "\n"+
                                " ".join(
                                    [
                                        "Outstanding:",
                                        "AED",
                                        customize_amount(
                                            transaction.get("OutstandingAmount")
                                        ),
                                    ]
                                )
                            ),
                        )
                    
                )
        print(transactions)
        print(slot_epp_data)
        print(slot_epp_master_button_list)
        if slot_epp_data:
            slot_abort = "no"
        else:
            slot_msg = "Unfortunately there are no transactions available to you. Please try again later"
            slot_txn_log_to_producer = log_stage(
                "Final Response",
                "System Aborted",
                f"No Valid credit card transactions found",
            )
    
        if len(slot_epp_master_button_list) == 1:
            slot_epp_master_button_list.append(
                il_row("Cancel")
            )
    
    else:
        slot_msg = "Unable to process your request. Please try after some time."
        slot_txn_log_to_producer = log_stage(
            "Final Response",
            "System Aborted",
            f"Get Early Settlement API Status Code {status_code}",
        )
    
