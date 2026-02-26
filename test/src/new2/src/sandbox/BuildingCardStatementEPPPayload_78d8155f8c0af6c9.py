def run():
    global slot_end_date
    global slot_start_date
    global slot_card_stmt_epp_request
    global slot_start_date
    global slot_end_date
    global slot_shadow_acc_num
    from datetime import datetime, timedelta,date
    slot_end_date = date.today().strftime("%d/%m/%Y")
    x = datetime.today() + timedelta(days=-30)
    slot_start_date = x.strftime("%d/%m/%Y")
    
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    card_stmt_epp_txt = f"""
    <ret:RetrieveRequest
        xmlns:ret="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Retrieve"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status"
        xmlns:car="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/Bank/V1/Card/CardData"
        xmlns:per="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PersonInformation"
        xmlns:con="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/ContactInformation"
        xmlns:pos="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/PostalAddress"
        xmlns:com="http://xmlns.osp.eas.cognizant.com/BFS/BusinessObjects/EBO/CommonComponents/V1/CommonElementTypes">
        <ret:MessageRequestHeader>
            <mes:ServiceId>0704</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>PWC</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:Language>Canonical</mes:Language>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <DigitalSignature/>
        </ret:MessageRequestHeader>
        <ret:MessageRequestBody>
            <ret:RequestDetails>
                <ret:SourceCode>DPASYSTEM</ret:SourceCode>
                <ret:StartDate>{slot_start_date}</ret:StartDate>
                <ret:EndDate>{slot_end_date}</ret:EndDate>
                <car:CardData>
                    <car:CardInformation>
                        <car:CardNumber>{slot_shadow_acc_num}</car:CardNumber>
                    </car:CardInformation>
                    <car:DebitCreditDetails>
                        <car:TransactionType>U</car:TransactionType>
                    </car:DebitCreditDetails>
                </car:CardData>
            </ret:RequestDetails>
        </ret:MessageRequestBody>
    </ret:RetrieveRequest>
    """
    xml=xml_preprocess(card_stmt_epp_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_card_stmt_epp_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
    
    
