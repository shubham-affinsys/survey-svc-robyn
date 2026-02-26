def run():
    global WINDOW_SIZE
    global slot_abort
    global slot_transaction_list
    global slot_user_txn_list
    global slot_user_txn_dict
    global slot_msg
    global slot_txn_list
    global slot_tenor_list
    global slot_merchant_name
    global slot_txn_date
    global slot_txn_amt
    global slot_card_num
    global slot_tenor_string
    global slot_txn_ref_num
    global slot_interactive_list_title
    global interactive_list_subtitle
    global slot_epp_intent
    global slot_window_frame
    global slot_epp_counter
    global slot_card_stmt_epp_response
    global slot_abort
    global slot_abort
    global slot_msg
    global slot_abort
    global slot_abort
    global slot_merchant_name
    global slot_txn_date
    global slot_txn_amt
    global slot_card_num
    global slot_txn_ref_num
    global slot_one_acc
    global slot_abort
    global slot_user_txn_list
    global slot_tenor_string
    global slot_user_txn_list
    global slot_user_txn_list
    global slot_user_txn_dict
    global slot_user_txn_dict
    global slot_user_txn_dict
    global slot_user_txn_dict
    global slot_user_txn_dict
    global slot_user_txn_dict
    global slot_user_txn_list
    global slot_transaction_list
    global slot_user_txn_dict
    import json
    import base64
    from datetime import datetime
    # multiple transactions 
    # slot_card_stmt_epp_response = """<soapenv:Envelope xmlns:soapenv="http://schemas.xmlsoap.org/soap/envelope/"><env:Header xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"><wsa:Action>http://xmlns.soa.dib.ae/wsdl/CardService/getCardStatement</wsa:Action><wsa:MessageID>urn:53ea9cf2-43a6-11ed-90b8-0021f68ea719</wsa:MessageID><wsa:ReplyTo><wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address><wsa:ReferenceParameters><instra:tracking.ecid xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">005uYvIfl^EDg^T_I9k3yf000jaq0010s8</instra:tracking.ecid><instra:tracking.FlowEventId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">339978480</instra:tracking.FlowEventId><instra:tracking.FlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">16334153</instra:tracking.FlowId><instra:tracking.CorrelationFlowId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">0000OEXVQLtDg^T_I9w0yf1ZBm2v000FeX</instra:tracking.CorrelationFlowId><instra:tracking.quiescing.SCAEntityId xmlns:instra="http://xmlns.oracle.com/sca/tracking/1.0">11365</instra:tracking.quiescing.SCAEntityId></wsa:ReferenceParameters></wsa:ReplyTo><wsa:FaultTo><wsa:Address>http://www.w3.org/2005/08/addressing/anonymous</wsa:Address></wsa:FaultTo></env:Header><env:Body xmlns:wsa="http://www.w3.org/2005/08/addressing" xmlns:env="http://schemas.xmlsoap.org/soap/envelope/"><RetrieveResponse xmlns:oraxsl="http://www.oracle.com/XSL/Transform/java" xmlns:oracle-xsl-mapper="http://www.oracle.com/xsl/mapper/schemas" xmlns:ns1="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve" xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve"><ns1:MessageResponseHeader><ns5:ServiceId xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">0704</ns5:ServiceId><ns5:ServiceRequestorId xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA</ns5:ServiceRequestorId><ns5:ServiceProviderId xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">PWC</ns5:ServiceProviderId><ns5:RequestID xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">DPA1664861707373</ns5:RequestID><Language xmlns="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Canonical</Language><ns5:TimeStamp xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">20221004</ns5:TimeStamp><ns5:RequestLifeCycleStage xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">RESP</ns5:RequestLifeCycleStage><ns5:MessageStatus xmlns:ns5="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader">Y</ns5:MessageStatus></ns1:MessageResponseHeader><ns1:MessageResponseBody><ns1:ResponseDetails><ns1:ReturnValue>0</ns1:ReturnValue><ns1:ErrorMessage>SUCCESS</ns1:ErrorMessage><ns8:CardData xmlns:ns8="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData"><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID>899000000486405</ns8:MechantID><ns8:MerchantName>NOUSHAD UAT III - CARD OP</ns8:MerchantName><ns8:MerchantCategory>X</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>1002</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-27</ns8:PaymentDueDate><ns8:TransactionDate>2022-10-02</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>12345678901234567890127</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate/><ns8:StatusDescription>NOUSHAD UAT III - CARD OP</ns8:StatusDescription><ns8:PaymentAmount>1002</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference>105755202</ns8:EPPReference><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID>899000000486405</ns8:MechantID><ns8:MerchantName>NOUSHAD UAT III - CARD OP</ns8:MerchantName><ns8:MerchantCategory>X</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>1003</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-27</ns8:PaymentDueDate><ns8:TransactionDate>2022-10-02</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>12345678901234567890127</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate/><ns8:StatusDescription>NOUSHAD UAT III - CARD OP</ns8:StatusDescription><ns8:PaymentAmount>1003</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference>105755203</ns8:EPPReference><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID>899000000486405</ns8:MechantID><ns8:MerchantName>NOUSHAD UAT III - CARD OP</ns8:MerchantName><ns8:MerchantCategory>X</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>1001</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-27</ns8:PaymentDueDate><ns8:TransactionDate>2022-10-02</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>12345678901234567890127</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate/><ns8:StatusDescription>NOUSHAD UAT III - CARD OP</ns8:StatusDescription><ns8:PaymentAmount>1001</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference>105755201</ns8:EPPReference><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>2</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-29</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-29</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664457405419</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220929</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>2</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>5</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-29</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-29</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664457059172</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220929</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>5</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>5</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-29</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-29</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664456906959</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220929</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>5</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>10</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-29</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-29</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664450813242</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220929</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>10</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>10</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-28</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-28</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664380368585</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220928</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>10</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>10</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-28</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-28</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664350978490</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220928</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>10</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>50</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-28</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-28</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664348870593</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220928</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>50</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance/><ns8:MechantID/><ns8:MerchantName>DPA:EASY CASH:004520108286001</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance/><ns8:OriginalAmount>200</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-28</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-28</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>0000000DPA1664345275629</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220928</ns8:ValueDate><ns8:StatusDescription>EC-DPA:EASY CASH:004520108286001</ns8:StatusDescription><ns8:PaymentAmount>200</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance>14671.12</ns8:ClosingBalance><ns8:MechantID/><ns8:MerchantName>COCEMI-AE123456789478547857412</ns8:MerchantName><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance>14379.44</ns8:OpeningBalance><ns8:OriginalAmount>291.68</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-09</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-09</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>71111112192910441445846</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220909</ns8:ValueDate><ns8:StatusDescription>COCEMI-AE123456789478547857412</ns8:StatusDescription><ns8:PaymentAmount>291.68</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails><ns8:DebitCreditDetails><ns8:CardInformation><ns8:CardNumber>NDI2MTA2WFhYWFhYNzg2MQ==</ns8:CardNumber><ns8:Supplimentary>N</ns8:Supplimentary></ns8:CardInformation><ns8:ClosingBalance>14907.37</ns8:ClosingBalance><ns8:MechantID/><ns8:MerchantName/><ns8:MerchantCategory>R</ns8:MerchantCategory><ns8:OpeningBalance>14671.12</ns8:OpeningBalance><ns8:OriginalAmount>236.25</ns8:OriginalAmount><ns8:PaymentDueDate>2022-09-09</ns8:PaymentDueDate><ns8:TransactionDate>2022-09-09</ns8:TransactionDate><ns8:TransactionCurrency>AED</ns8:TransactionCurrency><ns8:Transactionreference>77435622524675971534300</ns8:Transactionreference><ns8:TransactionType>D</ns8:TransactionType><ns8:ValueDate>20220909</ns8:ValueDate><ns8:StatusDescription>Late Payment Fees</ns8:StatusDescription><ns8:PaymentAmount>236.25</ns8:PaymentAmount><ns8:Tenure>6:25.24|12:35.65|18:45.65|24:65.65|36:100|48:124.34</ns8:Tenure><ns8:EPPReference/><ns8:EPPBooked>N</ns8:EPPBooked></ns8:DebitCreditDetails></ns8:CardData></ns1:ResponseDetails></ns1:MessageResponseBody></RetrieveResponse></env:Body></soapenv:Envelope>
    # """
    
    response_card_stmt_epp=xml_to_dict(slot_card_stmt_epp_response)
    #print(json.dumps(response_card_stmt_epp, indent=4))
    slot_abort = "yes"
    slot_transaction_list = []
    slot_user_txn_list = []
    slot_user_txn_dict = {}
    slot_msg = ""
    slot_txn_list =[]
    slot_tenor_list = [] 
    slot_merchant_name = ""
    slot_txn_date = ""
    slot_txn_amt = ""
    slot_card_num = ""
    slot_tenor_string = ""
    slot_txn_ref_num = ""
    # slot_interactive_list_title = "Please Select a Txn"
    # #slot_interactive_list_title = None
    # interactive_list_subtitle = ""
        #if get_value_of(response_card_stmt_epp,"CardData").get("DebitCreditDetails"):
        
    slot_interactive_list_title = "Select a Transaction"
    interactive_list_subtitle = None
    
    if get_value_of(response_card_stmt_epp,"DebitCreditDetails"):
        slot_abort = "no"
        temp = get_value_of(response_card_stmt_epp, "DebitCreditDetails") if type(get_value_of(response_card_stmt_epp, "DebitCreditDetails")) == list else [get_value_of(response_card_stmt_epp, "DebitCreditDetails")]
        for x in temp:
            # if x.get("Tenure") and x.get("EPPReference") and x.get("EPPBooked") != "Y:
            if x.get("Tenure") and  x.get("EPPReference"):
                
                slot_tenor_string = x.get("Tenure")
                card_num_upper = x.get("CardInformation").get("CardNumber")
                card_num = card_num_upper.lower()
                merchant_name_temp = x.get("MerchantName")
                print("merchant_name_temp ==>",merchant_name_temp)
                if merchant_name_temp!= None:
                    merchant_name = merchant_name_temp if len(merchant_name_temp) < 20 else merchant_name_temp[:17]+"..."
                else:
                    merchant_name = "Null"
                due_date = datetime.strptime(x.get("TransactionDate"),'%Y-%m-%d').strftime("%Y/%m/%d")
                print("card_num ==>",card_num)
                transaction_num = x.get("Transactionreference")
                transaction_ref = x.get("EPPReference")
                slot_user_txn_dict[transaction_ref] = {
                            "card_num": card_num_upper,
                            "merchant_name": merchant_name_temp,
                            "due_date": due_date,
                            "balance":  x.get("OriginalAmount"),
                            "transaction_ref": x.get("EPPReference"),
                            "tenure": x.get("Tenure"),
                            "transaction_num": x.get("Transactionreference")
                        }
                    #slot_user_tenor_list.append(x.get("tenor_code"))
                    
                slot_user_txn_list.append(transaction_num)
                card_num_temp = base64.b64decode(x.get("CardInformation").get("CardNumber")).decode('utf-8')[-4:]
                slot_transaction_list.append({
                        #"title": "AED"+" "+ customize_amount(x.get("OriginalAmount")) + " "+ "XX-"+ card_num_temp,
                        "title": "AED"+" "+ customize_amount(x.get("OriginalAmount")) + " • "+ "XX-"+ card_num_temp,
                        "description": merchant_name +" • "+ due_date ,
                        #"payload": x.get("CardInformation").get("CardNumber"),
                        "payload": x.get("EPPReference"),
                        "type": "payload"
                    })
                """slot_transaction_list.append({
                        "title": "AED"+ " " + x.get("OriginalAmount") + " •"+ " ending with "+ card_num_temp,
                        "description": merchant_name +" • "+ due_date,
                        "payload": card_num,
                        "type": "payload"
                    })"""
                    
        if len(slot_user_txn_list) == 1:
            slot_abort = "one_card"
            temp = list(slot_user_txn_dict.keys())[0]
            slot_merchant_name = slot_user_txn_dict[temp]["merchant_name"]
            slot_txn_date = slot_user_txn_dict[temp]["due_date"]
            slot_txn_amt = slot_user_txn_dict[temp]["balance"]
            slot_card_num = slot_user_txn_dict[temp]["card_num"]
            slot_txn_ref_num = slot_user_txn_dict[temp]["transaction_ref"]
            slot_one_acc = "yes"
                
        if len(slot_user_txn_list) == 0:
            slot_abort = "no_card"
                  
        #elif get_value_of(response_tenor_fee,"FaultDetails").get("ErrorCode"):
    else:
        slot_abort = "yes"
        slot_msg = get_value_of(response_card_stmt_epp,"StatusDesc")
    
            #slot_txn_log_to_producer = log_stage("Final Response","System Aborted","Card Tenor Fee API Failed")
    
    
    if len(slot_user_txn_list) == 0:
        slot_abort = "no_card"
    slot_epp_intent = None
    slot_window_frame = [0,int(WINDOW_SIZE)]
    slot_epp_counter = 0
    
            
    
