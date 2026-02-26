def run():
    global slot_tenor_fee_request
    global slot_card_num
    from datetime import datetime
    req_id = "DPA" + str(int(datetime.now().timestamp() * 1000))
    xref = "DAP" + str(int(datetime.now().timestamp() * 1000))
    time_stamp = datetime.today().strftime('%Y%m%d')
    privkey=get_from_url(DPA_PRIVATE_KEY,"KEY")
    
    tenor_fee_txt = f"""
    <get:GetCardTenorFeeServicesRequest
        xmlns:get="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/Bank/V1/Card/GetCardTenorFeeServices"
        xmlns:mes="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/MessageHeader"
        xmlns:stat="http://xmlns.soa.dib.ae/BFS/BusinessObjects/EBM/CommonComponents/V1/MessageHeader/Status">
        <get:MessageRequestHeader>
            <mes:ServiceId>0719</mes:ServiceId>
            <mes:ServiceRequestorId>DPA</mes:ServiceRequestorId>
            <mes:ServiceProviderId>ESB</mes:ServiceProviderId>
            <mes:RequestID>{req_id}</mes:RequestID>
            <mes:TimeStamp>{time_stamp}</mes:TimeStamp>
            <mes:RequestLifeCycleStage>RQST</mes:RequestLifeCycleStage>
            <mes:MessageStatus>Y</mes:MessageStatus>
            <mes:Language>Canonical</mes:Language>
            <DigitalSignature/>
        </get:MessageRequestHeader>
        <get:MessageRequestBody>
            <get:TenorRequestDetails>
                <get:CardNumber>{slot_card_num}</get:CardNumber>
                <get:TransactionType>CC2</get:TransactionType>
            </get:TenorRequestDetails>
        </get:MessageRequestBody>
    </get:GetCardTenorFeeServicesRequest>"""
    xml=xml_preprocess(tenor_fee_txt)
    from com.company.DigitalSignatureClient3 import DigitalSignatureClient3
    slot_tenor_fee_request=str(DigitalSignatureClient3(xml,privkey))
    #print("_------------------------>",slot_get_account_balance_request)
